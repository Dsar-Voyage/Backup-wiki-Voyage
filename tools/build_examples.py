"""Build a small starter world for every branch and prove it with the official validator.

The starter holds one of each common record (realm, region, location, two areas, faction, NPC, lore, item, trigger,
story start, voice, NPC type, ability, trait, trait category, premade character, game mode, quest), wired together
by id. The document format is chosen from the branch's blank world: heroesVersion 38 uses the record-per-component
layout, 39 and later use the split place components (Place, Name, Description, Transform, ...). On 39 the validator
and the branch's agent guide decide which other record types keep their name and text in the shared Name / Description
components (Voyage 2.67: the guide's "Components each type uses" list, plus "<Type> requires Name." errors and
unknown-field warnings); those types are converted (wiki_common.split_named) until the starter validates, and the list
is written to starter.json as named_components (the feature examples and the Template probe convert theirs the same way).

Each branch's starter is sent to POST /validate at the draft and publish stages. Nothing is saved.
Then every reference field is probed: the field is pointed at an id that does not exist and the validator's
answer (code, message, allowed ids) is recorded. That answer is the evidence for the links table.

Output: sources/<branch>/examples/starter.json and sources/<branch>/examples/links.json

Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/build_examples.py
"""
import copy
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_sources import BRANCHES, ROOT, call, write  # noqa: E402
from wiki_common import NAMED_MOVES, guide_named_roles, split_named  # noqa: E402

BOGUS = "zzZZ9999"
# Records the server treats as world definitions (it keeps Template on them). Trait and Quest fail validation
# with "not listed by any owner" when Template is missing; the others are given it to match downloaded worlds.
WORLD_DEFINITIONS = {"ItemDefinition", "NPCType", "Resource", "Skill", "Ability", "StoryStart", "GameMode", "Trait",
                     "TraitCategory", "PremadeCharacter", "Quest", "Arc", "QuestTrigger", "TriggerDefinition",
                     "NarrativeEvent", "WorldVoice"}

# Neutral description of the starter world. Places keep their prod-style fields here and are converted for v39+.
PLACES = {
    "realm001": ("Realm", None, "The Known Lands", "The only realm in this starter world.", None, (0, 0)),
    "regn0001": ("Region", "realm001", "Saltmarsh Coast", "A windy coast of marsh and fishing villages.", None, (0, 0)),
    "loc00001": ("Location", "regn0001", "Gullhaven", "A small fishing town on stilts.",
                 "The innkeeper smuggles salt.", (10, 10)),
    "area0001": ("Area", "loc00001", "The Docks", "Creaking piers and drying nets.", None, (0, 0)),
    "area0002": ("Area", "loc00001", "The Lantern Inn", "A warm inn above the harbor.", None, (0, 0)),
}
AREA_PATHS = {"area0001": ["area0002"], "area0002": ["area0001"]}
FACTION = ("fact0001", "Net Menders' Guild", "The fishers' guild that runs the town.", "minor")
RECORDS = {
    "npc00001": {"NPC": {"name": "Mara Venn", "basicInfo": "The innkeeper of the Lantern Inn.",
                         "currentLocation": "loc00001", "currentArea": "area0002", "faction": "fact0001",
                         "worldVoiceId": "voic0001", "type": "ntyp0001"}},
    "lore0001": {"WorldLore": {"name": "The Grey Tide",
                               "text": "Once a year the sea turns grey and the fish vanish for a week."}},
    "item0001": {"ItemDefinition": {"name": "Gutting Knife", "category": "Weapon",
                                    "description": "A short, sharp fishing knife.", "bonuses": []}},
    "trig0001": {"TriggerDefinition": {"name": "Inn welcome",
                                       "conditions": [{"type": "story", "query": "The player enters the Lantern Inn"}],
                                       "effects": [{"type": "story", "instruction": "Mara greets the player by the fire."}]}},
    "voic0001": {"WorldVoice": {"label": "Innkeeper", "voiceTag": "warm older woman, coastal accent"}},
    "ntyp0001": {"NPCType": {"name": "Townsfolk", "description": "Ordinary people of the coast.",
                             "vulnerabilities": [], "resistances": [], "immunities": []}},
    "abil0001": {"Ability": {"name": "Steady Hands", "description": "Calm focus under pressure.",
                             "requirements": [], "bonus": 1, "cooldown": 3}},
    "trat0001": {"Trait": {"name": "Sea-Born", "description": "Raised on the water.",
                           "traitNarrativeEffects": "The character knows boats and weather.",
                           "skills": [], "attributes": [], "resources": [],
                           "startingItems": [{"item": "item0001", "quantity": 1}], "abilities": ["abil0001"],
                           "requirements": [], "unlockedBy": [], "excludedBy": []}},
    "tcat0001": {"TraitCategory": {"name": "Upbringing", "maxSelections": 1, "traits": ["trat0001"]}},
    "prem0001": {"PremadeCharacter": {"name": "Tobin Reed", "gender": "male",
                                      "description": "A young deckhand looking for work.", "traits": ["trat0001"]}},
    "mode0001": {"GameMode": {"name": "Standard", "description": "The usual experience.",
                              "instructions": "Keep the tone grounded and coastal."}},
    "ques0001": {"Quest": {"name": "Fresh Nets", "questSource": "npc00001", "questLocation": "loc00001",
                           "creationTick": 0, "detailType": "basic", "status": "available",
                           "mainObjective": "Bring Mara new nets."}},
    "strt0001": {"StoryStart": {"name": "Arrival", "description": "You arrive in Gullhaven by boat.",
                                "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
                                "locations": ["loc00001"], "locationAreas": ["area0001"],
                                "startingQuests": ["ques0001"], "startingPartyNPCs": ["npc00001"],
                                "startingItems": [{"item": "item0001", "quantity": 1}]}},
}


