# Trigger condition `npc-relationship` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-relationship

- <a id="f-conditions-npc-relationship-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-relationship-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-npc-relationship-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-relationship", "npc": "npc00001", "operator": "greaterThanOrEqual", "value": 50}
```

### What it is

Compares an NPC's relationship score toward the player (range -100 to 100). Use it to gate scenes or rewards on how close the player is to an NPC. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"npc-relationship"`. [validator 2026-12-23]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-23]
- `value`: number, required. Scores run from -100 to 100. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Live facts about the score (v38, prod, Dec 8-9, 2026, effect side): `npc-relationship` set 150 stored 100 and set -150 stored -100. [tested prod v38 2026-12-09] [retest due]
- Sep 2026 play: a trigger's `npc-relationship` effect and the engine's own update can land on the same turn; the turn summary lists a relationship line only when the engine moves the score. [tested 2026-09] [retest due]
- A trigger that targeted an NPC by id still worked after the player renamed the NPC (`npc-relationship` +5 applied). [tested prod v38 2026-12-09] [retest due]
- Not tested: the typed condition itself. Test: set a score by effect and read the condition on the same and the next turn. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): after `npc-relationship` `set` 33, a same-turn reader did not see 33; next-turn readers matched the stored values (50, 13). [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Reading stage names with this condition; use `npc-relationship-stage` condition for names. [tested prod v38 2026-12-09] [retest due]
- The old `relationship` field fails as `runtime-only-field`; use `initialRelationship` for the start and this condition to read. [validator 2026-12-23]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch note: alpha, Sep 15, 2026. [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-relationship` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026 (the “Factions, NPC types, lore and relationships” article): clamp at +-100.
- Patch note: alpha, Jul 13, 2026 (relationship-based triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 step 11.
