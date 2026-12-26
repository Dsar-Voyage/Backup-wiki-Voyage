# Trigger condition `npc-health` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-health

- <a id="f-conditions-npc-health-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-health-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-npc-health-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-health", "npc": "npc00001", "operator": "lessThan", "value": 20}
```

### What it is

Compares an NPC's current health points. Use it to revive a downed companion, make a wounded enemy retreat, or end a fight. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-26]

### Shape

- `type`: `"npc-health"`. [validator 2026-12-26]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-26]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-26]
- `value`: number, required. [validator 2026-12-26]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 4, 2026-12-09): the revive-companion recipe (`npc-health` on `anyPartyNPC` `lessThanOrEqual 0`, then `npc-health` `set 10` on `satisfyingNPCs`) fired in the same turn a trigger set the companion's health to 0 and then to 10. [tested prod v38 2026-12-09] [retest due]
- Field notes (v37): NPC health is `(npcHealthPerLevel x level + npcMinHealth) x tier`, filled in at game start. Narrated wounds are often not in engine health, and the engine's heal can already refill the patient. [tested v37] [retest due]
- A typed planning guard `npc-health anySceneNPC <= 0` then `set` works (field notes). Prod Oct 19, 2026 fixed companions shown as Near Death after a trigger healed them the same turn. [tested prod v37 2026-10-19] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `value` is hit points: a weak level 3 golem had 51, a trivial one 15 (tier multipliers 0.5 and 0.15). Fractions are kept (multiply 0.5 gave 25.5). [tested prod v38 2026-12-09] [retest due]

Still needs a live test: multiple NPCs matching at once. [not yet tested]

### Pitfalls

- `satisfyingNPCs` without an `anySceneNPC` or `anyPartyNPC` condition: `game-state.invariant.trigger-npc-selector` ("uses satisfyingNPCs without an anySceneNPC or anyPartyNPC condition to select them."). [validator 2026-12-26]
- Assuming narrated wounds change health. Fix: read health, not the prose. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch note: alpha, Sep 15, 2026. [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-health` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), round 4, Dec 9, 2026: revive recipe (the “Trigger recipes” article recipe 11).
- Field notes (v37) health formula.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 1-4.