def transform(parent, xy):
    t = {"position": {"x": xy[0], "y": xy[1], "z": 0}, "rotation": {"x": 0, "y": 0, "z": 0},
         "scale": {"x": 1, "y": 1, "z": 1}}
    if parent:
        t["parentId"] = parent
    return t


def starter_v38():
    ents = {}
    areas_of = {}
    for pid, (role, parent, name, desc, secret, xy) in PLACES.items():
        if role == "Area":
            areas_of.setdefault(parent, {})[pid] = True
    for pid, (role, parent, name, desc, secret, xy) in PLACES.items():
        if role == "Area":
            comp = {"name": name, "description": desc, "paths": AREA_PATHS.get(pid, [])}
        else:
            comp = {"name": name, "basicInfo": desc}
            if secret:
                comp["hiddenInfo"] = secret
            if role in ("Region", "Location"):
                comp.update({"x": xy[0], "y": xy[1]})
            if role == "Region":
                comp.update({"realm": parent, "factions": [FACTION[0]]})
            if role == "Location":
                comp.update({"region": parent, "areas": areas_of.get(pid, {})})
        ents[pid] = {"id": pid, "components": {role: comp}}
    fid, fname, fdesc, ftype = FACTION
    ents[fid] = {"id": fid, "components": {"Faction": {"name": fname, "basicInfo": fdesc, "factionType": ftype}}}
    add_records(ents)
    return ents


def starter_v39():
    """Alpha place model, compatibility revision 3 (Dec 9, 2026): every place has Place; parents and the region's map
    cell live on the role component (Region.parentRealm/gridPosition, Location.parentRegion, Area.parentLocation);
    Transform is server-managed. A full document that adds a Location with Transform.position fails POST /validate
    with game-state.invariant.spatial-edit, so new Locations leave Transform out and the server places them."""
    ents = {}
    entry = {}
    for pid, (role, parent, name, desc, secret, xy) in PLACES.items():
        if role == "Area":
            entry.setdefault(parent, pid)
    for pid, (role, parent, name, desc, secret, xy) in PLACES.items():
        comps = {role: {}, "Place": {}, "Name": {"name": name}, "Description": {"text": desc}}
        if role != "Area":
            comps["Discovery"] = {"initialKnown": True}
        if secret:
            comps["Secrets"] = {"text": secret}
        if role == "Region":
            comps[role] = {"parentRealm": parent, "gridPosition": {"x": xy[0], "y": xy[1]}}
        if role == "Location":
            comps[role] = {"parentRegion": parent, "entryAreaId": entry[pid]}
            comps["DetailGeneration"] = {"complexityType": "simple", "detailType": "basic"}
            comps["CircleCollider2D"] = {"radius": 1}
            comps["FactionPresence"] = {"factionIds": [FACTION[0]]}
        if role == "Area":
            comps[role] = {"parentLocation": parent}
            comps["PlacePaths"] = {"placeIds": AREA_PATHS.get(pid, [])}
        ents[pid] = {"id": pid, "components": comps}
    fid, fname, fdesc, ftype = FACTION
    ents[fid] = {"id": fid, "components": {"Faction": {"factionType": ftype}, "Name": {"name": fname},
                                           "Description": {"text": fdesc}, "Discovery": {"initialKnown": True}}}
    add_records(ents)
    return ents


