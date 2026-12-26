# Trigger effect `player-traits` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-traits

- <a id="f-effects-player-traits-operator"></a>`operator`: `set` | `add` | `remove`, required [validator]
- <a id="f-effects-player-traits-value"></a>`value`: any, required [validator]
- <a id="f-effects-player-traits-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-traits", "operator": "add", "value": "trat0001"}
```

### What it is

A trigger effect that adds a trait to the player, removes one, or replaces the whole set. A creator uses it to grant a path or drawback at a story beat, or to imply a trait from a choice. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; the validator gives `QuestTrigger` the same list, and a quest's `onCompleteEffects` takes the same shapes. `value` is a `Trait` id on v38. [validator 2026-12-26]

### Shape

No source says which players an effect reaches when `target` is left out. [validator 2026-12-26]

Validated alone at the draft stage on prod, beta and alpha (probe 2026-12-08); the wiki's recipe 10 trigger with this effect validated at draft and publish on all three. [validator 2026-12-08]

### How it works in play

Tested: [tested prod v38 2026-12-09] [retest due]

- On v38 prod (Dec 2026) an `add` reached the character even when a lore entry shared the trait's name; before v38 it did not (Oct 2026, fixed by renaming the lore entry). [tested prod v38 2026-12] [retest due]
- A trait added by trigger grants no starting items; put that trait's items on the trait the player picked (v37, seen again 2026-10-29). A non-recurring player-scope trigger on `player-traits contains <trait>` adds the implied trait at turn 0. [tested v37 2026-10-29] [retest due]
- Typed triggers pair with a `write-boolean` flag: the script sets the flag, a typed trigger gated on it adds the trait; in round 6 it did so the same turn (recipe 10). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `set` with a list replaced every trait; `remove` by id took one off; `add` with a list added each. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): recipe 10: the typed trigger saw a flag the script pushed the same turn and added the trait that turn (not the next), once. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A script that pushes `{type: 'player-traits', value: '<new trait name>'}` for a record whose id the server generated silently does nothing; `check({type: 'player-traits'})` shows the id. Add and remove such traits only through typed triggers, and never hard-code a generated id (it differs per world). [tested prod v38 2026-12-09] [retest due]
- A trait added to two copies of one world through PUT got a different id in each. [tested prod v38 2026-12-09] [retest due]
- `value` is an id on v38, not a name. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. `player-traits` is also a condition type (``player-traits` condition`). [validator 2026-12-26]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026 (shape, three operators, array value).
- Wiki "v38 entities" and "Trigger recipes" (recipe 10), Dec 2026 test on prod v38; wiki "Factions and lore" trait-name test (Oct 2026 v37 vs Dec 2026 v38).
- Field notes: traits added by a trigger grant no starting items (v37, Oct 29, 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 6, M3 step 10.
