"""Ask the official validator what each record type needs, on every branch.

For each creator-editable component, sends the blank skeleton plus one entity holding an EMPTY component and
records the errors and warnings the validator returns (paths + messages). Nothing is saved: /validate is read-only.
Output: sources/<branch>/probes/<Component>.json

Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/probe_components.py
"""
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_sources import BRANCHES, ROOT, call, write  # noqa: E402

COMPONENTS = ["Realm", "Region", "Location", "Area", "Faction", "NPC", "WorldLore", "ItemDefinition", "NPCType",
              "Resource", "Skill", "Ability", "StoryStart", "GameMode", "Trait", "TraitCategory", "PremadeCharacter",
              "Quest", "Arc", "QuestTrigger", "TriggerDefinition", "NarrativeEvent", "WorldVoice"]
PROBE_ID = "PrObE001"


def main():
    key = Path(os.environ["VOYAGE_KEY_FILE"]).read_text().strip()
    for branch, base in BRANCHES.items():
        world = json.loads((ROOT / "skeleton" / branch / "world.json").read_text(encoding="utf-8"))
        for comp in COMPONENTS:
            igs = json.loads(json.dumps(world["initialGameState"]))
            igs.setdefault("entities", {})[PROBE_ID] = {"id": PROBE_ID, "components": {comp: {}}}
            res = json.loads(call(base + "/validate", key, {"stage": "draft", "world": {"initialGameState": igs}}))
            data = res.get("data", res)
            write("sources/%s/probes/%s.json" % (branch, comp), {
                "probe": "blank world + one entity with an empty %s component" % comp,
                "valid": data.get("valid"),
                "errors": data.get("errors", res.get("error")),
                "warnings": data.get("warnings", []),
            })
            n = len(data.get("errors") or [])
            print(branch, comp, "errors", n)
            time.sleep(0.3)
    return 0


if __name__ == "__main__":
    sys.exit(main())