def add_records(ents):
    for rid, comps in RECORDS.items():
        c = copy.deepcopy(comps)
        if any(k in WORLD_DEFINITIONS for k in c):
            c["Template"] = {}
        ents[rid] = {"id": rid, "components": c}


def validate(base, key, world, ents, stage):
    igs = copy.deepcopy(world["initialGameState"])
    igs.setdefault("entities", {}).update(ents)
    res = json.loads(call(base + "/validate", key, {"stage": stage, "world": {"initialGameState": igs}}))
    data = res.get("data", res)
    errors = data.get("errors", res.get("error")) or []
    if isinstance(errors, dict):  # a request-level rejection (invalid_game_state) instead of a validation report
        errors = [errors]
    return {"valid": data.get("valid"), "errors": errors,
            "warnings": data.get("warnings", []) or []}


def roles_to_name(result):
    """Record types the validator wants in the Name / Description layout: "<Type> requires <Component>." errors for a
    component NAMED_MOVES puts on that type, and unknown-field warnings for a field NAMED_MOVES moves off it."""
    roles = set()
    for item in result["errors"]:
        m = re.match(r"^(\w+) requires (\w+)\.$", item.get("message") or "")
        if m and m.group(2) in {c for _, c, _ in NAMED_MOVES.get(m.group(1), ())}:
            roles.add(m.group(1))
    for item in result["warnings"]:
        m = re.search(r"\.components\.(\w+)\.(\w+)$", item.get("path") or "")
        if item.get("code") == "game-state.schema.unknown-field" and m and \
                m.group(2) in {old for old, _, _ in NAMED_MOVES.get(m.group(1), ())}:
            roles.add(m.group(1))
    return roles


def starter_for(base, key, world, version, guide=""):
    """(layout, entities, validation, named roles) for one branch. v39: start from the types the agent guide lists with
    Name / Description, convert the record types the validator names (roles_to_name) and validate again, until it names
    no new type (at most four rounds)."""
    if (version or 0) < 39:
        ents = starter_v38()
        return "v38-components", ents, {s: validate(base, key, world, ents, s) for s in ("draft", "publish")}, []
    plain = starter_v39()
    roles = set(guide_named_roles(guide))
    for _ in range(4):
        ents = split_named(plain, roles)
        draft = validate(base, key, world, ents, "draft")
        new = roles_to_name(draft) - roles
        if draft["valid"] or not new:
            break
        roles |= new
    stages = {"draft": draft, "publish": validate(base, key, world, ents, "publish")}
    return ("v39-split-places-named-components" if roles else "v39-split-places"), ents, stages, sorted(roles)


def reference_fields(ents):
    """Every string or list-of-strings field whose value is an id in the starter: (entity, component, path, kind)."""
    ids = set(ents)
    out = []
    for eid, ent in ents.items():
        for comp, body in ent["components"].items():
            for path, value in walk(body):
                if isinstance(value, str) and value in ids:
                    out.append((eid, comp, path, "string"))
                elif isinstance(value, list) and value and all(isinstance(v, str) and v in ids for v in value):
                    out.append((eid, comp, path, "list"))
            if isinstance(body, dict):
                for k, v in body.items():  # id-keyed maps such as Location.areas
                    if isinstance(v, dict) and v and all(x in ids for x in v):
                        out.append((eid, comp, [k, "{id}"], "map"))
    return out


