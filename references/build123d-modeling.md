# Reference: build123d modeling (brep backend)

**Trigger:** writing `cad_design` `backend: "brep"` code — fillets, chamfers, lofts, sweeps, sketches, selectors, assemblies. The full build123d vocabulary is pre-imported into your `code` (no `import` needed). Set `result = <shape>` or `parts = {name: shape}`.

## Two APIs (you can mix)
- **Algebra API** (concise): objects combine with `+ - &` and place with `Pos`/`Rot`.
  ```python
  result = Box(50, 30, 5) - Cylinder(radius=3, height=20)
  ```
- **Builder API** (readable for multi-step): context managers.
  ```python
  with BuildPart() as p:
      Box(50, 30, 5)
      with Locations((0,0,0)):
          Hole(radius=3)
  result = p.part
  ```

## Features that justify brep (mesh can't do these well)
- **Fillet / chamfer** via edge selectors:
  ```python
  plate = Box(50, 30, 5)
  result = fillet(plate.edges().filter_by(Axis.Z), radius=3)   # round the vertical edges
  result = chamfer(result.edges().group_by(Axis.Z)[-1], length=1)  # chamfer top rim
  ```
- **Selectors:** `.edges()`, `.faces()`, `.vertices()` + `.filter_by(Axis.Z/Plane.XY)`, `.group_by(...)`, `.sort_by(...)`, `[0]`/`[-1]`. Select the *fewest* edges that need the feature.
- **Sketch → extrude / revolve / loft / sweep:**
  ```python
  with BuildSketch() as s: RegularPolygon(radius=10, side_count=6)
  result = extrude(s.sketch, amount=12)
  # revolve a profile around an axis; loft between sketches on parallel planes; sweep along a path
  ```
- **Holes/counterbores:** `Hole`, `CounterBoreHole`, `CounterSinkHole` inside a BuildPart at `Locations(...)`.

## Assemblies
Use `Pos(...) * part` / `Rot(...) * part` to place, or `RigidJoint`s for functional connections that survive edits. Export named `parts` (see [positioning.md] and [step-generation.md]).

## Reliability
- Build incrementally; if a fillet radius fails (too large for the local geometry) reduce it (cosmetic 1–3 mm) or select fewer edges — see [repair-loop.md].
- Always finish with the validation gates ([inspection-and-validation.md]) + visual review ([snapshot-review.md]). STEP export: [step-generation.md].
