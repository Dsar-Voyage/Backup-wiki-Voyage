"""Inventory the fields real worlds use, per component and per world setting. Names, types and counts only:
no values from the worlds are kept, so no world content is published.

Usage: python -X utf8 tools/field_inventory.py <branch> <world.json> [<world.json> ...]
Output: data/fields/<branch>.json
"""
import json
import sys
from collections import defaultdict
from pathlib import Path
import re

IDKEY = re.compile(r"^[A-Za-z0-9_-]{8}$")
FIELD = re.compile(r"^[a-z][A-Za-z0-9]*$")

ROOT = Path(__file__).resolve().parents[1]


def kind(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "boolean"
    if isinstance(v, (int, float)):
        return "number"
    if isinstance(v, str):
        return "string"
    if isinstance(v, list):
        return "array"
    return "object"


def walk(obj, prefix, out, depth=0):
    """Record dotted field paths. Arrays and id-keyed maps collapse to [] and {id}."""
    if depth > 6 or not isinstance(obj, dict):
        return
    # Voyage field names are camelCase; a dict keyed by ids, names or numbers is a map, not a record
    notfield = sum(1 for k in obj if not FIELD.match(k) or (IDKEY.match(k) and not k.isalpha()))
    if len(obj) > 25 or (len(obj) >= 2 and notfield >= max(1, len(obj) * 2 // 3)):
        for v in list(obj.values())[:50]:
            rec = out[prefix + "{id}"]
            rec["types"][kind(v)] += 1
            rec["count"] += 1
            if isinstance(v, dict):
                walk(v, prefix + "{id}.", out, depth + 1)
        return
    for k, v in obj.items():
        p = prefix + k
        rec = out[p]
        rec["types"][kind(v)] += 1
        rec["count"] += 1
        if isinstance(v, dict):
            walk(v, p + ".", out, depth + 1)
        elif isinstance(v, list):
            for item in v[:50]:
                if isinstance(item, dict):
                    walk(item, p + "[].", out, depth + 1)


def new():
    return defaultdict(lambda: {"count": 0, "types": defaultdict(int)})


def main():
    branch, files = sys.argv[1], sys.argv[2:]
    comps = defaultdict(new)
    settings = defaultdict(new)
    records = defaultdict(int)
    for f in files:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        d = d.get("data", d)
        d = d.get("world", d)
        igs = d.get("initialGameState", d)
        for eid, ent in (igs.get("entities") or {}).items():
            for cname, cdata in (ent.get("components") or {}).items():
                records[cname] += 1
                if isinstance(cdata, dict):
                    walk(cdata, "", comps[cname])
        for k, v in igs.items():
            if k != "entities" and isinstance(v, dict) and "entities" in igs:
                walk(v, "", settings[k])

    def dump(tree):
        return {name: {p: {"count": r["count"], "types": dict(r["types"])} for p, r in sorted(fields.items())}
                for name, fields in sorted(tree.items())}

    out = {"branch": branch, "worlds": len(files), "records": dict(sorted(records.items())),
           "components": dump(comps), "settings": dump(settings)}
    p = ROOT / "data" / "fields" / ("%s.json" % branch)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("components", len(out["components"]), "settings", len(out["settings"]), "records", sum(records.values()))


if __name__ == "__main__":
    main()
