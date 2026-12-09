# Trigger condition `npc-type` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-type

- <a id="f-conditions-npc-type-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-type-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-npc-type-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-type", "npc": "npc00001", "operator": "equals", "value": "ntyp0001"}
```

### What it is

Checks an NPC's type (the NPC type record). Use it to react to a kind of creature, such as a dragon entering combat. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see trigger-definition). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-08]

### Shape

- `type`: `"npc-type"`. [validator 2026-12-08]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-08]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-08]
- `value`: string, required. An id (probed example `ntyp0001`). A name draws the warning `invalid-reference`. [validator 2026-12-08]

Minimal example (probed condition): [validator 2026-12-08]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, Dec 8-9, 2026): `equals` with the type id (`ntyp0001`) matched; the type name never matched. There is no effect that changes an NPC's type. [tested prod v38 2026-12-09]

Still needs a live test: regex over ids. [not yet tested]

### Pitfalls

- A type name draws `references missing npc-types "Townsfolk"` and never matches. Fix: use the id (the patch note calls it an NPC type key). [patch note, untested]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch notes: alpha Sep 17, beta Sep 21, prod Sep 28, 2026. [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-type` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026.
- Patch notes: alpha Sep 17, beta Sep 21, prod Sep 28, 2026 (`npc-type` and `npc-in-combat` added).
