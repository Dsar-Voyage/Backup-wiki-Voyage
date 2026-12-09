---
id: condition/player-traits
kind: condition
title: "player-traits"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-12 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# player-traits

## What it is

Checks whether the player has a trait. Use it to branch on a chosen Path or trait, or to run an add-once setup trigger.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). The matching [player-traits effect](../effects/player-traits.md) adds or removes traits.

## Shape

- `type`: `"player-traits"`.
- `operator`: `contains`, `notContains`. Required.
- `value`: any. A trait id on v38 (probed example `trat0001`). References `Trait` entities (see [`Trait` record](../components/trait.md)).

Minimal example (probed condition):

```json
{
  "type": "player-traits",
  "operator": "contains",
  "value": "trat0001"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, Dec 2026): `check({type:'player-traits'})` in a script shows the trait id; a script that pushed a trait by its name did nothing. Traits added by PUT to two copies of a world got different ids in each.
- Field notes (v37, 2026-10-29): a `player`-scope trigger on `player-traits contains <trait>` adds a setup item or flag on turn 0; per-Path typed flags are set once by typed triggers on `player-traits contains`.
- Patch notes: trigger trait changes no longer leave bonuses behind (prod Oct 26, 2026); trait names ignore capitalization and repeated adds do not duplicate (alpha Oct 22, 2026).

- Tested (v38, prod, round 6, Dec 9, 2026): `contains` a trait id matched; the trait's name never did.

## Pitfalls

- Naming a trait by name in a script on v38 does nothing. Fix: use the id, or add records through typed triggers.
- A trait named like a lore entry failed on older worlds (Oct 2026) and worked on v38 prod (Dec 2026).

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [player-traits effect](../effects/player-traits.md)
- [`Trait` record](../components/trait.md)
- [character-creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)
- [`story-start` condition](story-start.md)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-traits` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Working with the v38 entity format” article: script `check` shows the id; PUT-added traits get per-world ids.
- Field notes (v37, Oct 29, 2026).
- Live play, private production test world (engine v38), Dec 8-9, 2026: trait named like a lore entry reached the character (the “Factions, NPC types, lore and relationships” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 6.
