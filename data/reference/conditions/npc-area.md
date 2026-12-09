---
id: condition/npc-area
kind: condition
title: "npc-area"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html
---
# npc-area

## What it is

Compares the area an NPC is stored in. Use it to find which sub-area of a location an NPC stands in.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-area"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. An id (probed example `area0002`). A name draws the warning `invalid-reference`.

Minimal example (probed condition):

```json
{
  "type": "npc-area",
  "npc": "npc00001",
  "operator": "equals",
  "value": "area0002"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested as a typed condition. Test: move an NPC into an area and check `equals` the area id.
- The NPC's `currentArea` is visible in the State Editor.

- Tested (v38, prod, round 6, Dec 9, 2026): ids match. After `npc-placement` `moveTo` with an area, the NPC was in the party's scene and `npc-location` matched, but `npc-area` for the target area did not; a name value never matched.

Still needs a live test: why `moveTo` with an area did not make `npc-area` match that area.

## Pitfalls

- A name value draws `invalid-reference`. Fix: use area ids.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`NPC` record](../components/npc.md)
- [`npc-in-scene` condition](npc-in-scene.md)
- [`npc-location` condition](npc-location.md)
- [party-member-missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-area` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “When a party member or companion is missing from the scene” article: validator probes per branch, Dec 8, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 7-9.
