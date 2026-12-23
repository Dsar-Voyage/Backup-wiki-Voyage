# Trigger condition `npc-in-scene` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-in-scene

- <a id="f-conditions-npc-in-scene-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-in-scene-operator"></a>`operator`: `equals` | `notEquals`, required [validator]
- <a id="f-conditions-npc-in-scene-value"></a>`value`: boolean, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-in-scene", "npc": "npc00001", "operator": "equals", "value": true}
```

### What it is

Checks whether an NPC is in the current scene (on the scene strip). Use it to react to who is present, and with `anySceneNPC` to target only the NPCs that matched. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"npc-in-scene"`. [validator 2026-12-23]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-23]
- `operator`: `equals`, `notEquals`. Required. [validator 2026-12-23]
- `value`: boolean, required. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38 test worlds, Dec 2026): the scene is keyed by NPC id. NPCs the game generates during play get random 8-character ids, so a script that looks for them by name misses them. [tested prod v38 2026-12] [retest due]
- Tested: the engine's placements of NPCs the story names land after state-phase triggers. A state-phase check right after the story saw none of the stray NPCs testers saw on screen (0 in 4 turns); only the next turn's planning-phase triggers could react. [tested prod v38 2026-12-09] [retest due]
- Field notes (v37, 2026-11-13): an NPC in the player's area is not always in the scene; `check({type:'npc-in-scene',npc:'anySceneNPC'})` returns an object of names (v37 shape) and tells who is really in the scene. On v38 the keys are ids. [tested 2026-11-13] [retest due]
- Not tested: the typed condition on a named NPC id with `value true` across turns. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): a named NPC read false while away, true after `moveTo` brought him to the party, and still true after `moveAway` (which did nothing). [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Checking an NPC by name in a script on v38: keys are ids. Fix: use the id. [tested prod v38 2026-12-09] [retest due]
- A state-phase check after the story misses newly placed NPCs. Fix: react in the next turn's planning phase. [tested prod v38 2026-12-09] [retest due]
- `anySceneNPC` and `anyPartyNPC` select NPCs for a later `satisfyingNPCs` effect target; without such a condition `satisfyingNPCs` is the error `game-state.invariant.trigger-npc-selector`. [validator 2026-12-23]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch note: alpha, Sep 15, 2026 (NPC health, party membership and whereabouts conditions). [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-in-scene` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- v38 test worlds, Dec 2026: scene keyed by id; placements land after state phase (the “Trigger phases and same-turn order” article).
- Field notes (v37, Nov 13, 2026).
- `POST /validate`, draft and publish, prod, beta, alpha, Dec 8, 2026: `npc-in-scene` on `anySceneNPC` with `npc-relationship` effect on `satisfyingNPCs`: valid.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 7-9.
