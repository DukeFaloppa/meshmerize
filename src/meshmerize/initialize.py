import math
import gmsh

def initialize_stl(self):
    """
    Importa uno STL e ricostruisce la geometria CAD necessaria
    per la generazione della mesh volumetrica.
    """

    gmsh.merge(str(self.filename))

    angle = math.radians(self.classify_angle)

    gmsh.model.mesh.classifySurfaces(
        angle=angle,
        boundary=True,
        forReparametrization=True,
        curveAngle=math.pi,
    )

    gmsh.model.mesh.createGeometry()

    surfaces = gmsh.model.getEntities(dim=3)

    if not surfaces:
        raise RuntimeError("Nessuna superficie trovata nello STL.")

    surface_loop = gmsh.model.geo.addSurfaceLoop(
        [tag for _, tag in surfaces]
    )

    gmsh.model.geo.addVolume([surface_loop])

    gmsh.model.geo.synchronize()

def initialize_step(filename):
    """
    Importa una geometria STEP (.stp/.step).

    Lo STEP contiene già la rappresentazione CAD, quindi
    è sufficiente sincronizzare il kernel OpenCascade.
    """

    gmsh.merge(str(filename))

    gmsh.model.occ.synchronize()

    volumes = gmsh.model.getEntities(dim=3)

    if not volumes:
        raise RuntimeError(
            "Il file STEP non contiene alcun volume."
        )