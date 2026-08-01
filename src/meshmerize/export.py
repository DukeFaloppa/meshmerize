import gmsh

def save_file(self, filename):
    gmsh.write(str(filename))