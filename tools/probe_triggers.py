"""Probe the validator for the shape of every trigger condition type and effect type.

Sending a whole list at once gets a message the validator cuts short, so each candidate type is sent on its own as a
bare {"type": T} condition (or effect) on the starter world's trigger. For a type the validator knows, it answers with
that type's accepted shapes ("Expecting one of: ... type: T ..."). For a type it does not know, it answers with the
general list, which does not name T; such types are recorded as not accepted. Candidate names are engine vocabulary:
the types seen in real worlds, the types the validator lists, plus names that mirror them. Nothing is saved.

Output: sources/<branch>/examples/conditions.json and sources/<branch>/examples/effects.json
Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/probe_triggers.py [branch ...]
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
from shapes import COMPLETIONS, example_entry, parse_shape  # noqa: E402

CANDIDATES = {
    "conditions": sorted({
        # seen in real worlds' triggers
        "action", "action-text", "game-tick", "known-entity", "narrative-event-status", "npc-area", "npc-health",
        "npc-health-percent", "npc-in-combat", "npc-in-party", "npc-location", "npc-relationship", "party-area",
        "party-location", "party-realm", "party-region", "player-item", "player-level", "player-resource",
        "player-traits", "quest-status", "quests-completed", "read-boolean", "read-number", "read-string", "story",
        "story-start", "story-text",
        # mirrors of effect types and other likely names; the validator decides
        "time-of-day", "day", "read-array", "player-skill", "player-attribute", "player-experience", "location-hidden",
        "npc-portrait", "npc-placement", "objective-status", "arc-status", "random", "party-size", "player-gender",
        "npc-tier", "npc-known", "in-combat", "player-health", "player-health-percent", "player-ability",
        "season", "weather",
        # announced in patch notes (Sep-Nov 2026)
        "npc-in-scene", "npc-region", "npc-realm", "skill-value", "npc-type", "player-abilities", "npc-level", "action-success-level", "npc-relationship-stage",
    }),
    "effects": sorted({
        # named in the validator's (cut short) effect list
        "story", "quest-progress", "quest-objective-reveal", "quest-objective-complete", "quest-next-step-set",
        "quest-next-step-clear", "party-next-step-set", "party-next-step-clear", "quest-complete",
        "narrative-event-start", "music-track-set", "music-track-clear", "time-of-day", "day", "npc-placement",
        # seen in real worlds' triggers
        "write-string", "write-boolean", "write-number", "npc-portrait", "player-traits", "quest-init", "player-level",
        "item-add", "item-remove", "location-hidden", "party-area", "known-entity", "party-location", "party-realm",
        "npc-health", "player-resource", "npc-in-party", "npc-relationship", "quest-accept", "quest-plan",
        # mirrors and other likely names; the validator decides
        "write-array", "party-region", "npc-location", "npc-area", "npc-health-percent", "npc-in-combat",
        "npc-relationship-stage", "npc-tier", "npc-level", "quest-fail", "quest-abandon", "quest-reject",
        "quest-expire", "narrative-event-stop", "narrative-event-complete", "player-item", "player-xp",
        "player-experience", "player-skill", "player-attribute", "player-ability", "area-hidden", "region-hidden",
        "realm-hidden", "story-text", "item-tier", "game-over", "combat-start",
    }),
}

ID_FIELDS = ("npc", "npcId", "item", "itemId", "key", "resource", "resourceId", "questId", "eventId", "entity",
             "skill", "attribute", "location", "area", "region", "realm", "trait", "trackId", "objectiveId")


def ask(base, key, igs, kind, entry):
    probe = copy.deepcopy(igs)
    probe["entities"]["trig0001"]["components"]["TriggerDefinition"][kind] = [entry]
    res = json.loads(call(base + "/validate", key, {"stage": "draft", "world": {"initialGameState": probe}}))
    data = res.get("data", res)
    errs = [e for e in data.get("errors") or [] if ("." + kind) in str(e.get("path"))]
    return data.get("valid"), (errs[0].get("message") if errs else None)


def shapes_for(t, message):
    if not message or "Expecting one of:" not in message:
        return []
    body = message.split("Expecting one of:", 1)[1].rsplit("\nat entities.", 1)[0]
    out = []
    for line in body.splitlines():
        line = line.strip()
        if line and ('type: "%s"' % t) in line and line not in out:
            out.append(line)
    return out


STARTER_IDS = {"trait": "trat0001", "item": "item0001", "npc": "npc00001", "ability": "abil0001"}
TARGET = 'Partial<{ target: ("allPlayers" | "satisfyingPlayers") }>'


def cut_type_shapes(base, key, igs, kind, t, message):
    """Some lines of the general list are cut inside the type name ('type: "player-leve...') or before it. For each
    such line that could belong to T, build a full entry from the visible fields (adding one id field if needed) and
    keep the line, completed with T, when the validator accepts the entry."""
    out = []
    lines = []
    for line in (message or "").split("\n"):
        line = line.strip()
        if not line.endswith("...") or line in lines:
            continue
        m = re.search(r'type: "([a-z-]*)\.\.\.$', line)
        if (m and t.startswith(m.group(1))) or (not m and "type:" not in line and t.startswith("player-")):
            lines.append(line)
    guess = [v for k, v in STARTER_IDS.items() if k in t] + ["x"]
    for line in lines:
        ops = re.search(r'operator: \(?"([a-zA-Z]+)"', line)
        value_part = re.search(r'value: \(?([a-z]+)', line)
        values = [1] if value_part and value_part.group(1) == "number" else [True] if value_part and value_part.group(1) == "boolean" else guess
        found = None
        for value in values:
            base_entry = {"type": t}
            if ops:
                base_entry["operator"] = ops.group(1)
            if value_part:
                base_entry["value"] = value
            for extra in [None] + list(ID_FIELDS):
                entry = dict(base_entry, **({extra: "x"} if extra else {}))
                if ask(base, key, igs, kind, entry)[0]:
                    found = extra or ""
                    break
            if found is not None:
                break
        if found is None:
            continue
        # The validator accepts an entry that fits ANY line, so a line counts for T only when every operator it lists
        # is accepted (another type's line may share the first operator).
        all_ops = re.findall(r'"([a-zA-Z]+)"', (re.search(r'operator: (\([^)]*\)|"[a-zA-Z]+")', line) or [None, ''])[1] or '')
        probe_entry = dict(base_entry, **({found: "x"} if found else {}))
        if any(not ask(base, key, igs, kind, dict(probe_entry, operator=op))[0] for op in all_ops[1:]):
            continue
        idf = (", %s: string" % found) if found else ""
        m = re.search(r'type: "[a-z-]*\.\.\.$', line)
        if m:
            full = line[:m.start()] + 'type: "%s"%s })' % (t, idf)
        else:
            head = line.split("Partial<{ target:", 1)[0]
            full = head + TARGET + ' & { type: "%s"%s })' % (t, idf)
        if full not in out:
            out.append(full)
    return out


def probe_type(base, key, igs, kind, t, general=None):
    valid, message = ask(base, key, igs, kind, {"type": t})
    shapes = shapes_for(t, message)
    if valid and not shapes:  # a bare entry is accepted: its shape is in the general answer
        shapes = shapes_for(t, general)
    if not shapes and not valid:  # e.g. a missing id field answers "Expecting string"; add the common fields
        _, message2 = ask(base, key, igs, kind, {"type": t, "operator": "zzZZ9999"})
        if shapes_for(t, message2):
            message, shapes = message2, shapes_for(t, message2)
    if not shapes and not valid:
        # story/action share one shape ({ type: ("story" | "action"), query: string }), which never names the
        # type alone. Ask with the text field: a type the validator knows is then valid.
        field = "query" if kind == "conditions" else "instruction"
        valid3, _ = ask(base, key, igs, kind, {"type": t, field: "The party reaches the docks."})
        if valid3:
            m = re.search(r'\{ type: \([^)]*"%s"[^)]*\), %s: string \}(?: & Partial<\{ embeddingId: string \}>)?'
                          % (re.escape(t), field), message or "")
            shapes = [m.group(0) if m else '{ type: "%s", %s: string }' % (t, field)]
    if not shapes and not valid:
        shapes = cut_type_shapes(base, key, igs, kind, t, message)
    # Lines the validator cut short ("...") lose the id field's name. Try likely names with a full entry:
    # the one the validator accepts is the field.
    fixed = []
    for line in shapes:
        cut = re.search(r'type: "%s"(?:, ([a-zA-Z]*)[^,}]*)?\.\.\.$' % re.escape(t), line)
        if cut:
            prefix = cut.group(1) or ""
            ops = re.search(r'operator: \(?"([a-zA-Z]+)"', line)
            number = "value: number" in line
            for name in [n for n in ID_FIELDS if n.startswith(prefix)]:
                entry = {"type": t, "operator": ops.group(1) if ops else ("equals" if kind == "conditions" else "set"),
                         "value": 1 if number else "x", name: "x"}
                if ask(base, key, igs, kind, entry)[0]:
                    line = line[:cut.start()] + 'type: "%s", %s: string })' % (t, name)
                    break
        fixed.append(line)
    completed = False
    done = COMPLETIONS.get((kind, t))
    if done:
        for i, line in enumerate(fixed):
            if line.endswith("...") and done[0].startswith(line[:-3]) and all(
                    ask(base, key, igs, kind, entry)[0] == expect for entry, expect in done[1]):
                fixed[i], completed = done[0], True
    accepted = bool(fixed) or bool(valid)
    return {"type": t, "accepted": accepted, "shapes": fixed, "completed": completed,
            "message": None if fixed or not accepted else message, "bare_valid": bool(valid)}


def check_example(base, key, igs, kind, entry):
    """Validate one filled-in entry; return (valid, messages about this trigger)."""
    probe = copy.deepcopy(igs)
    probe["entities"]["trig0001"]["components"]["TriggerDefinition"][kind] = [entry]
    res = json.loads(call(base + "/validate", key, {"stage": "draft", "world": {"initialGameState": probe}}))
    data = res.get("data", res)
    notes = [{"severity": sev[:-1], "code": e.get("code"), "message": e.get("message")}
             for sev in ("errors", "warnings") for e in data.get(sev) or [] if "trig0001" in str(e.get("path"))]
    return bool(data.get("valid")), notes


def add_examples(base, key, igs, kind, rows):
    for row in rows:
        row["examples"] = []
        for line in row["shapes"]:
            shape = parse_shape(line)
            if not shape:
                continue
            entry = example_entry(kind, row["type"], shape)
            valid, notes = check_example(base, key, igs, kind, entry)
            row["examples"].append({"entry": entry, "valid": valid, "notes": notes})
            time.sleep(0.2)


def main():
    key = Path(os.environ["VOYAGE_KEY_FILE"]).read_text().strip()
    args = sys.argv[1:]
    kinds = [k for k in ("conditions", "effects") if "--" + k in args] or ["conditions", "effects"]
    only = [a for a in args if not a.startswith("--")]
    for branch, base in BRANCHES.items():
        if only and branch not in only:
            continue
        world = json.loads((ROOT / "skeleton" / branch / "world.json").read_text(encoding="utf-8"))
        starter = json.loads((ROOT / "sources" / branch / "examples" / "starter.json").read_text(encoding="utf-8"))
        igs = copy.deepcopy(world["initialGameState"])
        igs.setdefault("entities", {}).update(copy.deepcopy(starter["entities"]))
        for kind in kinds:
            if "--examples-only" in args:  # refill examples in the saved file without probing the types again
                path = ROOT / "sources" / branch / "examples" / (kind + ".json")
                doc = json.loads(path.read_text(encoding="utf-8"))
                add_examples(base, key, igs, kind, [r for r in doc[kind] if r["accepted"]])
                write("sources/%s/examples/%s.json" % (branch, kind), doc)
                print(branch, kind, "examples valid", sum(e["valid"] for r in doc[kind] for e in r.get("examples", [])),
                      "of", sum(len(r.get("examples", [])) for r in doc[kind]))
                continue
            rows = []
            # Every type the general answer names in full is a candidate too.
            _, general = ask(base, key, igs, kind, {"type": "zzZZ9999"})
            named = set(re.findall(r'type: "([a-z][a-z-]*)"', general or ""))
            for t in sorted(set(CANDIDATES[kind]) | named):
                rows.append(probe_type(base, key, igs, kind, t, general))
                time.sleep(0.25)
            add_examples(base, key, igs, kind, [r for r in rows if r["accepted"]])
            noun = kind[:-1]
            write("sources/%s/examples/%s.json" % (branch, kind), {
                "branch": branch,
                "method": "Each candidate %s type was sent alone as {\"type\": T} (and, when that named no shape, with "
                          "a bogus operator) on the starter world's trigger, to POST /validate at the draft stage. "
                          "shapes = the lines of the validator's answer that name the type. accepted=false means the "
                          "answer did not name the type, so the validator does not know it. bare_valid=true means a "
                          "bare {\"type\": T} was accepted as it is. examples = each shape filled in with the starter world's ids "
                          "(and placeholder names), validated on its own; notes = the validator's messages about it. "
                          "Nothing was saved." % noun,
                kind: rows})
            print(branch, kind, "accepted", sum(r["accepted"] for r in rows), "of", len(rows),
                  "| no shape:", [r["type"] for r in rows if r["accepted"] and not r["shapes"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
