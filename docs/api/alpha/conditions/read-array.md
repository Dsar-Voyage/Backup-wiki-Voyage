# Trigger condition `read-array` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## read-array

- <a id="f-conditions-read-array-key"></a>`key`: string, required [validator]
- <a id="f-conditions-read-array-operator"></a>`operator`: `contains` | `notContains`, required [validator]
- <a id="f-conditions-read-array-value"></a>`value`: any, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "read-array", "key": "festivalOpened", "operator": "contains", "value": "harbor"}
```

### What it is

Checks whether an array in world storage contains a value. Use it for sets such as visited places or collected clues written with `write-array`. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Written by the `write-array` effect effect or a script. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-17]

### Shape

- `type`: `"read-array"`. [validator 2026-12-17]
- `key`: string, required. [validator 2026-12-17]
- `operator`: `contains`, `notContains`. Required. [validator 2026-12-17]
- `value`: any, required (the validator lists type `any`). [validator 2026-12-17]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested yet. Test: add a value with `write-array`, then check `contains` and `notContains` the same turn and the next; try a number, a string and an id as the value; check an unwritten key. [not yet tested]
- Objects (storage rows and array elements) cost isolate memory; many arrays raise the script-kill risk (see script-kills). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `contains` is case-sensitive ("salt" and "Salt" are separate entries; "SALT" no match). A number 7 matched a number value but not the string "7". A never-written key matched `notContains`. Same-turn readers did not see that turn's write. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Large storage arrays make scripts die mid-turn in big worlds. Fix: pack data into strings (wiki trigger recipe 9). [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-array` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Not tested in live play; the public wiki has no article covering it.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-6.
