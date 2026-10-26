"""Example of function to create meshes of axis-aligned orthotope."""

import gmsh

from ..mesh import GmshContextManager, GmshOptions, Mesh


def _segment(
    x_min: float,
    x_max: float,
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions,
) -> list[Mesh]:
    """Generate a mesh of a segment defined by its minimum and maximum x-coordinates.

    Parameters
    ----------
    x_min : float
    x_max : float
    mesh_size : float
    nb_refinement : int
    gmsh_options : GmshOptions
    """

    if mesh_size <= 0:
        raise ValueError(f"mesh_size={mesh_size} must be positive.")

    with GmshContextManager(gmsh_options):
        # Points definition (in 3D, that why there is a 0 in y and z positions)
        points: list[int] = [
            gmsh.model.geo.add_point(x_min, 0, 0, mesh_size),
            gmsh.model.geo.add_point(x_max, 0, 0, mesh_size),
        ]

        # line definitions between points
        lines: list[int] = [gmsh.model.geo.add_line(points[0], points[1])]

        gmsh.model.geo.synchronize()

        # For these elements we can recover their tags
        gmsh.model.add_physical_group(dim=0, tags=points, name="Gamma")
        gmsh.model.add_physical_group(dim=1, tags=lines, name="Omega")

        gmsh.model.mesh.generate(1)

        meshes: list[Mesh] = [Mesh.from_gmsh()]
        for _ in range(nb_refinement):
            gmsh.model.mesh.refine()
            meshes.append(Mesh.from_gmsh())

    return meshes


def segment(
    x_min: float,
    x_max: float,
    mesh_size: float,
    gmsh_options: GmshOptions = GmshOptions(),
) -> Mesh:
    """Generate a mesh of a segment defined by its minimum and maximum x-coordinates.

    Parameters
    ----------
    x_min : float
        The minimum x-coordinate of the segment.
    x_max : float
        The maximum x-coordinate of the segment.
    mesh_size : float
        The size of the mesh elements.
    gmsh_options : GmshOptions, optional, default GmshOptions()
        The GMSH options to use.

    Returns
    -------
    Mesh
        The generated mesh.
    """
    return _segment(x_min, x_max, mesh_size, 0, gmsh_options)[0]


def segment_refine(
    x_min: float,
    x_max: float,
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions = GmshOptions(),
) -> list[Mesh]:
    """Generate a mesh of a segment defined by its minimum and maximum x-coordinates.

    Parameters
    ----------
    x_min : float
        The minimum x-coordinate of the segment.
    x_max : float
        The maximum x-coordinate of the segment.
    mesh_size : float
        The size of the mesh elements.
    nb_refinement : int
        The number of refinement steps.
    gmsh_options : GmshOptions, optional, default GmshOptions()
        The GMSH options to use.

    Returns
    -------
    list[Mesh]
        The generated meshes.
    """
    return _segment(x_min, x_max, mesh_size, nb_refinement, gmsh_options)


def _rectangle(
    low_corner: tuple[float, float],
    high_corner: tuple[float, float],
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions = GmshOptions(),
) -> list[Mesh]:
    """Generate a mesh of an axis-aligned rectangle defined by its low and high corners.

    Parameters
    ----------
    low_corner : tuple[float, float]
    high_corner : tuple[float, float]
    mesh_size : float
    nb_refinement : int
    gmsh_options : GmshOptions, optional, default GmshOptions()
    """

    if mesh_size <= 0:
        raise ValueError(f"mesh_size={mesh_size} must be positive.")

    with GmshContextManager(gmsh_options):
        lx, ly = low_corner
        hx, hy = high_corner

        # Points definition (in 3D, that why there is a 0 in z position)
        points: list[int] = [
            gmsh.model.geo.add_point(lx, ly, 0, mesh_size),
            gmsh.model.geo.add_point(lx, hy, 0, mesh_size),
            gmsh.model.geo.add_point(hx, hy, 0, mesh_size),
            gmsh.model.geo.add_point(hx, ly, 0, mesh_size),
        ]

        # line definitions between points
        lines: list[int] = [
            gmsh.model.geo.add_line(points[0], points[1]),
            gmsh.model.geo.add_line(points[1], points[2]),
            gmsh.model.geo.add_line(points[2], points[3]),
            gmsh.model.geo.add_line(points[3], points[0]),
        ]

        # Surfaces definitions
        wire_tags: list[int] = [gmsh.model.geo.add_curve_loop(lines)]
        surfaces: list[int] = [gmsh.model.geo.add_plane_surface(wire_tags)]

        gmsh.model.geo.synchronize()

        # For these elements we can recover their tags
        gmsh.model.add_physical_group(dim=1, tags=lines, name="Gamma")
        gmsh.model.add_physical_group(dim=2, tags=surfaces, name="Omega")

        gmsh.model.mesh.generate(2)

        meshes: list[Mesh] = [Mesh.from_gmsh()]
        for _ in range(nb_refinement):
            gmsh.model.mesh.refine()
            meshes.append(Mesh.from_gmsh())

    return meshes


def rectangle(
    low_corner: tuple[float, float],
    high_corner: tuple[float, float],
    mesh_size: float,
    gmsh_options: GmshOptions = GmshOptions(),
) -> Mesh:
    """Generate a mesh of an axis-aligned rectangle defined by its low and high corners.

    Parameters
    ----------
    low_corner : tuple[float, float]
        The coordinates of the low corner of the rectangle.
    high_corner : tuple[float, float]
        The coordinates of the high corner of the rectangle.
    mesh_size : float
        The size of the mesh elements.
    gmsh_options : GmshOptions, optional, default GmshOptions()
        The GMSH options to use.

    Returns
    -------
    Mesh
        The generated mesh.
    """
    return _rectangle(low_corner, high_corner, mesh_size, 0, gmsh_options)[0]


