---
id: condition/npc-in-combat
kind: condition
title: "npc-in-combat"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-11-14 prod v37
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html
---
# npc-in-combat

## What it is

Checks whether an NPC is in combat. Use it for fight-only rules or to start boss music when combat begins.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-in-combat"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`. Required.
- `value`: boolean, required.

Minimal example (probed condition):

```json
{
  "type": "npc-in-combat",
  "npc": "npc00001",
  "operator": "equals",
  "value": true
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (large-world combat tests, about 55 games, v37, 2026-11-14): `npc-in-combat` on `anySceneNPC` is true only on turns with an exchange of blows. Heal and lull turns inside a fight read false; after a narrated bout ends it can stay true for several quiet turns.
- A fight-only rule needs the flag plus evidence (health lost since the last tick, or fight words) and a short window after it.
- A trigger with this condition and a `music-track-set` `Fighting` effect validated on prod, beta and alpha (stock catalog in place). Alpha notes give boss music as a use.

- Tested (v38, prod, round 6, Dec 9, 2026): both `anySceneNPC` and a named id matched on the fight turn and not before.

## Pitfalls

- Treating the flag as a steady fight state; it flickers. Fix: add a health or text check and a window.
- `anySceneNPC` and `anyPartyNPC` select NPCs for a later `satisfyingNPCs` effect target; without such a condition `satisfyingNPCs` is the error `game-state.invariant.trigger-npc-selector`.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Patch notes: alpha Sep 17, beta Sep 21, prod Sep 28, 2026.

## Related

- [`NPC` record](../components/npc.md)
- [`npc-in-scene` condition](npc-in-scene.md)
- [npc-in-party effect](../effects/npc-in-party.md)
- [`npc-health` condition](npc-health.md)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-in-combat` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, v37, large-world combat tests, Nov 14, 2026 (field notes).
- `POST /validate` of the music-track trigger, prod, beta, alpha, Dec 8, 2026 (the “Music and audio” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 step 5.
