"""Inventory the fields real worlds use, per component and per world setting.

Only structure is published: field names, JSON types and counts, plus the values of a short allowlist of engine
vocabulary fields (VALUE_FIELDS). Three rules keep authored content out:
  1. Map keys are never published. A dict is a map when its path is in MAP_PATHS, when any key is not a camelCase
     field name or looks like an id, or when it is large; every key of a map collapses to {id}.
  2. A component path is published only when every surveyed world has it (a key only one world uses is most likely
     authored, such as an objective id). At least two worlds are required.
  3. A setting path is published only when the branch's blank world has the same path: setting structure comes from
     the official blank world, and the survey only counts how real worlds use it.
Values are published only for VALUE_FIELDS, and only values that look like engine tokens (lower-case words joined by
hyphens or in camelCase); id-shaped values are always dropped.

Usage: python -X utf8 tools/field_inventory.py <branch> [--note=...] <world.json> <world.json> [...]
Output: data/fields/<branch>.json
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IDKEY = re.compile(r"^[A-Za-z0-9_-]{8}$|^[A-Za-z0-9_-]{12}$")
FIELD = re.compile(r"^[a-z][A-Za-z0-9]*$")
TOKEN = re.compile(r"^[a-z][a-z0-9]*(?:[-A-Z][a-z0-9]+)*$")
MAX_VALUES = 40
MIN_USES = 20
# Picker values that are plain words with spaces ("very easy"). Each listed field may use them; nothing else may.
SPACED = re.compile(r"^[a-z]+(?: [a-z]+){0,2}$")
SPACED_FIELDS = {("GameMode", "difficulty")}
# Fields with a small fixed picker, published from fewer uses than MIN_USES.
MIN_USES_BY_FIELD = {("GameMode", "difficulty"): 10}
# Dicts keyed by record ids, labels or authored names.
MAP_PATHS = {("Location", "areas"), ("NPC", "portraits"), ("Quest", "objectives")}
# Engine vocabulary fields whose values may be published (component, dotted path).
VALUE_FIELDS = {
    ("Faction", "factionType"), ("Location", "complexityType"), ("Location", "detailType"),
    ("DetailGeneration", "complexityType"), ("DetailGeneration", "detailType"),
    ("NPC", "detailType"), ("NPC", "tier"), ("Quest", "detailType"), ("Quest", "status"), ("Objective", "status"),
    ("Arc", "status"), ("NarrativeEvent", "status"),
    ("TriggerDefinition", "phase"), ("TriggerDefinition", "scope"),
    ("TriggerDefinition", "conditions[].type"), ("TriggerDefinition", "conditions[].operator"),
    ("TriggerDefinition", "effects[].type"), ("TriggerDefinition", "effects[].operator"),
    ("TriggerDefinition", "effects[].operation"), ("TriggerDefinition", "effects[].source"),
    ("TriggerDefinition", "effects[].target"),
    ("QuestTrigger", "conditions[].type"), ("QuestTrigger", "conditions[].operator"),
    ("QuestTrigger", "effects[].type"), ("QuestTrigger", "effects[].operator"),
    ("NarrativeEvent", "onCompleteEffects[].type"), ("NarrativeEvent", "onCompleteEffects[].operator"),
    ("NarrativeEvent", "onCompleteEffects[].source"),
    ("Ability", "requirements[].type"), ("Trait", "requirements[].type"), ("ItemDefinition", "bonuses[].type"),
    ("WorldVoice", "effects.reverb.space"), ("GameMode", "difficulty"),
}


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


def is_map(root, path, obj):
    if (root, path.rstrip(".")) in MAP_PATHS or len(obj) > 25:
        return True
    return any(not FIELD.match(k) or (IDKEY.match(k) and not k.isalpha()) for k in obj)


def walk(obj, root, prefix, out, world, depth=0):
    """Record dotted field paths for one world. Arrays collapse to [] and maps to {id}."""
    if depth > 6 or not isinstance(obj, dict):
        return
    if is_map(root, prefix, obj):
        for v in list(obj.values())[:50]:
            add(out, prefix + "{id}", v, world)
            if isinstance(v, dict):
                walk(v, root, prefix + "{id}.", out, world, depth + 1)
        return
    for k, v in obj.items():
        p = prefix + k
        add(out, p, v, world, (root, p) in SPACED_FIELDS)
        if isinstance(v, dict):
            walk(v, root, p + ".", out, world, depth + 1)
        elif isinstance(v, list):
            for item in v[:50]:
                if isinstance(item, dict):
                    walk(item, root, p + "[].", out, world, depth + 1)


def add(out, path, v, world, spaced=False):
    rec = out[path]
    rec["types"][kind(v)] += 1
    rec["count"] += 1
    rec["worlds"].add(world)
    if isinstance(v, str):
        ok = TOKEN.match(v) or (spaced and SPACED.match(v))
        rec["values"][v if ok and len(v) <= 32 and not IDKEY.match(v) else None] += 1


def new():
    return defaultdict(lambda: {"count": 0, "types": defaultdict(int), "values": defaultdict(int), "worlds": set()})


def enum_values(r, allowed=True, min_uses=MIN_USES):
    vals = r["values"]
    if not allowed or None in vals or not vals or sum(vals.values()) < min_uses or len(vals) > MAX_VALUES:
        return None
    return dict(sorted(vals.items(), key=lambda kv: -kv[1]))


def skeleton_paths(branch):
    world = json.loads((ROOT / "skeleton" / branch / "world.json").read_text(encoding="utf-8"))
    tree = defaultdict(new)
    for k, v in world["initialGameState"].items():
        if k != "entities" and isinstance(v, dict):
            walk(v, "S:" + k, "", tree[k], 0)
    return {k: set(paths) for k, paths in tree.items()}


def main():
    branch, files = sys.argv[1], sys.argv[2:]
    note = None
    if files and files[0].startswith("--note="):
        note, files = files[0][7:], files[1:]
    if len(files) < 2:
        sys.exit("At least two worlds are needed so that single-world (authored) keys can be dropped.")
    comps, settings, records, combos = defaultdict(new), defaultdict(new), defaultdict(int), defaultdict(int)
    for w, f in enumerate(files):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        d = d.get("data", d)
        d = d.get("world", d)
        igs = d.get("initialGameState", d)
        for ent in (igs.get("entities") or {}).values():
            names = sorted(ent.get("components") or {})
            combos["+".join(names)] += 1
            for cname, cdata in (ent.get("components") or {}).items():
                records[cname] += 1
                if isinstance(cdata, dict):
                    walk(cdata, cname, "", comps[cname], w)
        for k, v in igs.items():
            if k != "entities" and isinstance(v, dict):
                walk(v, "S:" + k, "", settings[k], w)
    allowed_settings = skeleton_paths(branch)
    every = set(range(len(files)))

    def one(name, path, r):
        o = {"count": r["count"], "types": dict(r["types"])}
        ev = enum_values(r, (name, path) in VALUE_FIELDS, MIN_USES_BY_FIELD.get((name, path), MIN_USES))
        if ev:
            o["values"] = ev
        return o

    out = {"branch": branch, "worlds": len(files), "records": dict(sorted(records.items())),
           "component_sets": dict(sorted(((k, v) for k, v in combos.items() if v >= 5), key=lambda kv: -kv[1])),
           "components": {name: {p: one(name, p, r) for p, r in sorted(fields.items()) if r["worlds"] == every}
                          for name, fields in sorted(comps.items())},
           "settings": {name: {p: one(name, p, r) for p, r in sorted(fields.items()) if p in allowed_settings.get(name, set())}
                        for name, fields in sorted(settings.items()) if name in allowed_settings}}
    if note:
        out["note"] = note
    p = ROOT / "data" / "fields" / ("%s.json" % branch)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("components", len(out["components"]), "settings", len(out["settings"]), "records", sum(records.values()))


if __name__ == "__main__":
    main()
