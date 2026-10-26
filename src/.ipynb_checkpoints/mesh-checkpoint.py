"""Meshing utilities."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Self

import gmsh
from numpy import array, empty, float64, uint64, unique_values, vectorize, vstack
from numpy.typing import NDArray
from scipy.spatial import KDTree


@dataclass(frozen=True, slots=True)
class Mesh:
    """Mesh class.

    Attributes
    ----------
    nodes : NDArray[float64]
        Node coordinates, array of shape (`nb_nodes`, `dim`).
    data : dict[str, dict[str, NDArray[uint64]]]
        Dictionary containing physical names and their associated data.
        The keys are physical names, and the values are dictionaries with:
        - "element_type": NDArray[uint64], array of shape (`nb_elements`,
        `nb_node_per_element`). This inner arrays contains the index of the nodes.
    """

    # of size (nb_nodes, dim)
    nodes: NDArray[float64]
    # { physical_name: { element_type: NDArray[uint64] } }
    domains: dict[str, dict[str, NDArray[uint64]]]

    @property
    def nb_nodes(self: Self) -> int:
        """Return the number of nodes."""
        return self.nodes.shape[0]

    @property
    def dimension(self: Self) -> int:
        """Return the dimension of the mesh."""
        return self.nodes.shape[1]

    def domain_node_indices(
        self: Self, domain_name: str, element_type: str
    ) -> NDArray[uint64]:
        """Return the node indices for a given domain name and element type."""
        return unique_values(self.domains[domain_name][element_type])

    @staticmethod
    def from_gmsh() -> Mesh:
        """Create a Mesh instance from GMSH. This method must be used after defining
        the mesh and before `gmsh.finalize()`.

        Returns
        -------
        Mesh
        """

        domains: dict[str, dict[str, Any]] = {}
        tag_used: set[uint64] = set()

        # Collect all element tags which are part of a physical group.
        for physical_dim, physical_tag in gmsh.model.get_physical_groups():
            physical_name = gmsh.model.get_physical_name(physical_dim, physical_tag)
            domains[physical_name] = {}

            for entity_tag in gmsh.model.get_entities_for_physical_group(
                physical_dim, physical_tag
            ):
                for element_type, element_tags, _ in zip(
                    *gmsh.model.mesh.get_elements(physical_dim, entity_tag)
                ):
                    element_name = (
                        gmsh.model.mesh.get_element_properties(element_type)[0]
                        .split(" ")[0]
                        .lower()
                    )
                    tmp = []
                    for element_tag in element_tags:
                        node_tags = gmsh.model.mesh.get_element(element_tag)[1]
                        tmp.append(node_tags)
                        tag_used.update(node_tags)

                    if element_name not in domains[physical_name]:
                        domains[physical_name][element_name] = array(tmp, dtype=uint64)
                    else:
                        domains[physical_name][element_name] = vstack(
                            (
                                domains[physical_name][element_name],
                                array(tmp, dtype=uint64),
                            )
                        )

        # Create a mapping from tags to indices that respect tag order.
        tag2idx: dict[uint64, uint64] = {
            tag: uint64(idx)
            for idx, tag in enumerate(sorted(tag_used))  # type: ignore
        }

        space_dim: int = gmsh.model.get_dimension()
        nb_nodes = len(tag_used)

        # Get the node coordinates with the tag order.
        nodes = empty((nb_nodes, space_dim), dtype=float64)
        node_tags, node_coords, _ = gmsh.model.mesh.get_nodes()
        for i, tag in enumerate(node_tags):
            if tag in tag_used:
                nodes[tag2idx[tag], :] = node_coords[3 * i : 3 * i + space_dim]

        # Change tag to index in domains
        map_tag2idx = vectorize(lambda t: tag2idx[t], otypes=[uint64])
        for name, elements in domains.items():
            for element_type in elements.keys():
                domains[name][element_type] = map_tag2idx(elements[element_type])

        return Mesh(nodes, domains)

    @staticmethod
    def from_file(
        filename: str, *, show_gui: bool = False, terminal_output: bool = False
    ) -> Mesh:
        """Create a Mesh instance from a file.

        Parameters
        ----------
        filename : str
            The name of the file to read.
        show_gui : bool, optional, default False
            Whether to show the GMSH GUI.
        terminal_output : bool, optional, default True
            Whether to enable terminal output.

        Returns
        -------
        Mesh
        """

        gmsh_options = GmshOptions(
            filename="",
            show_gui=show_gui,
            terminal_output=terminal_output,
        )

        with GmshContextManager(gmsh_options):
            gmsh.open(filename)
            mesh = Mesh.from_gmsh()

        return mesh

    def __str__(self: Self) -> str:
        lines: list[str] = [f"-- mesh of dimension {self.dimension} --"]
        lines.append(f"number of nodes: {self.nb_nodes}")
        lines.append("domains:")
        for physical_name, element_types in self.domains.items():
            line = f'  "{physical_name}": '
            line += "; ".join(
                f"{element_type}, {elements.shape[0]} elements, {elements.shape[1]} nodes per element"
                for element_type, elements in element_types.items()
            )
            lines.append(line)

        return "\n".join(lines)


def projection_nested(U_fine: NDArray[float64], mesh_fine: Mesh, mesh_coarse: Mesh):
    """Project a function from a fine mesh to a coarse mesh.

    Parameters
    ----------
    U_fine : NDArray[float64]
        The function values on the fine mesh.
    mesh_fine : Mesh
    mesh_coarse : Mesh

    Returns
    -------
    NDArray[float64]
        The projected function values on the coarse mesh.

    Raises
    ------
    ValueError
        If the coarse mesh nodes are not a subset of the fine mesh nodes.
    """

    tree = KDTree(mesh_fine.nodes)
    distances, indices = tree.query(mesh_coarse.nodes, eps=1e-8)

    if distances.max() >= 1e-8:  # type: ignore
        raise ValueError(
            "the coarse mesh nodes are not a subset of the fine mesh nodes"
        )

    return U_fine[indices]


@dataclass(kw_only=True, slots=True)
class GmshOptions:
    """GMSH options.

    Attributes
    ----------
    filename : str, optional, default ""
        If it is not an empty string, the name of the file to create.
    element_order : int, optional, default 1
        The order of the elements.
    show_gui : bool, optional, default False
        Whether to show the GMSH GUI.
    terminal_output : bool, optional, default True
        Whether to enable terminal output.
    """

    filename: str = ""
    element_order: int = 1
    show_gui: bool = False
    terminal_output: bool = False


@dataclass(frozen=True, slots=True)
class GmshContextManager:
    """Context manager for GMSH.

    Attributes
    ----------
    options : GmshOptions, optional, default GmshOptions()
    """

    options: GmshOptions = field(default_factory=GmshOptions)

    def __enter__(self: Self) -> Self:
        # Initialize the Gmsh API.
        gmsh.initialize()

        gmsh.option.set_number("General.Terminal", int(self.options.terminal_output))
        gmsh.option.set_number("Mesh.ElementOrder", self.options.element_order)

        # Add a new model and set it as the current model.
        if self.options.filename == "":
            gmsh.model.add("mesh")
        else:
            gmsh.model.add(self.options.filename)

        return self

    def __exit__(
        self: Self,
        exc_type: str | None,
        exc_value: str | None,
        traceback: str | None,
    ) -> None:
        # old, new = gmsh.model.mesh.compute_renumbering("RCMK")
        # gmsh.model.mesh.renumber_nodes(old, new)

        if self.options.show_gui:
            # Create and run the FLTK graphical user interface.
            gmsh.fltk.run()

        if self.options.filename != "":
            gmsh.write(f"{self.options.filename}.msh")

        # Finalize the Gmsh API.
        gmsh.finalize()

        if exc_type is not None:
            print(f"\n{exc_type}")

        if exc_value is not None:
            print(f"\n{exc_value}")

        if traceback is not None:
            print(f"\n{traceback}")

        return None
