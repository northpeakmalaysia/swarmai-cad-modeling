# Reference: DXF (2D) sidecar workflow

**Trigger:** the user needs a 2D **DXF** — laser cutting, CNC routing, sheet-metal flat patterns, or a dimensioned plot.

## When DXF, not STL
DXF is a 2D profile (closed polylines), not a solid. Use it for flat-stock parts (plywood/acrylic/sheet metal) cut on a laser/router/waterjet, or to hand a profile to another CAD tool.

## Producing a DXF
The mesh/brep `cad_design` path targets 3D solids; DXF is a secondary 2D export. Two routes:

1. **brep backend (preferred for true DXF):** build a 2D sketch and export it via build123d.
   ```python
   # backend: "brep"
   with BuildSketch() as s:
       Rectangle(80, 60)
       with Locations((25,18),(-25,18),(25,-18),(-25,-18)):
           Circle(2.2, mode=Mode.SUBTRACT)   # M4 clearance holes
   result = s.sketch
   ```
   Then export DXF with build123d's `export` (`ExportDXF`). Read [build123d-modeling.md] for the sketch + selector patterns.

2. **shapely → DXF (mesh-side, simple outlines):** construct the profile with shapely (you already use it via `extrude`/`rounded_polygon`) and write a minimal DXF, or extrude it thin and hand the flat face off. Prefer route 1 when available.

## Rules for cut files
- Units **mm**; closed contours only (open paths confuse cutters).
- Kerf: add/offset by half the kerf if the cutter doesn't compensate (typical laser kerf 0.1–0.2 mm).
- Holes: use `CLEARANCE_DIA` so bolts fit after cutting.
- Keep cut profiles and engrave/score layers conceptually separate if the cutter supports layers.

## Validate
A DXF can't be watertight-checked. Verify by: re-importing/visualising the profile, confirming hole count/positions, and checking the bounding box fits the stock sheet.
