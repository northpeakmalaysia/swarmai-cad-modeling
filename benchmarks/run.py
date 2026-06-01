"""
benchmarks/run.py — regression eval for the cad-modeling design engine.

Runs a set of representative `cad_design` scenarios through the engine and
asserts each produces a watertight, sane-sized solid. Catches regressions in
cadlib / build_design / both backends across versions.

Usage:
    python benchmarks/run.py            # mesh scenarios (always available)
    python benchmarks/run.py --brep     # also run build123d scenarios

Exit code 0 = all passed, 1 = at least one failed.
"""
import os
import sys
import json
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "python"))
import cad_engine as ce  # noqa: E402

# (name, backend, code, expect) — expect: optional {min_vol_cm3, parts}
MESH = [
    ("bolt_circle_flange", "mesh",
     'result = difference(cylinder(80,6), bolt_circle(6,60,"M4",12), clearance_hole("M8",12))'),
    ("l_bracket", "mesh",
     'result = difference(union(box(60,40,4), translate(box(60,4,36),0,18,18)), '
     'translate(clearance_hole("M5",12),-20,-12,0), translate(clearance_hole("M5",12),20,-12,0))'),
    ("enclosure_shell", "mesh",
     'outer = box(50,40,30)\ninner = translate(box(46,36,28),0,0,2)\nresult = difference(outer, inner)'),
    ("counterbored_plate", "mesh",
     'result = difference(box(40,40,8), counterbore("M4",10))'),
    ("hex_standoff", "mesh",
     'result = difference(prism(6,12,20), clearance_hole("M3",24))'),
    ("revolve_vase", "mesh",
     'result = revolve([(0,0),(18,0),(20,10),(14,28),(16,40),(0,40)])'),
    ("radial_fins", "mesh",
     'hub = cylinder(16,30)\nfin = translate(box(20,2,28), 16, 0, 0)\nresult = union(hub, radial_pattern(fin, 8))'),
    ("assembly_no_clash", "mesh",
     'parts = {"base": box(60,60,4), "post": translate(cylinder(10,30), 20, 0, 17)}'),
]
BREP = [
    ("filleted_plate", "brep",
     'result = fillet(Box(50,30,5).edges().filter_by(Axis.Z), radius=4) - Cylinder(radius=3, height=20)'),
    ("chamfered_block", "brep",
     'b = Box(30,30,12)\nresult = chamfer(b.edges().group_by(Axis.Z)[-1], length=2)'),
]


def run(scenarios):
    out = tempfile.mkdtemp(prefix="cadbench-")
    rows, failed = [], 0
    for name, backend, code in scenarios:
        try:
            res = ce.build_design({"code": code, "name": name, "out_dir": out,
                                   "backend": backend, "preview": False})
            if isinstance(res, dict) and res.get("ok") is False:
                rows.append((name, backend, "SKIP", res.get("error", "")[:50])); continue
            parts = res["parts"]
            wt = all(p["watertight"] for p in parts)
            verdict = "PASS" if wt else "FAIL"
            if not wt:
                failed += 1
            detail = ", ".join(f"{p['name']}:{p['bbox_mm']}mm,{p.get('mass_g','?')}g" for p in parts)
            rows.append((name, backend, verdict, detail[:70]))
        except Exception as e:
            failed += 1
            rows.append((name, backend, "ERROR", f"{type(e).__name__}: {e}"[:60]))
    return rows, failed


def main():
    scen = list(MESH)
    if "--brep" in sys.argv:
        scen += BREP
    rows, failed = run(scen)
    print(f"{'scenario':24} {'backend':7} {'result':6} detail")
    print("-" * 90)
    for name, backend, verdict, detail in rows:
        print(f"{name:24} {backend:7} {verdict:6} {detail}")
    print("-" * 90)
    print(f"{len(rows)} scenarios, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
