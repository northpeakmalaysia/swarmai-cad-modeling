# Reference: Natural-language → CAD brief

**Trigger:** turning a prose request ("make me a phone stand") into a concrete CAD brief, without asking the user to hand you JSON.

## Goal
Convert vague prose into an explicit brief you can code from, filling gaps with sensible defaults and surfacing only the few decisions that change the geometry.

## Produce a brief with these fields
- **Part(s)**: name each solid (single part or named assembly parts).
- **Function**: what it must do (mount X, hold Y at angle Z, spread load…). Drives wall/infill.
- **Key dimensions (mm)**: extract every number the user gave; convert inches→mm (×25.4). If a critical size is missing, pick a default and STATE it.
- **Mating interfaces**: bores/screws/shafts the part connects to → use `clearance_hole("M3"…)` etc. (see [parameters.md], [positioning.md]).
- **Constraints**: max bed size, must-fit envelope, orientation for printing.
- **Material/use**: indoor/dry→PLA (1.24), water/heat→PETG (1.27). Drives density + wall.

## Defaults when unspecified (state them in your reply)
- Units: **mm**. Wall: **2.4 mm**. Cosmetic fillet: **2 mm**. Clearance holes: M3 3.4 / M4 4.5 / M5 5.5.
- Bed: assume **220 × 220 × 250 mm** unless told; if the part exceeds it, flag split/rescale.

## Clarify ONLY the geometry-changing unknowns
Ask a short, concrete list with defaults inline (one round), e.g.:
> "Phone stand — I'll assume: phone 7–9 mm thick, 60° viewing angle, PLA, fits a 200 mm bed, cable slot at the bottom. OK, or adjust any?"

Don't interrogate for a simple washer. Then write the brief into your plan and proceed to code (see [build123d-modeling.md] for brep, or the cadlib vocabulary for mesh).

## Output of this step
A short brief block + the parameter list (feed into [parameters.md]) → then code with `cad_design`.
