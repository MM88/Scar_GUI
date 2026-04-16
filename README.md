# 3D Surface Roughness Analyzer

A PyQt5/VTK desktop application for automated 3D surface roughness analysis of STL meshes. The tool loads a 3D surface, aligns it to a canonical reference frame, subdivides it into square patches, and computes ISO surface roughness parameters (Sa, Sq, Ssk, Sku) via a MATLAB backend.

---

## Features

- Interactive 3D viewer with VTK rendering
- Automatic mesh alignment via best-fit plane (using vedo)
- Adaptive mesh subdivision into square patches with configurable size and aspect ratio
- Delaunay 2D re-triangulation of each patch for clean height-field representation
- MATLAB integration for ISO roughness parameter computation (`roughness_eval_3.m`)
- Dark-themed PyQt5 GUI with console log

---

## File Structure

```
.
├── init.py          # Main application entry point and GUI logic
├── utils.py         # Mesh processing utility functions
├── test.py          # Minimal VTK+PyQt5 test/debug window
├── gui.py           # Qt Designer-generated UI (not included, required)
├── CreateSquares/   # Intermediate cut meshes (auto-generated)
├── AlignedSquares/  # Aligned patches + transformation matrices (auto-generated)
└── FinalSquares/    # Final Delaunay-triangulated patches (auto-generated)
```

---

## Dependencies

| Package | Purpose |
|---|---|
| `vtk` | 3D mesh I/O, rendering, geometric operations |
| `vedo` | Best-fit plane computation |
| `PyQt5` | GUI framework |
| `numpy` | Numerical operations |
| `matlab.engine` | MATLAB–Python bridge for roughness computation |

Install Python dependencies:

```bash
pip install vtk vedo PyQt5 numpy
```

MATLAB Engine for Python must be installed separately from your MATLAB installation:

```bash
cd <matlabroot>/extern/engines/python
python setup.py install
```

---

## Usage

### Launch the application

```bash
python init.py
```

### Workflow

1. **Load Mesh** — Open an STL or PLY file via the file dialog.
2. **Align Mesh** — Extracts the largest connected region, computes the best-fit plane, and aligns the mesh so the surface normal is parallel to Z and the principal axis is along Y.
3. **Process Mesh** — Subdivides the mesh into square patches:
   - Set **Aspect Ratio** (`lineAR`): if the mesh bounding box exceeds this ratio, it is first split along the longer axis.
   - Set **Patch Size** (`lineDim`): side length (in mesh units) of each final square patch.
   - Each patch is re-triangulated with Delaunay 2D for a clean height field.
4. **Call MATLAB** — Iterates over all patches, calling `roughness_eval_3` to compute Sa, Sq, Ssk, Sku per patch, then reports the average values in the console.

---

## Key Functions (`utils.py`)

| Function | Description |
|---|---|
| `loadStl(fname)` | Loads an STL file into a `vtkPolyData` object |
| `writeSTL(polydata, filename)` | Writes a `vtkPolyData` to a binary STL file |
| `getLargestRegion(polydata)` | Extracts the largest connected component |
| `bestFitVedo(filename)` | Computes best-fit plane center and normal via vedo (decimated mesh) |
| `aligneZ(polydata, c, n)` | Translates to centroid `c` and rotates surface normal `n` to align with Z |
| `aligneXY(polydata)` | Rotates mesh so the OBB principal axis aligns with Y |
| `cutVertical(polydata, dir)` | Clips mesh along a vertical (X-normal) plane |
| `cutHorizontal(polydata, dir)` | Clips mesh along a horizontal (Y-normal) plane |
| `bBox(polydata)` | Returns `[xSize, ySize]` of the axis-aligned bounding box |
| `createSquares(...)` | Recursively splits a mesh along its longer axis until aspect ratio is satisfied |
| `getSquares(...)` | Recursively subdivides aligned meshes into final square patches of given side length |
| `reTriangulation(finalSquareFolder)` | Applies Delaunay 2D triangulation to each patch and corrects normal orientation |
| `numpyToVTK(data)` | Converts a 4×4 numpy array to a `vtkMatrix4x4` |
| `render(polydata)` | Standalone VTK render window for a single mesh |
| `rendertwomesh(p1, p2)` | Standalone VTK render window for two meshes side by side |

---

## Output

After the MATLAB step, the console displays the average roughness parameters across all patches:

```
Valore medio Sam  <value>
Valore medio Sqm  <value>
Valore medio Sskm <value>
Valore medio Skum <value>
```

| Parameter | Description |
|---|---|
| Sa | Arithmetical mean height |
| Sq | Root mean square height |
| Ssk | Skewness |
| Sku | Kurtosis |

---

## Notes

- `test.py` is a standalone minimal window used to verify the VTK+PyQt5 environment. It renders a sphere and does not depend on `utils.py` or `gui.py`.
- The GUI layout is defined in `gui.py`, generated from a Qt Designer `.ui` file (not included in this repository). It must expose the widgets: `loadMeshButton`, `aligneMeshButton`, `processMeshButton`, `callMatlalbButton`, `lineAR`, `lineDim`, `console`, `frame`, `mapper`, `mapperQ`, `actor`, `actorQ`, `ren`, `iren`.
- Intermediate STL files and transformation matrices (`.txt`) are saved to disk in the `AlignedSquares` and `FinalSquares` folders and are overwritten on each run.
