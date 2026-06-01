# Reference: Parameters & controls

**Trigger:** designing the parameter set for a part — naming, defaults, ranges, and (optionally) animation/variants.

## Principles
- **Name parameters at the top of your `code`** as plain Python variables, in mm. This makes the part re-generable and editable.
  ```python
  # --- parameters (mm) ---
  W, D, H = 60, 40, 4          # base plate
  ANGLE   = 60                 # back rake (deg)
  SCREW   = "M3"               # mounting screw
  WALL    = 2.4
  ```
- **Derive, don't repeat.** Compute dependent values from the primaries (`back_h = H * 6`), so one edit rescales cleanly.
- **Defaults are real values, not placeholders.** Every parameter has a working default so the part builds even if the user gave nothing.
- **Ranges/limits.** Keep wall ≥ `WALL_MIN` (2.4), holes from `CLEARANCE_DIA`, fillets 1–3 mm. Reject nonsense early (e.g. bore ≥ outer dia).

## Variants & "animation"
- For a family of sizes, loop the primary and emit a `parts` dict keyed by the variant:
  ```python
  parts = {f"spacer_{h}": tube(10, 5, h) for h in (5, 8, 12)}
  ```
- For a turntable/animation-style review, you don't animate in-engine — instead generate the part once and request multiple snapshot views ([snapshot-review.md]); the multi-view PNG already gives iso/front/top.

## Mating parameters
- Use the standards helpers so fits are correct by construction: `clearance_hole`, `counterbore`, `nut_pocket`, `bolt_circle` (see cadlib). Don't hardcode 3.2 for an M3 clearance — it's 3.4.

## Hand-off
Once parameters + defaults are set, write them into the plan and generate. The chosen density feeds the mass estimate in [inspection-and-validation.md].
