---
id: condition/read-array
kind: condition
title: "read-array"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# read-array

## What it is

Checks whether an array in world storage contains a value. Use it for sets such as visited places or collected clues written with `write-array`.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Written by the [`write-array` effect](../effects/write-array.md) effect or a script. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"read-array"`.
- `key`: string, required.
- `operator`: `contains`, `notContains`. Required.
- `value`: any, required (the validator lists type `any`).

Minimal example (probed condition):

```json
{
  "type": "read-array",
  "key": "festivalOpened",
  "operator": "contains",
  "value": "harbor"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested yet. Test: add a value with `write-array`, then check `contains` and `notContains` the same turn and the next; try a number, a string and an id as the value; check an unwritten key.
- Objects (storage rows and array elements) cost isolate memory; many arrays raise the script-kill risk (see [script-kills](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html)).

- Tested (v38, prod, round 6, Dec 9, 2026): `contains` is case-sensitive ("salt" and "Salt" are separate entries; "SALT" no match). A number 7 matched a number value but not the string "7". A never-written key matched `notContains`. Same-turn readers did not see that turn's write.

## Pitfalls

- Large storage arrays make scripts die mid-turn in big worlds. Fix: pack data into strings (wiki trigger recipe 9).

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`write-array` effect](../effects/write-array.md)
- [`read-string` condition](read-string.md)
- [script-kills](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-array` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Not tested in live play; the public wiki has no article covering it.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-6.
