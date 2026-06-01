---
name: cad-modeling
description: Turn natural-language requests into watertight, slicer-ready 3D-printable parts and assemblies (STL/3MF/STEP). Use for "design / model / make / 3D-print / CAD" a physical part, mechanism, or assembly. Generates a complete Pelton water-turbine, parametric primitives, OR ANY custom part via code (mesh or B-rep), with mass/interference validation, real-slicer printability, and visual verification.
---

# CAD / 3D-Print Skill (`cad-modeling`)

A SwarmAI tool plugin that turns text into **printable parts**. A Python engine
(trimesh + manifold3d, optional build123d) produces watertight solids; tools
validate them; you verify visually before delivery.

## Tools
- **`cad_design`** — generate ANY custom part from Python geometry code you write
  (the "ask anything" path). `result = <solid>` or `parts = {name: solid}`.
  `backend:"mesh"` (default, `cadlib` vocabulary, always available) or
  `backend:"brep"` (build123d — fillets/chamfers/lofts/sweeps/STEP). Returns a
  multi-view preview PNG + mass props; exports STL/3MF/GLB/STEP via `formats`.
- **`cad_generate_turbine`** — complete parametric Pelton water-turbine set.
- **`cad_generate_primitive`** — one parametric part (box/cylinder/tube/cone/
  sphere/washer/standoff).
- **`cad_inspect`** — validation gate: watertight/printable + mass/COM/area/bbox;
  multiple `paths` → pairwise **interference** check for assemblies.
- **`cad_slice`** — true printability via a real slicer CLI (optional).
- **`cad_print_guide`** — returns this guidance + live capabilities + the
  `referencesDir` path and the references index below.

## Core workflow
1. **Brief** — turn the request into dimensions/units/features; default sensibly,
   clarify only geometry-changing unknowns. → `references/natural-language-specs.md`
2. **Plan** — name parameters + defaults; pick mesh vs brep. → `references/parameters.md`
3. **Generate** — `cad_design` (or a template tool). Use cadlib standards
   (`clearance_hole`, `bolt_circle`, `counterbore`, `nut_pocket`) so fits are right.
4. **Validate** — `cad_inspect` (watertight, mass, interference); optionally
   `cad_slice`. → `references/inspection-and-validation.md`
5. **See it** — open the multi-view `preview` PNG with `analyze_image` and confirm
   the shape matches the brief. watertight=printable; the render=correct.
   → `references/snapshot-review.md`
6. **Repair** — on any fail, change the smallest responsible line, regenerate,
   rerun the failed check. → `references/repair-loop.md`
7. **Deliver** — hand over the actual file(s) (attachment/present), not just a path.

## Standards (defaults, mm)
Units mm · wall ≥ 2.4 · cosmetic fillet 1–3 · clearance holes M3 3.4 / M4 4.5 /
M5 5.5 · density PLA 1.24, PETG 1.27, ABS 1.04 · assume a 220×220×250 bed unless told.

## Progressive references — read the ONE whose trigger applies
Use the `read` tool on `<referencesDir>/<file>` (get `referencesDir` from
`cad_print_guide`). Don't load them all up front.

| File | Read when |
|---|---|
| `natural-language-specs.md` | converting prose → a CAD brief without asking for JSON |
| `parameters.md` | designing parameters/controls/variants |
| `step-generation.md` | STEP output, part-vs-assembly, post-gen inspection (brep) |
| `inspection-and-validation.md` | validation gates + final report structure |
| `snapshot-review.md` | which snapshots, multimodal critique, visual→geometry checks |
| `positioning.md` | assembly datums, transforms, joints, mate validation |
| `dxf.md` | 2D DXF (laser/sheet-metal) sidecar |
| `supported-exports.md` | STL/3MF/GLB/STEP sidecars, format choice |
| `build123d-modeling.md` | brep code: patterns, selectors, fillets, assemblies |
| `repair-loop.md` | a check failed — diagnose & repair |

## Final response must include
Generated file paths (delivered, not just named) · the verification snapshot you
reviewed · validation actually run (watertight/mass/interference/slice) ·
assumptions (defaults you chose) · caveats (oversize, supports, unverified).
Report structure: `references/inspection-and-validation.md`.

## Setup
Engine needs `numpy trimesh manifold3d shapely matplotlib` (run `install.ps1` or
`pip install -r requirements.txt`). The **brep** backend additionally needs
`build123d` (optional, larger — `pip install build123d`); mesh works without it.
`cad_slice` needs a slicer CLI (OrcaSlicer/PrusaSlicer) on PATH; optional.
