from meshmerize import Meshmerize

mesher = Meshmerize('geom/test_geom.stp')

# settings
mesher.max_nodes = 5000
mesher.algorithm = "HXT"

mesher.initialize()
mesher.generate()

# print information
mesher.print_info()

# export the mesh
mesher.export("geom/part.vtk")
mesher.export("geom/part.unv")
mesher.export("geom/part.msh")

# plot the mesh
mesher.show_mesh()

# close the object
mesher.close()