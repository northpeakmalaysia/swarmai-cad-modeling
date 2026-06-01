# Reference: Repair loop

**Trigger:** a validation or snapshot check FAILED — non-watertight output, an interference clash, a wrong-looking render, a boolean/feature error, or a slicer rejection.

## The loop
**Change the smallest responsible section → regenerate → rerun ONLY the failed check.** Don't rewrite the whole part; isolate the cause.

## Diagnose by symptom
- **`ok:false` with a Python traceback** → your `code` errored. Read the message: a `NameError` means you used a name not in the vocabulary (mesh: cadlib names only; brep: build123d names). A `ValueError: code produced no geometry` means you didn't set `result`/`parts`.
- **`watertight:false` (mesh, after auto-repair)** → a boolean produced a bad seam. Fixes: make cut tools taller than the body (`cylinder(d, h+2)`); avoid coincident faces (offset a hair); build with fewer, cleaner booleans; use `hull(...)`/`frustum(...)` (guaranteed watertight) for tricky transitions.
- **`volume_cm3` implausibly small/large** → a difference removed too much / a union didn't fuse. Inspect the multi-view; rebuild that step.
- **`interference.clashes` present** → assembly parts overlap. Reduce the offending `translate`/`Pos`, or add `+0.2–0.4 mm` clearance for a slip fit ([positioning.md]).
- **Render wrong but watertight** → geometry is valid, just not what was asked. Re-read the brief; fix the specific offset/rotation/feature ([snapshot-review.md]).
- **brep fillet/chamfer fails** → radius too big for local geometry, or wrong edges selected. Lower the radius (1–3 mm) or tighten the selector ([build123d-modeling.md]).
- **`cad_slice` fails to slice** → usually non-manifold (re-check `cad_inspect`) or a degenerate face; if "no slicer on PATH", that's environmental, not a part defect.

## Stop conditions
- After **2** failed repair rounds on the same symptom, step back: simplify the construction, switch backend (mesh↔brep) if the feature suits the other better, or tell the operator what's blocking with the concrete error — don't loop silently or claim success.
- Never report done until the failed gate now passes AND the visual matches the brief.
