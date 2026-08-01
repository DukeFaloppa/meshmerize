import gmsh
import math
from pathlib import Path
from meshmerize.initialize import initialize_stl, initialize_step
from meshmerize.mesh import meshonce

class Meshmerize:
    """
    Wrapper object-oriented di Gmsh per creare una mesh volumetrica
    da uno STL.

    Features
    --------
    - Ricerca automatica del MeshSizeFactor
    - Vincolo sul numero massimo di nodi
    - Ottimizzazione della mesh
    - Esportazione in qualsiasi formato supportato da Gmsh (.vtk, .msh, ...)
    """

    _ALGORITHMS = {
        "DELAUNAY": 1,
        "FRONTAL": 4,
        "MMG3D": 7,
        "R_TREE": 9,
        "HXT": 10,
    }

    def __init__(self, geom_file):

        self.filename = Path(geom_file)

        if not self.filename.exists():
            raise FileNotFoundError(self.filename)

        self.algorithm = "HXT"
        self.optimize = True
        self.optimize_netgen = True
        self.smoothing = 10

        self.classify_angle = 40.0

        self.max_nodes = 20000
        self.tolerance = 100

        self.mesh_size_factor = None

        self._n_nodes = 0
        self._n_elements = 0

    ###########################################################################

    @property
    def n_nodes(self):
        return self._n_nodes

    @property
    def n_elements(self):
        return self._n_elements

    ###########################################################################

    def initialize(self):

        gmsh.initialize()
        gmsh.model.add(self.filename.stem)

        ext = self.filename.suffix.lower()

        if ext == ".stl":
            initialize_stl()

        elif ext in (".stp", ".step"):
            initialize_step(self.filename)

        else:
            raise ValueError(f"Unsupported format '{ext}'")

        self._initialized = True

    ###########################################################################


    def generate(self):

        low = 0.01
        high = 10.0
        best_factor = None

        for _ in range(20):

            factor = 0.5 * (low + high)
            nodes = self.mesh_once(factor)

            if abs(nodes - self.max_nodes) < self.tolerance:
                best_factor = factor
                break

            if nodes > self.max_nodes:
                low = factor
            else:
                high = factor

            best_factor = factor

        self.mesh_size_factor = best_factor
        self.mesh_once(best_factor)

    ###########################################################################

    def export(self, filename):
        gmsh.write(str(filename))

    ###########################################################################

    def close(self):
        if getattr(self, "_initialized", False):
            gmsh.finalize()
            self._initialized = False

    ###########################################################################
    # PRIVATE
    ###########################################################################

    def _initialize(self):

        gmsh.initialize()
        gmsh.model.add("mesh")
        gmsh.merge(str(self.filename))

        angle = math.radians(self.classify_angle)

        gmsh.model.mesh.classifySurfaces(
            angle,
            boundary=True,
            forReparametrization=True,
            curveAngle=math.pi,
        )

        gmsh.model.mesh.createGeometry()
        surfaces = gmsh.model.getEntities(3)

        sl = gmsh.model.geo.addSurfaceLoop([s[1] for s in surfaces])
        gmsh.model.geo.addVolume([sl])
        gmsh.model.geo.synchronize()

    ###########################################################################

    def mesh_once(self, factor):
        return meshonce(self,factor)

    ###########################################################################

    def show_mesh(self):
        """
        Visualizza la mesh utilizzando il visualizzatore integrato di Gmsh.
        """

        if self._n_nodes == 0:
            raise RuntimeError("Nessuna mesh disponibile. Eseguire prima generate().")

        gmsh.fltk.initialize()
        gmsh.fltk.run()

    ###########################################################################

    def print_info(self):
        print(self.n_nodes)
        print(self.n_elements)