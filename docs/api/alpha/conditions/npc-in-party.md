# Trigger condition `npc-in-party` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-in-party

- <a id="f-conditions-npc-in-party-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-in-party-operator"></a>`operator`: `equals` | `notEquals`, required [validator]
- <a id="f-conditions-npc-in-party-value"></a>`value`: boolean, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-in-party", "npc": "npc00001", "operator": "equals", "value": true}
```

### What it is

Checks whether an NPC is a member of the party. Use it with `anyPartyNPC` to heal, dismiss or move companions. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"npc-in-party"`. [validator 2026-12-23]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-23]
- `operator`: `equals`, `notEquals`. Required. [validator 2026-12-23]
- `value`: boolean, required. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Live fact (v38, prod, Dec 8-9, 2026, about the effect): `npc-in-party` set true added three NPCs to the member list but did not keep them on the strip. Move them with `moveHere` as well. [tested prod v38 2026-12-09] [retest due]
- Field notes (v37, 2026-11-14): party members cannot damage each other (`friendly_fire_intent_stripped`); a sparring partner must leave the party for hits to land. [tested v37 2026-11-14] [retest due]
- Not tested: the typed condition on its own. Test: add an NPC with the effect and read the condition on the next turn. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): after an `npc-in-party` `toggle` (true to false), a same-turn reader still saw true; the next turn read false. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Party membership, location and scene strip are separate facts; a true here does not mean the NPC is on screen. [tested prod v38 2026-12-09] [retest due]
- `anySceneNPC` and `anyPartyNPC` select NPCs for a later `satisfyingNPCs` effect target; without such a condition `satisfyingNPCs` is the error `game-state.invariant.trigger-npc-selector`. [validator 2026-12-23]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch note: alpha, Sep 15, 2026 (party membership conditions). [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-in-party` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “When a party member or companion is missing from the scene” article: live play on a private production test world (engine v38), Dec 8-9, 2026 (effect side).
- Field notes (v37, Nov 14, 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 10.
