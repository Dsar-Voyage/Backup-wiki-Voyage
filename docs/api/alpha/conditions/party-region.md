# Trigger condition `party-region` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## party-region

- <a id="f-conditions-party-region-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-party-region-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "party-region", "operator": "equals", "value": "regn0001"}
```

### What it is

Compares the region the party is in, as a string. Use it to start events on arrival or to limit a system to one part of the map. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). There is a matching party-region effect that moves the party. [validator 2026-12-23]

### Shape

- `type`: `"party-region"`. [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-23]
- `value`: string, required. A region id on v38 (probed example `regn0001`). The validator warns `invalid-reference` when the value matches no record of that kind (including a regex or a name). [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Field notes (v37, 2026-10-19 and later): limit a system to one part of the map with `party-region` `equals` using a region that holds all its places; location-bound systems (timetables, roll calls) were gated this way. Not re-tested on v38. [tested prod v37 2026-10-19] [retest due]
- The engine applies the player's own movement before triggers run. On travel turns, planning-phase conditions were checked before the engine traveled and planning-phase scripts after it (Nov 2026; field notes v36-v37). [tested v37 2026-11] [retest due]
- Triggers read the state from before the turn; an event gated on the party's place starts the turn after arrival (field notes, v37). [tested v37] [retest due]
- The engine's own travel can label an in-transit scene with an unrelated place for a turn; triggers reading the place see the wrong one that turn (v37, 2026-10-27). [tested v37 2026-10-27] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the region id matched (including the region `party-region` set); the name never did. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: regex on region ids. [not yet tested]

### Pitfalls

- A `party-area` condition equal to the old area misses when the player's action walks elsewhere. Fix: key one-shot moves on `party-location`. [tested prod v38 2026-12-09] [retest due]
- When the player says "I leave", Voyage's travel intent may pick a different neighboring area than expected. [tested prod v38 2026-12-09] [retest due]
- Using a name on v38: values are ids, and a script's `check({type:'party-location'})` returns the id. Fix: compare ids. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `party-region` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Trigger phases and same-turn order” article: movement runs before triggers (Nov 2026 logs).
- Wiki the “When a party member or companion is missing from the scene” article, the “Working with the v38 entity format” article: ids on v38 (live beta test, Dec 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 2-6.
