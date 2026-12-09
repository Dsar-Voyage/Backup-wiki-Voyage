---
id: condition/npc-type
kind: condition
title: "npc-type"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html
---
# npc-type

## What it is

Checks an NPC's type (the NPC type record). Use it to react to a kind of creature, such as a dragon entering combat.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-type"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. An id (probed example `ntyp0001`). A name draws the warning `invalid-reference`.

Minimal example (probed condition):

```json
{
  "type": "npc-type",
  "npc": "npc00001",
  "operator": "equals",
  "value": "ntyp0001"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, prod, Dec 8-9, 2026): `equals` with the type id (`ntyp0001`) matched; the type name never matched. There is no effect that changes an NPC's type.

Still needs a live test: regex over ids.

## Pitfalls

- A type name draws `references missing npc-types "Townsfolk"` and never matches. Fix: use the id (the patch note calls it an NPC type key).

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Patch notes: alpha Sep 17, beta Sep 21, prod Sep 28, 2026.

## Related

- [npc-type component](../components/npc-type.md)
- [`npc-in-combat` condition](npc-in-combat.md)
- [factions-and-lore](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-type` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026.
- Patch notes: alpha Sep 17, beta Sep 21, prod Sep 28, 2026 (`npc-type` and `npc-in-combat` added).
