---
id: condition/npc-location
kind: condition
title: "npc-location"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html
---
# npc-location

## What it is

Compares the location an NPC is stored in. Use it to check whether an NPC is at a place, as opposed to the scene strip or the party.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-location"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. An id (probed example `loc00001`). A name draws the warning `invalid-reference`.

Minimal example (probed condition):

```json
{
  "type": "npc-location",
  "npc": "npc00001",
  "operator": "equals",
  "value": "loc00001"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested as a typed condition. Test: place an NPC with `npc-placement` `moveTo`, then check `npc-location equals <id>` the same and next turn.
- Live fact: an NPC can be in the party's place yet not on the strip; party membership, stored place and scene strip are three separate facts (the “When a party member or companion is missing from the scene” article).

- Tested (v38, prod, round 6, Dec 9, 2026): ids match. After `moveTo`, the next turn's reader matched the new location; a same-turn reader did not see the move.

## Pitfalls

- On v38 location values are ids; comparing to a location name never matches.
- `anySceneNPC` and `anyPartyNPC` select NPCs for a later `satisfyingNPCs` effect target; without such a condition `satisfyingNPCs` is the error `game-state.invariant.trigger-npc-selector`.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`NPC` record](../components/npc.md)
- [`npc-in-scene` condition](npc-in-scene.md)
- [`npc-location` condition](npc-location.md)
- [party-member-missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-location` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “When a party member or companion is missing from the scene” article: validator probes per branch, Dec 8, 2026; location values are ids on v38.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 7-9.
