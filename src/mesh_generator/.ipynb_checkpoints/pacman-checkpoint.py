import gmsh
from numpy import cos, pi, sin, sqrt

from ..mesh import GmshContextManager, GmshOptions, Mesh


def _pacman(
    radius: float,
    theta: float,
    mesh_size: float,
    nb_refinement: int,
    gmsh_options: GmshOptions,
) -> list[Mesh]:
    """Generate a Pac-Man shaped mesh.

    Parameters
    ----------
    radius : float
        The radius of the Pac-Man shape.
    theta : float
        The angle of the mouth opening in radians.
    mesh_size : float
        The size of the mesh elements.
    nb_refinement : int,
        The number of mesh refinements to apply.
    gmsh_options : GmshOptions
        The GMSH options to use.
    """

    if radius <= 0:
        raise ValueError(f"radius={radius} must be positive.")

    if not (0 <= theta <= 2 * pi):
        raise ValueError(f"theta={theta} must be in (0, 360).")

    if mesh_size <= 0:
        raise ValueError(f"mesh_size={mesh_size} must be positive.")

    with GmshContextManager(gmsh_options):
        # outter arc
        xo, yo = radius * cos(theta / 2), radius * sin(theta / 2)

        pts_out: list[int] = [
            gmsh.model.geo.add_point(0, 0, 0, mesh_size),
            gmsh.model.geo.add_point(xo, yo, 0, mesh_size),
            gmsh.model.geo.add_point(-radius, 0, 0, mesh_size),
            gmsh.model.geo.add_point(xo, -yo, 0, mesh_size),
        ]

        lns_out: list[int] = [
            gmsh.model.geo.add_line(pts_out[0], pts_out[1]),
            gmsh.model.geo.add_circle_arc(pts_out[1], pts_out[0], pts_out[2]),
            gmsh.model.geo.add_circle_arc(pts_out[2], pts_out[0], pts_out[3]),
            gmsh.model.geo.add_line(pts_out[3], pts_out[0]),
        ]

        # eye
        xe, ye = xo / 2 - sqrt(3) * yo / 4, yo / 2 + sqrt(3) * xo / 4
        re = radius / 8

        pts_eye: list[int] = [
            gmsh.model.geo.add_point(xe, ye, 0, mesh_size),
            gmsh.model.geo.add_point(xe + re, ye, 0, mesh_size),
            gmsh.model.geo.add_point(xe, ye + re, 0, mesh_size),
            gmsh.model.geo.add_point(xe - re, ye, 0, mesh_size),
            gmsh.model.geo.add_point(xe, ye - re, 0, mesh_size),
        ]

        lns_eye: list[int] = [
            gmsh.model.geo.add_circle_arc(pts_eye[1], pts_eye[0], pts_eye[2]),
            gmsh.model.geo.add_circle_arc(pts_eye[2], pts_eye[0], pts_eye[3]),
            gmsh.model.geo.add_circle_arc(pts_eye[3], pts_eye[0], pts_eye[4]),
            gmsh.model.geo.add_circle_arc(pts_eye[4], pts_eye[0], pts_eye[1]),
        ]

        # closed curves and associated surfaces
        wire_tags: list[int] = [
            gmsh.model.geo.add_curve_loop(lns_out),
            gmsh.model.geo.add_curve_loop(lns_eye),
        ]
        surfaces: list[int] = [gmsh.model.geo.add_plane_surface(wire_tags)]

        gmsh.model.geo.synchronize()

        # For these elements we can recover their tags
        gmsh.model.add_physical_group(
            dim=1, tags=[lns_out[0], lns_out[3], *lns_eye], name="Gamma-1"
        )
        gmsh.model.add_physical_group(
            dim=1, tags=[lns_out[1], lns_out[2]], name="Gamma-2"
        )
        gmsh.model.add_physical_group(dim=2, tags=surfaces, name="Omega")

        gmsh.model.mesh.generate(2)

        meshes: list[Mesh] = [Mesh.from_gmsh()]
        for _ in range(nb_refinement):
            gmsh.model.mesh.refine()
            meshes.append(Mesh.from_gmsh())

    return meshes


def pacman(
    radius: float,
    theta: float,
    mesh_size: float,
    gmsh_options: GmshOptions = GmshOptions(),
) -> Mesh:
    """Generate a Pac-Man shaped mesh.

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
    Mesh
        The generated mesh.
    """
    return _pacman(radius, theta, mesh_size, 0, gmsh_options)[0]


def pacman_refine(
    radius: float,
    theta: float,
    mesh_size: float,
    nb_refine: int,
    gmsh_options: GmshOptions = GmshOptions(),
) -> list[Mesh]:
    """Generate a Pac-Man shaped mesh.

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
    return _pacman(radius, theta, mesh_size, nb_refine, gmsh_options)
