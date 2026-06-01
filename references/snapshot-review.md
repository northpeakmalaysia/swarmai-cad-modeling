# Reference: Snapshot review (visual verification)

**Trigger:** after generating/updating geometry — deciding what to look at, doing the visual critique, and converting what you see into geometry fixes.

## The rule
`cad_design` returns a `preview` PNG with three views (iso / front / top). **Always open it with `analyze_image` and verify the shape before reporting done.** Do not skip the visual check because the deterministic checks (watertight, bbox) passed — watertight proves *printable*, the render proves *correct*.

## What to check in each view
- **iso** — overall form, proportions, that the right features exist.
- **front** — heights, thickness, rake/angle, layer-direction overhangs.
- **top** — hole positions/count, bolt-circle spacing, symmetry, footprint.

## Risk-based depth
- Trivial part (washer, spacer): one glance at the multi-view is enough.
- Featured part (brackets, holes, angles): check each view against the brief explicitly ("6 holes on a 60 mm circle?" → count them in the top view).
- Assembly: confirm parts are positioned right and don't visually interpenetrate (then confirm numerically with `cad_inspect` interference).

## Turn visual findings into geometry checks
A visual concern must become a concrete check or fix, not a vibe:
- "hole looks off-centre" → measure intended vs actual in the top view; adjust the `translate` offset.
- "back wall faces the wrong way" → fix the rotate/translate; regenerate.
- "looks hollow / missing a feature" → a boolean likely failed; check `volume_cm3` is plausible, simplify the construction ([repair-loop.md]).

## After a fix
Regenerate → re-open the new preview → re-confirm. Only report done when the render matches the brief AND the gates in [inspection-and-validation.md] pass.