def walk(obj, path=None):
    path = path or []
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield path + [k], v
            if isinstance(v, (dict, list)) and not (isinstance(v, list) and v and all(isinstance(x, str) for x in v)):
                yield from walk(v, path + [k])
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, dict):
                yield from walk(v, path + [i])


def set_path(body, path, value):
    cur = body
    for p in path[:-1]:
        cur = cur[p]
    cur[path[-1]] = value


def get_path(body, path):
    cur = body
    for p in path:
        cur = cur[p]
    return cur


def probe_links(base, key, world, ents):
    names = {}
    for eid, ent in ents.items():
        c = ent["components"]
        nm = (c.get("Name") or {}).get("name")
        for comp, body in c.items():
            if isinstance(body, dict):
                nm = nm or body.get("name") or body.get("label")
        names[eid] = nm
    types = {eid: target_type(ent) for eid, ent in ents.items()}
    rows = []
    seen = set()
    for eid, comp, path, kind in reference_fields(ents):
        if (types[eid], comp, ".".join(str(x) for x in path)) in seen:
            continue
        probe = copy.deepcopy(ents)
        body = probe[eid]["components"][comp]
        if kind == "map":
            original = list(body[path[0]])
            body[path[0]] = {BOGUS: True}
        else:
            original = get_path(body, path)
            set_path(body, path, [BOGUS] if kind == "list" else BOGUS)
        res = validate(base, key, world, probe, "draft")
        pub = validate(base, key, world, probe, "publish")
        hits = [i for i in res["errors"] + res["warnings"] if BOGUS in (i.get("message") or "")]
        pub_hits = [i for i in pub["errors"] + pub["warnings"] if BOGUS in (i.get("message") or "")]
        original_ids = original if isinstance(original, list) else [original]
        key_ = (types[eid], comp, ".".join(str(x) for x in path))
        if key_ in seen:
            continue
        seen.add(key_)
        rows.append({
            "record": types[eid],
            "component": comp,
            "field": ".".join(str(p) for p in path),
            "shape": kind,
            "example_value_ids": original_ids,
            "example_targets": sorted({types[i] for i in original_ids if i in types}),
            "validator": [{"severity": "error" if i in res["errors"] else "warning", "code": i.get("code"),
                           "path": i.get("path"), "message": i.get("message")} for i in hits],
            "verdict": {"draft": {"valid": res["valid"], "errors": len(res["errors"]), "warnings": len(res["warnings"])},
                        "publish": {"valid": pub["valid"], "errors": len(pub["errors"]), "warnings": len(pub["warnings"]),
                                    "mentions_bad_id": [{"severity": "error" if i in pub["errors"] else "warning",
                                                         "code": i.get("code")} for i in pub_hits]}},
            "allowed_ids_named": allowed_ids(hits, names),
            "checked": bool(hits),
        })
        time.sleep(0.3)
    return rows


VOCAB = [  # (component, list field) whose entries are typed unions; an unknown type makes the validator list them
    ("TriggerDefinition", "effects"), ("TriggerDefinition", "conditions"),
    ("QuestTrigger", "effects"), ("QuestTrigger", "conditions"),
]


def probe_vocab(base, key, world, ents):
    out = []
    for comp, field in VOCAB:
        probe = copy.deepcopy(ents)
        rid = next(i for i, e in probe.items() if comp in e["components"]) if any(
            comp in e["components"] for e in probe.values()) else None
        if rid is None:
            rid = "voc00001"
            probe[rid] = {"id": rid, "components": {comp: {"name": "probe", "conditions": [], "effects": []},
                                                    "Template": {}}}
        probe[rid]["components"][comp][field] = [{"type": BOGUS}]
        res = validate(base, key, world, probe, "draft")
        hits = [i for i in res["errors"] if (i.get("path") or "").endswith("%s.%s[0]" % (comp, field))]
        out.append({"component": comp, "field": field,
                    "message": hits[0].get("message") if hits else None,
                    "variants": variants(hits[0].get("message") if hits else ""),
                    "complete": False})
        out[-1]["complete"] = bool(out[-1]["variants"]) and not any(v["truncated"] for v in out[-1]["variants"])
        time.sleep(0.3)
    return out


