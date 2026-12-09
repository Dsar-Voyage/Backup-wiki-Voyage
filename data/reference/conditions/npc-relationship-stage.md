---
id: condition/npc-relationship-stage
kind: condition
title: "npc-relationship-stage"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html
---
# npc-relationship-stage

## What it is

Compares the name of an NPC's relationship stage (such as Friendly or Devoted). Use it when a trigger should react to the named band rather than a raw score.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). Stages are defined in `relationshipStages` (the blank world has 11, Nemesis to Devoted; they must cover -100 to 100 with no gaps, overlaps or duplicate names).

## Shape

- `type`: `"npc-relationship-stage"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. A stage name from the world's `relationshipStages`. An unknown name draws the warning `game-state.invariant.invalid-reference`. A `regex` such as `^(Ally|Devoted)$` also validated.

Minimal example (probed condition):

```json
{
  "type": "npc-relationship-stage",
  "npc": "npc00001",
  "operator": "equals",
  "value": "Friendly"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested yet. Test: set a score by effect into a stage range and read the stage condition the next turn.
- There is no stage effect (the validator rejects it); to move an NPC into a stage, `set` the score inside that stage's range.

- Tested (v38, prod, round 6, Dec 9, 2026): stage names matched ("Confidant" at 50, "Warm" at 13), and a regex over stage names matched. The details panel showed "Relationship: Warm" with a -100 to 100 meter.

Still needs a live test: case sensitivity of stage names (the stage never was "Friendly" when the lowercase reader ran).

## Pitfalls

- Renaming a stage leaves the trigger inactive with only a warning. Fix: update every trigger that names it.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Patch note: alpha, Jul 13, 2026 (relationship stage triggers).

## Related

- [`npc-relationship` condition](npc-relationship.md)
- [npc-relationship effect](../effects/npc-relationship.md)
- [factions-and-lore](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-relationship-stage` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- `POST /validate`, starter world, draft and publish, prod, beta, alpha, Dec 8, 2026: `"Friendly"` valid; unknown name warns (the “Portrait swaps: changing an NPC's picture during play” article, the “Factions, NPC types, lore and relationships” article).
- Patch note: alpha, Jul 13, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 step 11.
