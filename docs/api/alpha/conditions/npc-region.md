# Trigger condition `npc-region` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-region

- <a id="f-conditions-npc-region-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-region-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-npc-region-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-region", "npc": "npc00001", "operator": "equals", "value": "regn0001"}
```

### What it is

Compares the region an NPC is in. The NPC record has no region field; the engine works it out from the NPC's location. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"npc-region"`. [validator 2026-12-23]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-23]
- `value`: string, required. An id (probed example `regn0001`). A name draws the warning `invalid-reference`. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, Dec 8-9, 2026) on an NPC in the starting location: `equals` with the region's id (`regn0001`) matched. The same with the region name ("Saltmarsh Coast") never matched, and a wrong-region control never matched. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: regex over ids; NPC in a moving location. [not yet tested]

- Tested (v38, prod, round 6, Dec 9, 2026): ids match. An NPC aboard a moved ship kept the ship's region (the move stayed in the region). [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A name value never matches and draws `invalid-reference`. Fix: use the id. [validator 2026-12-23]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-region` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026 (the “Trigger phases and same-turn order” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 7.
