import gmsh

def meshonce(self, factor):

    gmsh.model.mesh.clear()
    gmsh.option.setNumber(
        "Mesh.Algorithm3D",
        self._ALGORITHMS[self.algorithm.upper()]
    )

    gmsh.option.setNumber("Mesh.MeshSizeFactor", factor)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.Smoothing", self.smoothing)

    gmsh.model.mesh.generate(3)

    if self.optimize:
        gmsh.model.mesh.optimize()

    if self.optimize_netgen:
        gmsh.model.mesh.optimize("Netgen")

    nodeTags, _, _ = gmsh.model.mesh.getNodes()
    self._n_nodes = len(nodeTags)

    elemTypes, elemTags, _ = gmsh.model.mesh.getElements()
    self._n_elements = sum(len(e) for e in elemTags)

    return self._n_nodes