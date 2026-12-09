---
id: condition/npc-region
kind: condition
title: "npc-region"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html
---
# npc-region

## What it is

Compares the region an NPC is in. The NPC record has no region field; the engine works it out from the NPC's location.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-region"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. An id (probed example `regn0001`). A name draws the warning `invalid-reference`.

Minimal example (probed condition):

```json
{
  "type": "npc-region",
  "npc": "npc00001",
  "operator": "equals",
  "value": "regn0001"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, prod, Dec 8-9, 2026) on an NPC in the starting location: `equals` with the region's id (`regn0001`) matched. The same with the region name ("Saltmarsh Coast") never matched, and a wrong-region control never matched.

Still needs a live test: regex over ids; NPC in a moving location.

- Tested (v38, prod, round 6, Dec 9, 2026): ids match. An NPC aboard a moved ship kept the ship's region (the move stayed in the region).

## Pitfalls

- A name value never matches and draws `invalid-reference`. Fix: use the id.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`NPC` record](../components/npc.md)
- [`npc-in-scene` condition](npc-in-scene.md)
- [`npc-location` condition](npc-location.md)
- [party-member-missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-region` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026 (the “Trigger phases and same-turn order” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 7.
