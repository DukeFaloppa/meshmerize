# Meshmerize

<p align="center">
  <img src="docs/logo.png" width="150">
</p>

**Meshmerize** is a Python library built on top of **Gmsh** that generates tetrahedral volumetric meshes from **STL** and **STEP** geometries through a simple, fully object-oriented interface.

The goal of the library is to automate the mesh generation process while keeping the total number of nodes below a user-defined limit.

---

# Features

- Support for **STL** files
- Support for **STEP (.stp/.step)** files
- Automatic `MeshSizeFactor` optimization
- Maximum node count control
- Mesh optimization
- Support for the main Gmsh meshing algorithms
- Export to all formats supported by Gmsh
- Built-in FLTK mesh viewer

---

# Installation

## Requirements

- Python ≥ 3.10
- Gmsh Python API

Install using pip:

```bash
pip install -e .
```


---

# Supported geometries

Meshmerize supports:

| Geometry | Supported |
|-----------|-----------|
| STL | ✅ |
| STEP | ✅ |
| STP | ✅ |

---

# Basic usage

```python
from meshmerize import Meshmerize

mesh = Meshmerize("geometry.step")

mesh.initialize()
mesh.max_nodes = 20000

mesh.generate()
mesh.export("geometry.vtk")

mesh.close()
```

---

# STL example

```python
from meshmerize import Meshmerize

mesh = Meshmerize("blade.stl")

mesh.initialize()
mesh.generate()

mesh.export("blade.vtk")

mesh.close()
```

---

# STEP example

```python
from meshmerize import Meshmerize

mesh = Meshmerize("blade.step")

mesh.initialize()
mesh.generate()

mesh.export("blade.msh")

mesh.close()
```

---

# Visualization

To visualize the generated mesh:

```python
mesh.show_mesh()
```

This will open the built-in Gmsh viewer.

---

# Export

Mesh export is completely automatic.

```python
mesh.export("mesh.vtk")
```

or

```python
mesh.export("mesh.msh")
```

or

```python
mesh.export("mesh.vtu")
```

or

```python
mesh.export("mesh.inp")
```

The output format is automatically determined from the file extension.

---

# Available parameters

## Geometry

```python
mesh.classify_angle = 40
```

Angle (in degrees) used to classify STL surfaces.

Default:

```
40°
```

---

## Maximum number of nodes

```python
mesh.max_nodes = 20000
```

Desired maximum number of mesh nodes.

Meshmerize automatically searches for the optimal `MeshSizeFactor`.

---

## Search tolerance

```python
mesh.tolerance = 100
```

Allowed tolerance on the number of generated nodes.

For example,

```
max_nodes = 20000
tolerance = 100
```

produces a mesh whose number of nodes satisfies

```
max_nodes ± tolerance
```

---

## Algorithms

Meshmerize supports the main Gmsh 3D meshing algorithms.

```python
mesh.algorithm = "HXT"
```

Available values:

```
HXT
DELAUNAY
FRONTAL
MMG3D
R_TREE
```

---

## Optimization

```python
mesh.optimize = True
```

Enables mesh optimization.

---

## Netgen optimization

```python
mesh.optimize_netgen = True
```

Applies an additional optimization pass using Netgen.

---

## Smoothing

```python
mesh.smoothing = 10
```

Number of mesh smoothing iterations.

---

# Generated information

After mesh generation, the following properties are available:

```python
mesh.n_nodes
```

Total number of nodes.

```python
mesh.n_elements
```

Total number of elements.

```python
mesh.mesh_size_factor
```

Automatically computed `MeshSizeFactor`.

---

# Methods

## initialize()

Imports the geometry.

```python
mesh.initialize()
```

---

## generate()

Generates the volumetric mesh.

```python
mesh.generate()
```

---

## export()

Exports the mesh.

```python
mesh.export("mesh.vtk")
```

---

## show_mesh()

Displays the mesh using the built-in Gmsh viewer.

```python
mesh.show_mesh()
```

---

## print_info()

Prints basic mesh information.

```python
mesh.print_info()
```

Example output:

```
Nodes : 19852
Elements : 107463
```

---

## close()

Closes the Gmsh session.

```python
mesh.close()
```

---

# Supported export formats

The `export()` method supports all formats available in Gmsh.

Some of the most commonly used formats are:

| Extension | Description |
|------------|-------------|
| msh | Gmsh native format |
| vtk | VTK Legacy |
| vtu | VTK XML |
| inp | Abaqus |
| med | MED |
| unv | UNV |
| su2 | SU2 |
| cgns | CGNS |
| bdf | Nastran |

---

# Typical workflow

```text
Geometry
      │
      ▼
initialize()
      │
      ▼
generate()
      │
      ▼
Automatic MeshSizeFactor search
      │
      ▼
Mesh optimization
      │
      ▼
export()
```

---

# Roadmap

Future developments include:

- [ ] Boundary layer generation
- [ ] Hex-dominant mesh generation
- [ ] Mesh quality report
- [ ] PyVista visualization
- [ ] meshio integration
- [ ] Parallel mesh generation

---

# Dependencies

- gmsh

---

# License

This project is released under the **MIT License**.

---

# Author

Developed with ❤️ using the Gmsh Python API.
