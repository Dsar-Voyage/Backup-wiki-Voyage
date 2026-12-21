# Trigger condition `party-location` (beta)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch beta, host https://api-beta.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## party-location

- <a id="f-conditions-party-location-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-party-location-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "party-location", "operator": "equals", "value": "loc00001"}
```

### What it is

Compares the location the party is in, as a string. Use it to start events on arrival or to limit a system to one part of the map. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). There is a matching party-location effect that moves the party. [validator 2026-12-21]

### Shape

- `type`: `"party-location"`. [validator 2026-12-21]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-21]
- `value`: string, required. A location id on v38 (probed example `loc00001`). The validator warns `invalid-reference` when the value matches no record of that kind (including a regex or a name). [validator 2026-12-21]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (live beta test, Dec 2026; v38 conversions): a script's `check({type:'party-location'})` returned the location id, not its name. In v37 the value was the location name and a `regex` value drew `invalid-reference` (field notes, 2026-10-19). Live play supports ids on v38. [tested beta 2026-12] [retest due]
- The engine applies the player's own movement before triggers run. On travel turns, planning-phase conditions were checked before the engine traveled and planning-phase scripts after it (Nov 2026; field notes v36-v37). [tested v37 2026-11] [retest due]
- Triggers read the state from before the turn; an event gated on the party's place starts the turn after arrival (field notes, v37). [tested v37] [retest due]
- The engine's own travel can label an in-transit scene with an unrelated place for a turn; triggers reading the place see the wrong one that turn (v37, 2026-10-27). [tested v37 2026-10-27] [retest due]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (typed loggers on every turn in two runs, values are ids):
  - `party-location`, `party-area` and `party-region` with `equals` and an id matched the header on nearly every turn, including two same-name areas in different locations (each matched only its own id).
  - A script's `check({type: 'party-location'})`, `'party-area'`, `'party-region'` and `'party-realm'` returned id strings. Outside any location (header "Wilderness") `party-location` and `party-area` returned the string `"Wilderness"`, not an id or null; `party-region` still returned the region id.
  - On the arrival turn of a trip to a place no path listed, planning-phase scripts and state-phase conditions both read "Wilderness" while the header showed the destination; the next turn read the destination. A trip along a path read the destination on the same turn.
  - When a trigger moved the party and the narration kept it in place, state-phase conditions read the trigger's place for that turn while the header and the saved position did not.
  - On a turn whose narration left an area and came back to a different one without a travel card, the header showed the new area while the state-phase `party-area` condition read the old one. [tested alpha v39 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the location id matched; the name never did, across four places. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A `party-area` condition equal to the old area misses when the player's action walks elsewhere. Fix: key one-shot moves on `party-location`. [tested prod v38 2026-12-09] [retest due]
- When the player says "I leave", Voyage's travel intent may pick a different neighboring area than expected. [tested prod v38 2026-12-09] [retest due]
- Using a name on v38: values are ids, and a script's `check({type:'party-location'})` returns the id. Fix: compare ids. [tested prod v38 2026-12-09] [retest due]
- A script that expects an id gets `"Wilderness"` outside locations, and on the arrival turn of some trips. Handle that value. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). Ids confirmed in live play on alpha v39 (Dec 9, 2026). [tested alpha v39 2026-12-09] [retest due]
- Source conflict: field notes (v37) say `party-location` takes names only; the v38 live test shows ids. [tested prod v38 2026-12-09] [retest due]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `party-location` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Trigger phases and same-turn order” article: movement runs before triggers (Nov 2026 logs).
- Wiki the “When a party member or companion is missing from the scene” article, the “Working with the v38 entity format” article: ids on v38 (live beta test, Dec 2026).
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: typed `party-location`/`party-area`/`party-region` loggers and `check()` reads every turn; `"Wilderness"` values; arrival-turn and narration-denied mismatches.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 2-6.
