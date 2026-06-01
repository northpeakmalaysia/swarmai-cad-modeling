# Reference: STEP generation & part-vs-assembly

**Trigger:** you need STEP/STP output (editable mechanical interchange), or you're deciding single-part vs assembly output. STEP requires the **brep** backend.

## STEP comes from the brep backend only
Mesh (trimesh) output is tessellated triangles — it can export STL/3MF/GLB but **not** true STEP. For STEP you must use `cad_design` with `backend: "brep"` (build123d / OpenCascade).

```jsonc
// cad_design
{ "code": "...", "backend": "brep", "export_step": true, "formats": ["stl","step"] }
```
`export_step: true` (or including `"step"` in `formats`) writes a `.step` next to the STL. The STL is still produced for printing + preview.

## Part vs assembly
- **Single part:** `result = <solid>` → one STL (+ optional STEP), named after `name`.
- **Assembly:** `parts = {"base": ..., "lid": ...}` → one STL/STEP per part, plus a combined multi-view preview. Position parts in their final relative locations (see [positioning.md]) so the preview and interference check are meaningful.
- Prefer an assembly (named parts) whenever pieces are printed/handled separately or have functional mating relationships.

## After generation — always inspect
1. Read the returned `parts[].watertight` / `printable`.
2. For assemblies, run `cad_inspect` with all part `paths` → confirm `interference.clash_free`.
3. View the `preview` PNG with `analyze_image` ([snapshot-review.md]).
4. Report mass + bbox + verdict ([inspection-and-validation.md]).

## When STEP isn't needed
If the part is purely for FDM printing and won't be re-opened in CAD, the **mesh** backend is faster and always available — skip brep/STEP. Use STEP when the user wants to edit it in Fusion/SolidWorks/FreeCAD or send it for machining.
