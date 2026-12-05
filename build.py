"""Build dist/index.html from template.html + data/*.json, validating the data first.

    python3 build.py

Fails loudly if any property is missing an attribute, a cell cites an unknown source,
a log-scaled value is not positive, or a property has fewer than five reported/estimated attributes.
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "data/properties.json").read_text(encoding="utf-8"))
sources = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))

errors, est = [], 0
keys = [a["key"] for a in data["attributes"]]
logk = {a["key"] for a in data["attributes"] if a["log"]}
for p in data["properties"]:
    for k in keys:
        c = p["v"].get(k)
        if c is None or len(c) != 4:
            errors.append(f"{p['id']}: missing/malformed {k}"); continue
        v, src, is_est, _ = c
        if not isinstance(v, (int, float)): errors.append(f"{p['id']}.{k}: not numeric")
        if k in logk and v <= 0: errors.append(f"{p['id']}.{k}: log attribute must be > 0")
        if src not in sources: errors.append(f"{p['id']}.{k}: unknown source {src}")
        est += bool(is_est)
    if sum(1 for a in data["attributes"] if a["default"]) < 5:
        errors.append("fewer than five default attributes")
if errors:
    sys.exit("BUILD FAILED:\n  " + "\n  ".join(errors))

html = (ROOT / "template.html").read_text(encoding="utf-8")
html = html.replace("/*DATA*/null", json.dumps(data)).replace("/*SOURCES*/null", json.dumps(sources))
out = ROOT / "dist/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
n = len(data["properties"]) * len(keys)
print(f"OK: {len(data['properties'])} properties x {len(keys)} attributes, {est}/{n} cells estimated -> {out}")
