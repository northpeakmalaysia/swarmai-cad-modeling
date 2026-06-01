# Reference: Supported exports (STL / 3MF / GLB / STEP)

**Trigger:** choosing/producing the right output format(s) for the consumer.

## Pass `formats` to cad_design
```jsonc
{ "code": "...", "formats": ["stl", "3mf", "glb"] }   // STL is always written
```
STL is the primary and is ALWAYS produced. Others are sidecars next to it; the report's `parts[].formats` lists their paths.

## Pick by consumer
| Format | Use it for | Backend | Notes |
|---|---|---|---|
| **STL** | 3D printing (universal slicer input) | mesh & brep | Triangles only — no units metadata, no color. The default. |
| **3MF** | Modern slicers (Orca/Prusa/Bambu), multi-part + units | mesh & brep | Preferred over STL for assemblies; preserves mm + part grouping. |
| **GLB** | Web/preview, sharing a 3D view | mesh & brep | Render/visualisation, not printing. |
| **STEP** | Editable CAD, machining, hand-off to Fusion/SolidWorks | **brep only** | True B-rep; set `export_step:true` or include `"step"`. See [step-generation.md]. |
| **OBJ/PLY** | Mesh interchange / research tooling | mesh & brep | Rarely needed for printing. |

## Defaults & advice
- Single FDM part → **STL** is enough.
- Assembly or color/units matter → add **3MF**.
- User wants to edit it in CAD → **brep + STEP**.
- Sharing a preview link → add **GLB** (plus the multi-view PNG the tool already returns).

## Delivery
Report absolute paths for every file produced, and actually deliver the primary artifact to the operator (attachment / present), not just a path. Mention which format to load where ("slice the .3mf; .stl is the fallback; .step to edit").
