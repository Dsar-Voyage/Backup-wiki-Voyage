"""Small example worlds, one per trigger recipe, each proved with the official validator.

Every example is the branch's starter world (sources/<branch>/examples/starter.json) plus a few records that show one
pattern from the Trigger recipes article. The whole document is sent to POST /validate at the draft and publish
stages. Nothing is saved. Validation shows the records are well formed; how the pattern behaves in play is the
evidence in the linked recipe, not something this run tests.

Output: sources/<branch>/examples/features.json
Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/build_feature_examples.py [branch ...]
"""
import copy
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_sources import BRANCHES, ROOT, call, write  # noqa: E402
from wiki_common import article_example, example_document, named_roles  # noqa: E402


def trigger(name, conditions, effects, recurring=False, script=None):
    t = {"name": name, "recurring": recurring, "conditions": conditions, "effects": effects}
    if script:
        t["script"] = script
    return {"TriggerDefinition": t, "Template": {}}


FEATURES = [
    {
        "slug": "script-decides",
        "title": "A script decides and pushes the effects",
        "recipe": "2-let-the-script-decide-and-push-the-effects",
        "about": "The typed effects list is empty and the script, wrapped in a function, pushes the story note. "
                 "If the script is skipped or throws, nothing applies instead of half the work.",
        "records": {
            "exmp0001": trigger("Night market opens",
                                [{"type": "story", "query": "The party reaches the town square after dark."}], [],
                                recurring=True,
                                script="(function () {\n  if (storage.marketOpen === \"yes\") return;\n"
                                       "  storage.marketOpen = \"yes\";\n"
                                       "  effects.push({ type: \"story\", instruction: \"Lanterns go up over the night market.\" });\n})();"),
        },
    },
    {
        "slug": "one-shot-done-flag",
        "title": "A one-shot that retries until it is done",
        "recipe": "7-a-one-shot-that-retries-until-it-is-done",
        "about": "A recurring trigger gated on a done flag. The script does the work and sets the flag in the same run, "
                 "so a skipped run lands neither and the trigger tries again next turn.",
        "records": {
            "exmp0101": trigger("Festival bells",
                                [{"type": "story", "query": "The festival begins in Gullhaven."},
                                 {"type": "read-boolean", "operator": "equals", "value": False, "key": "festivalOpened"}],
                                [], recurring=True,
                                script="(function () {\n"
                                       "  effects.push({ type: \"story\", instruction: \"The festival bells ring for the first time.\" });\n"
                                       "  effects.push({ type: \"write-boolean\", key: \"festivalOpened\", operator: \"set\", value: true });\n})();"),
        },
    },
    {
        "slug": "step-counter",
        "title": "Count steps across turns",
        "recipe": "5-count-steps-across-turns",
        "about": "An end-of-step trigger asks whether that step ended and moves a counter on; a note trigger gated on "
                 "the counter tells the narrator exactly what happens next.",
        "records": {
            "exmp0201": trigger("Round 2 ends",
                                [{"type": "story", "query": "The second boat race ends in the story. A recap of an earlier race does not count."},
                                 {"type": "read-number", "operator": "equals", "value": 2, "key": "round"}],
                                [{"type": "write-number", "key": "round", "operator": "set", "value": 3}]),
            "exmp0202": trigger("Round 3 note",
                                [{"type": "read-number", "operator": "equals", "value": 3, "key": "round"}],
                                [{"type": "story", "instruction": "The third and last boat race starts now: the Gullhaven crew against the harbor guard. After it, the regatta is over."}]),
        },
    },
    {
        "slug": "npc-moves-here",
        "title": "Bring an NPC onto the scene",
        "recipe": "3-stay-under-10-effects-per-trigger",
        "about": "A typed npc-placement effect moves an NPC to the party; the story note goes first, because a trigger "
                 "applies at most 10 effects in a turn.",
        "records": {
            "exmp0301": trigger("Mara comes down to the docks",
                                [{"type": "story", "query": "The player sends for Mara Venn while at the docks."}],
                                [{"type": "story", "instruction": "Mara Venn hurries down from the inn, drying her hands."},
                                 {"type": "npc-placement", "npc": "npc00001", "operation": "moveHere"}]),
        },
    },
    {
        "slug": "flag-then-typed-record",
        "title": "A script sets a flag, a typed trigger names the record",
        "recipe": "10-add-new-v38-records-through-typed-triggers",
        "about": "The script never names a record. It sets a flag; a typed trigger gated on the flag adds the item by "
                 "its id and clears the flag, so the id is converted correctly when the world is saved.",
        "records": {
            "exmp0401": trigger("Mara decides to arm the player",
                                [{"type": "story", "query": "Mara Venn agrees to lend the player a knife."}], [],
                                script="(function () {\n"
                                       "  effects.push({ type: \"write-boolean\", key: \"giveKnife\", operator: \"set\", value: true });\n})();"),
            "exmp0402": trigger("Give the knife",
                                [{"type": "read-boolean", "operator": "equals", "value": True, "key": "giveKnife"}],
                                [{"type": "item-add", "item": "item0001", "quantity": 1},
                                 {"type": "write-boolean", "key": "giveKnife", "operator": "set", "value": False}],
                                recurring=True),
        },
    },
]


