# Reference: Positioning & assemblies

**Trigger:** placing parts relative to each other in an assembly — datums, transforms, joints, and verifying mates.

## Mesh backend (cadlib)
Position with explicit transforms; build each part around a clear local datum (origin), then move it into place:
```python
base = box(80, 60, 4)                      # centred at origin
post = translate(cylinder(10, 40), 30, 20, 22)   # local datum = its centre
parts = {"base": base, "post": post}
```
- Keep a **consistent datum convention** (e.g. all parts centred, base sitting on z=0 via `place_on_bed`).
- For repeated placements use `linear_pattern` / `radial_pattern` / `bolt_circle`.
- Parts in a `parts` dict are exported in their authored positions, so the multi-view preview AND the interference check reflect the real assembly.

## brep backend (build123d)
Prefer **joints** and `Location` transforms for functional relationships:
```python
with BuildPart() as base: Box(80, 60, 4)
post = Cylinder(radius=5, height=40)
post = Pos(30, 20, 22) * post           # algebra-API placement
parts = {"base": base.part, "post": post}
```
Use named mating datums / build123d `RigidJoint` when parts must stay connected through edits. See [build123d-modeling.md].

## Validate the mate (don't eyeball only)
1. `cad_inspect` with all part `paths` → `interference.clash_free` must be **true**. Functional mates should *touch*, not *overlap*; a reported `overlap_cm3` means parts collide — back off the transform or add clearance (`+0.2 mm`).
2. Confirm visually in the **top** + **front** views ([snapshot-review.md]) that parts sit where intended.

## Positioning report (include in final reply)
State each part's placement intent ("post centred 30 mm right, 20 mm back, seated on base top") and the interference verdict. If you added clearance for a press/slip fit, say how much.
