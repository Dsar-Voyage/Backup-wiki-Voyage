---
id: condition/npc-in-party
kind: condition
title: "npc-in-party"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html
---
# npc-in-party

## What it is

Checks whether an NPC is a member of the party. Use it with `anyPartyNPC` to heal, dismiss or move companions.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-in-party"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`. Required.
- `value`: boolean, required.

Minimal example (probed condition):

```json
{
  "type": "npc-in-party",
  "npc": "npc00001",
  "operator": "equals",
  "value": true
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Live fact (v38, prod, Dec 8-9, 2026, about the effect): `npc-in-party` set true added three NPCs to the member list but did not keep them on the strip. Move them with `moveHere` as well.
- Field notes (v37, 2026-11-14): party members cannot damage each other (`friendly_fire_intent_stripped`); a sparring partner must leave the party for hits to land.
- Not tested: the typed condition on its own. Test: add an NPC with the effect and read the condition on the next turn.

- Tested (v38, prod, round 6, Dec 9, 2026): after an `npc-in-party` `toggle` (true to false), a same-turn reader still saw true; the next turn read false.

## Pitfalls

- Party membership, location and scene strip are separate facts; a true here does not mean the NPC is on screen.
- `anySceneNPC` and `anyPartyNPC` select NPCs for a later `satisfyingNPCs` effect target; without such a condition `satisfyingNPCs` is the error `game-state.invariant.trigger-npc-selector`.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Patch note: alpha, Sep 15, 2026 (party membership conditions).

## Related

- [`NPC` record](../components/npc.md)
- [`npc-in-scene` condition](npc-in-scene.md)
- [npc-in-party effect](../effects/npc-in-party.md)
- [`npc-health` condition](npc-health.md)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-in-party` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “When a party member or companion is missing from the scene” article: live play on a private production test world (engine v38), Dec 8-9, 2026 (effect side).
- Field notes (v37, Nov 14, 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 10.
