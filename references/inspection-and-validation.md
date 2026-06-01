# Reference: Inspection, validation gates & final report

**Trigger:** running validation and writing the final validation report for a part/assembly.

## Validation gates (run in order; stop & repair on fail — see [repair-loop.md])
1. **Generate** with `cad_design` → read each `parts[].watertight`. Non-watertight after auto-repair = FAIL.
2. **Inspect** with `cad_inspect`:
   - single part → mass props + `printable` (watertight AND winding-consistent).
   - assembly (multiple `paths`) → also `interference.clash_free` must be **true** (parts should mate, not overlap). A reported `overlap_cm3` > 0 is a clash.
3. **Visual** — view the multi-view `preview` PNG with `analyze_image` ([snapshot-review.md]). Numbers passing is NOT enough; confirm the *shape* is what was asked.
4. **Slice** (optional, highest confidence) — `cad_slice` runs a real slicer; reports print time/filament or a graceful "no slicer" hint.

## What each metric means
- `watertight` / `printable` — manifold solid a slicer will accept.
- `volume_cm3`, `mass_g` (at `density_g_cm3`), `center_of_mass_mm`, `surface_area_cm2` — sanity-check against expectation (a 60×40×4 plate ≈ 9.6 cm³; wildly off ⇒ a boolean failed).
- `bbox_mm` — must fit the target bed; flag if not.
- `interference.clashes[]` — each lists the two parts + overlap volume.

## Don't use proxy metrics
Never claim correctness from "the tool returned", file size, or `git`. Correctness = watertight + clash-free + the render matches the brief + (ideally) it slices.

## Final report structure (include in your reply)
- **Generated files**: absolute paths for every STL/3MF/GLB/STEP, and the preview PNG.
- **Validation actually run**: watertight per part; mass + bbox; interference verdict; slice result if run.
- **Visual check**: one line on what the multi-view confirmed.
- **Assumptions**: defaults you chose (units, wall, fits, material).
- **Caveats**: anything unverified, oversized for the bed, or needing supports.
Deliver the file to the operator (e.g. `send_message` with `attachmentPath`, or present it) — don't just name a path.