# Examples taken whole from an article: the article's final world is the download (records and settings read from the article itself).
# Options: base "blank" (no starter records), settings (merged into the blank world), article (slug) instead of a recipe.
ARTICLE_FEATURES = [
    {
        "slug": "first-world",
        "title": "Your first world",
        "article": "first-world",
        "base": "blank",
        "about": "The finished world from the Your first world walkthrough: a realm, a region, a lighthouse with one area, a keeper, "
                 "a story start, a premade character and a keyword trigger, on the blank world with the article's narrator style.",
    },
]


def features(branch):
    out = list(FEATURES)
    for f in ARTICLE_FEATURES:
        found = article_example(f["article"], branch)
        if found:
            out.append(dict(f, records=found["records"], settings=found["settings"]))
    return out


def validate(base, key, igs, stage):
    res = json.loads(call(base + "/validate", key, {"stage": stage, "world": {"initialGameState": igs}}))
    data = res.get("data", res)
    errors = data.get("errors", res.get("error")) or []
    if isinstance(errors, dict):  # a request-level rejection (invalid_game_state) instead of a validation report
        errors = [errors]
    return {"valid": data.get("valid"), "errors": errors,
            "warnings": data.get("warnings", []) or []}


def document(branch, feature):
    """The exact document validated: blank world (+ starter records unless base is "blank") + settings + the example's records,
    converted to the branch's Name / Description layout (the starter's named_components)."""
    world = json.loads((ROOT / "skeleton" / branch / "world.json").read_text(encoding="utf-8"))
    starter = json.loads((ROOT / "sources" / branch / "examples" / "starter.json").read_text(encoding="utf-8"))
    return example_document(world["initialGameState"], starter["entities"], feature, named_roles(starter))


def main():
    key = Path(os.environ["VOYAGE_KEY_FILE"]).read_text().strip()
    only = sys.argv[1:]
    for branch, base in BRANCHES.items():
        if only and branch not in only:
            continue
        out = []
        for f in features(branch):
            igs = document(branch, f)
            stages = {s: validate(base, key, igs, s) for s in ("draft", "publish")}
            out.append(dict(f, validation=stages))
            print(branch, f["slug"], {s: (r["valid"], len(r["errors"]), len(r["warnings"])) for s, r in stages.items()})
            for s, r in stages.items():
                for e in r["errors"][:3]:
                    print("   ", s, "ERROR", json.dumps(e)[:300])
        write("sources/%s/examples/features.json" % branch, {
            "branch": branch,
            "note": "Each example is this branch's starter world plus the records shown, sent to POST /validate at the "
                    "draft and publish stages. Nothing was saved. Validation shows the records are well formed; play "
                    "behavior is the evidence in the linked recipe.",
            "features": out})
    return 0


if __name__ == "__main__":
    sys.exit(main())
