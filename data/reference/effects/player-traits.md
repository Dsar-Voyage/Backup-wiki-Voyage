---
id: effect/player-traits
kind: effect
title: "player-traits"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-traits

## What it is

A trigger effect that adds a trait to the player, removes one, or replaces the whole set. A creator uses it to grant a path or drawback at a story beat, or to imply a trait from a choice.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md); the validator gives [`QuestTrigger`](../components/quest-trigger.md) the same list, and a quest's `onCompleteEffects` takes the same shapes. `value` is a [`Trait`](../components/trait.md) id on v38.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"player-traits"` |
| `operator` | enum | yes | `set`, `add`, `remove` |
| `value` | string, number, boolean, or an array of those | yes | a trait id (or list of ids) |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

No source says which players an effect reaches when `target` is left out.

```json
{ "type": "player-traits", "operator": "add", "value": "trat0001" }
```

Validated alone at the draft stage on prod, beta and alpha (probe 2026-12-08); the wiki's recipe 10 trigger with this effect validated at draft and publish on all three.

## How it works in play

Tested:

- On v38 prod (Dec 2026) an `add` reached the character even when a lore entry shared the trait's name; before v38 it did not (Oct 2026, fixed by renaming the lore entry).
- A trait added by trigger grants no starting items; put that trait's items on the trait the player picked (v37, seen again 2026-10-29). A non-recurring player-scope trigger on `player-traits contains <trait>` adds the implied trait at turn 0.
- Typed triggers pair with a `write-boolean` flag: the script sets the flag, a typed trigger gated on it adds the trait; in round 6 it did so the same turn (recipe 10).

- Tested (v38, prod, round 6, Dec 9, 2026): `set` with a list replaced every trait; `remove` by id took one off; `add` with a list added each.
- Tested (v38, prod, round 6, Dec 9, 2026): recipe 10: the typed trigger saw a flag the script pushed the same turn and added the trait that turn (not the next), once.

## Pitfalls

- A script that pushes `{type: 'player-traits', value: '<new trait name>'}` for a record whose id the server generated silently does nothing; `check({type: 'player-traits'})` shows the id. Add and remove such traits only through typed triggers, and never hard-code a generated id (it differs per world).
- A trait added to two copies of one world through PUT got a different id in each.
- `value` is an id on v38, not a name.

## Branch notes

Same shape on prod, beta and alpha. `player-traits` is also a condition type ([``player-traits` condition`](../conditions/player-traits.md)).

## Related

- [``Trait` record`](../components/trait.md)
- [``player-traits` condition`](../conditions/player-traits.md)
- [`write-boolean`](write-boolean.md)
- [`Working with the v38 entity format`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html), [`Trigger recipes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026 (shape, three operators, array value).
- Wiki "v38 entities" and "Trigger recipes" (recipe 10), Dec 2026 test on prod v38; wiki "Factions and lore" trait-name test (Oct 2026 v37 vs Dec 2026 v38).
- Field notes: traits added by a trigger grant no starting items (v37, Oct 29, 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 6, M3 step 10.
