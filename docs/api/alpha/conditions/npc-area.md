# Trigger condition `npc-area` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-area

- <a id="f-conditions-npc-area-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-area-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-npc-area-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-area", "npc": "npc00001", "operator": "equals", "value": "area0002"}
```

### What it is

Compares the area an NPC is stored in. Use it to find which sub-area of a location an NPC stands in. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"npc-area"`. [validator 2026-12-23]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-23]
- `value`: string, required. An id (probed example `area0002`). A name draws the warning `invalid-reference`. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested as a typed condition. Test: move an NPC into an area and check `equals` the area id. [not yet tested]
- The NPC's `currentArea` is visible in the State Editor. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): ids match. After `npc-placement` `moveTo` with an area, the NPC was in the party's scene and `npc-location` matched, but `npc-area` for the target area did not; a name value never matched. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: why `moveTo` with an area did not make `npc-area` match that area. [not yet tested]

### Pitfalls

- A name value draws `invalid-reference`. Fix: use area ids. [validator 2026-12-23]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-area` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “When a party member or companion is missing from the scene” article: validator probes per branch, Dec 8, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 7-9.