def rectangle_refine(
    low_corner: tuple[float, float],
    high_corner: tuple[float, float],
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions = GmshOptions(),
) -> list[Mesh]:
    """Generate a mesh of an axis-aligned rectangle defined by its low and high corners.

    Parameters
    ----------
    low_corner : tuple[float, float]
        The coordinates of the low corner of the rectangle.
    high_corner : tuple[float, float]
        The coordinates of the high corner of the rectangle.
    mesh_size : float
        The size of the mesh elements.
    nb_refinement : int
        The number of refinement steps.
    gmsh_options : GmshOptions, optional, default GmshOptions()
        The GMSH options to use.

    Returns
    -------
    list[Mesh]
        The generated meshes.
    """
    return _rectangle(low_corner, high_corner, mesh_size, nb_refinement, gmsh_options)


def _cuboid(
    low_corner: tuple[float, float, float],
    high_corner: tuple[float, float, float],
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions = GmshOptions(),
) -> list[Mesh]:
    """Generate a mesh of an axis-aligned cuboid defined by its low and high corners.

    Parameters
    ----------
    low_corner : tuple[float, float, float]
    high_corner : tuple[float, float, float]
    mesh_size : float
    nb_refinement : int
    gmsh_options : GmshOptions, optional, default GmshOptions()
    """

    if mesh_size <= 0:
        raise ValueError(f"mesh_size={mesh_size} must be positive.")

    with GmshContextManager(gmsh_options):
        lx, ly, lz = low_corner
        hx, hy, hz = high_corner

        # Points definition
        points: list[int] = [
            gmsh.model.geo.add_point(lx, ly, lz, mesh_size),
            gmsh.model.geo.add_point(lx, hy, lz, mesh_size),
            gmsh.model.geo.add_point(hx, hy, lz, mesh_size),
            gmsh.model.geo.add_point(hx, ly, lz, mesh_size),
            gmsh.model.geo.add_point(lx, ly, hz, mesh_size),
            gmsh.model.geo.add_point(lx, hy, hz, mesh_size),
            gmsh.model.geo.add_point(hx, hy, hz, mesh_size),
            gmsh.model.geo.add_point(hx, ly, hz, mesh_size),
        ]

        # line definitions between points
        lines: list[int] = []
        for i, j in [
            (0, 1),
            (1, 2),
            (2, 3),
            (3, 0),
            (0, 4),
            (1, 5),
            (2, 6),
            (3, 7),
            (4, 5),
            (5, 6),
            (6, 7),
            (7, 4),
        ]:
            lines.append(
                gmsh.model.geo.add_line(points[i], points[j]),
            )

        # Surfaces definitions from wire tags
        surfaces: list[int] = []
        for tag_lines in [
            lines[0:4],
            [lines[0], lines[5], -lines[8], -lines[4]],
            [lines[1], lines[6], -lines[9], -lines[5]],
            [lines[2], lines[7], -lines[10], -lines[6]],
            [lines[3], lines[4], -lines[11], -lines[7]],
            lines[8:12],
        ]:
            wire_tags: list[int] = [gmsh.model.geo.add_curve_loop(tag_lines)]
            surfaces.append(gmsh.model.geo.add_plane_surface(wire_tags))

        # Volume definition from shell tags
        shell_tags = [gmsh.model.geo.add_surface_loop(surfaces)]
        volumes = [gmsh.model.geo.add_volume(shell_tags)]

        gmsh.model.geo.synchronize()

        # For these elements we can recover their tags
        gmsh.model.add_physical_group(dim=2, tags=surfaces, name="Gamma")
        gmsh.model.add_physical_group(dim=3, tags=volumes, name="Omega")

        gmsh.model.mesh.generate(3)

        meshes: list[Mesh] = [Mesh.from_gmsh()]
        for _ in range(nb_refinement):
            gmsh.model.mesh.refine()
            meshes.append(Mesh.from_gmsh())

    return meshes


def cuboid(
    low_corner: tuple[float, float, float],
    high_corner: tuple[float, float, float],
    mesh_size: float,
    gmsh_options: GmshOptions = GmshOptions(),
) -> Mesh:
    """Generate a mesh of an axis-aligned cuboid defined by its low and high corners.

    Parameters
    ----------
    low_corner : tuple[float, float]
        The coordinates of the low corner of the rectangle.
    high_corner : tuple[float, float]
        The coordinates of the high corner of the rectangle.
    mesh_size : float
        The size of the mesh elements.
    gmsh_options : GmshOptions, optional, default GmshOptions()
        The GMSH options to use.

    Returns
    -------
    Mesh
        The generated mesh.
    """
    return _cuboid(low_corner, high_corner, mesh_size, 0, gmsh_options)[0]


def cuboid_refine(
    low_corner: tuple[float, float, float],
    high_corner: tuple[float, float, float],
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions = GmshOptions(),
) -> list[Mesh]:
    """Generate a mesh of an axis-aligned cuboid defined by its low and high corners.

    Parameters
    ----------
    low_corner : tuple[float, float]
        The coordinates of the low corner of the rectangle.
    high_corner : tuple[float, float]
        The coordinates of the high corner of the rectangle.
    mesh_size : float
        The size of the mesh elements.
    nb_refinement : int
        The number of refinement steps.
    gmsh_options : GmshOptions, optional, default GmshOptions()
        The GMSH options to use.

    Returns
    -------
    list[Mesh]
        The generated meshes.
    """
    return _cuboid(low_corner, high_corner, mesh_size, nb_refinement, gmsh_options)
