# Trigger condition `player-traits` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-traits

- <a id="f-conditions-player-traits-operator"></a>`operator`: `contains` | `notContains`, required [validator]
- <a id="f-conditions-player-traits-value"></a>`value`: any, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-traits", "operator": "contains", "value": "trat0001"}
```

### What it is

Checks whether the player has a trait. Use it to branch on a chosen Path or trait, or to run an add-once setup trigger. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). The matching player-traits effect adds or removes traits. [validator 2026-12-22]

### Shape

- `type`: `"player-traits"`. [validator 2026-12-22]
- `operator`: `contains`, `notContains`. Required. [validator 2026-12-22]
- `value`: any. A trait id on v38 (probed example `trat0001`). References `Trait` entities (see `Trait` record). [validator 2026-12-22]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, Dec 2026): `check({type:'player-traits'})` in a script shows the trait id; a script that pushed a trait by its name did nothing. Traits added by PUT to two copies of a world got different ids in each. [tested prod v38 2026-12] [retest due]
- Field notes (v37, 2026-10-29): a `player`-scope trigger on `player-traits contains <trait>` adds a setup item or flag on turn 0; per-Path typed flags are set once by typed triggers on `player-traits contains`. [tested v37 2026-10-29] [retest due]
- Patch notes: trigger trait changes no longer leave bonuses behind (prod Oct 26, 2026); trait names ignore capitalization and repeated adds do not duplicate (alpha Oct 22, 2026). [patch note, untested]
- Tested (v38, prod, round 6, Dec 9, 2026): `contains` a trait id matched; the trait's name never did. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Naming a trait by name in a script on v38 does nothing. Fix: use the id, or add records through typed triggers. [tested prod v38 2026-12-09] [retest due]
- A trait named like a lore entry failed on older worlds (Oct 2026) and worked on v38 prod (Dec 2026). [tested prod v38 2026-12] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-traits` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Working with the v38 entity format” article: script `check` shows the id; PUT-added traits get per-world ids.
- Field notes (v37, Oct 29, 2026).
- Live play, private production test world (engine v38), Dec 8-9, 2026: trait named like a lore entry reached the character (the “Factions, NPC types, lore and relationships” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 6.
