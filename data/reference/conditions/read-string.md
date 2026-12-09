---
id: condition/read-string
kind: condition
title: "read-string"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/time-and-clock.html
---
# read-string

## What it is

Reads a string from world storage by key and compares it. Use it to track a named state such as a season (the validator has no `season` or `weather` condition type).

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Written by the [`write-string` effect](../effects/write-string.md) effect or a script. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"read-string"`.
- `key`: string, required.
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. Capped at 100 characters (JSON-escaped).

Minimal example (probed condition):

```json
{
  "type": "read-string",
  "key": "festivalOpened",
  "operator": "equals",
  "value": "harbor"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested yet. Test: write a string with `write-string`, then check `equals`, `contains` and `regex` the next turn and in the same turn; also check an unwritten key (probably empty, not verified).
- A write-string `value` is limited to 98 characters of text at publish; condition values to 100.

- Tested (v38, prod, round 6, Dec 9, 2026): an unwritten key matched `equals` "". Matching is case-sensitive: lowercase `equals`, `contains` and regex failed on "Bell"; the exact value, `contains` "Bell" and an anchored regex matched. Same-turn readers did not see the write.

## Pitfalls

- Typed condition values are capped at 100 characters, counted in JSON-escaped form (a backslash counts twice). One oversized value made the engine discard every trigger mutation of that phase ("Trigger mutations discarded ... exceeds the 100 character limit"), and the draft validator once missed it (field notes, v37, 2026-10-19). Fix: keep `len(json.dumps(value)) - 2 <= 100`.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`write-string` effect](../effects/write-string.md)
- [`read-boolean` condition](read-boolean.md)
- [`time-of-day` condition](time-of-day.md)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-string` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Time and the clock” article: suggests `read-string` for seasons.
- Not tested in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-3.