def variants(message):
    """The validator lists one accepted entry shape per line after 'Expecting one of:'. Group the unique lines by
    type. A line the validator cut short (it ends in '...') is kept and marked truncated."""
    seen = {}
    if not message or "Expecting one of:" not in message:
        return []
    body = message.split("Expecting one of:", 1)[1].rsplit("\nat entities.", 1)[0]
    for line in body.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.search(r'type: "([a-z-]+)"', line)
        if m:
            key = m.group(1)
        else:
            frag = re.search(r'type: "([a-z-]*)', line)
            key = "(cut off) " + (frag.group(1) if frag else line[:24])
        seen.setdefault(key, [])
        if line not in seen[key]:
            seen[key].append(line)
    return [{"type": t, "shapes": v, "truncated": t.startswith("(cut off)") or any(x.endswith("...") for x in v)}
            for t, v in sorted(seen.items())]


def allowed_ids(hits, names):
    out = set()
    for h in hits:
        for m in re.finditer(r"\(([A-Za-z0-9_-]{8})\)", h.get("message") or ""):
            if m.group(1) in names:
                out.add(m.group(1))
    return sorted(out)


def target_type(ent):
    for role in ("Realm", "Region", "Location", "Area", "Faction", "NPC", "WorldLore", "ItemDefinition", "NPCType",
                 "Ability", "Trait", "TraitCategory", "PremadeCharacter", "GameMode", "Quest", "StoryStart",
                 "TriggerDefinition", "WorldVoice", "Resource", "Skill"):
        if role in ent["components"]:
            return role
    return "?"


def main():
    key = Path(os.environ["VOYAGE_KEY_FILE"]).read_text().strip()
    only = sys.argv[1:]
    for branch, base in BRANCHES.items():
        if only and branch not in only:
            continue
        world = json.loads((ROOT / "skeleton" / branch / "world.json").read_text(encoding="utf-8"))
        version = world["initialGameState"].get("heroesVersion")
        guide = (ROOT / "sources" / branch / "agent-guide.md").read_text(encoding="utf-8-sig")
        layout, ents, stages, named = starter_for(base, key, world, version, guide)
        write("sources/%s/examples/starter.json" % branch, {
            "branch": branch, "heroesVersion": version,
            "compatibilityRevision": world["initialGameState"].get("compatibilityRevision"),
            "layout": layout,
            "named_components": named,
            "note": "Starter entities added to this branch's blank world and sent to POST /validate. Nothing was saved.",
            "entities": ents, "validation": stages,
        })
        print(branch, layout, named, {s: (r["valid"], len(r["errors"]), len(r["warnings"])) for s, r in stages.items()})
        for s_, r in stages.items():
            for e in r["errors"][:9]:
                print("   ", s_, "ERROR", e.get("code"), e.get("path"), (e.get("message") or "")[:200])
        rows = probe_links(base, key, world, ents)
        write("sources/%s/examples/links.json" % branch, {
            "branch": branch, "bogus_id": BOGUS,
            "method": "Each reference field in the starter was pointed at an id that does not exist and the world was sent "
                      "to POST /validate at the draft and publish stages. validator = draft diagnostics whose message "
                      "mentions the substituted id; verdict = the overall result at each stage. checked=false means no "
                      "draft diagnostic mentioning the substituted id was recorded in this probe; it does not show what "
                      "a save would do.",
            "links": rows})
        print(branch, "links", len(rows), "checked", sum(r["checked"] for r in rows))
        vocab = probe_vocab(base, key, world, ents)
        write("sources/%s/examples/vocab.json" % branch, {
            "branch": branch,
            "method": "An entry with an unknown type was sent; the validator's message lists the accepted entry shapes. "
                      "complete=false means the validator cut at least one line short, so the list or a shape may be "
                      "missing parts. Types marked '(cut off)' were truncated inside their name.",
            "lists": vocab})
        print(branch, "vocab", [(v["component"], v["field"], len(v["variants"]), v["complete"]) for v in vocab])
    return 0


if __name__ == "__main__":
    sys.exit(main())
