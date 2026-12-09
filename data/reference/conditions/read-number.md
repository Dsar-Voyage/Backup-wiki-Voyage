---
id: condition/read-number
kind: condition
title: "read-number"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-11 prod v37
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# read-number

## What it is

Reads a numeric value from world storage by key and compares it. Use it for counters, such as a round or step number that drives a multi-turn event.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Written by the [`write-number` effect](../effects/write-number.md) effect or a script. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"read-number"`.
- `key`: string, required.
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required.

Minimal example (probed condition):

```json
{
  "type": "read-number",
  "key": "festivalOpened",
  "operator": "greaterThanOrEqual",
  "value": 3
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (about 50 test games, Nov 2026): a step counter read with `read-number` `equals` N drove each round of a tournament. The fixed setup passed 3 of 3 runs. Every remaining failure was a same-turn announcement made under the old note, so the next step waits a turn.
- Not tested: what an unwritten number key reads as (boolean keys read false; see [`read-boolean` condition](read-boolean.md)). Test: gate a trigger on `read-number` `equals 0` with nothing written.

- Tested (v38, prod, round 6, Dec 9, 2026): an unwritten key matched `equals` 0 (not `lessThan` 0). Same-turn readers did not see that turn's write. After a divide by 0 the key held `null` and no reader matched.

## Pitfalls

- The narrator cannot keep a tally over many turns. Fix: keep the count in storage and gate notes with `read-number`.
- Same-turn writes by typed effects are not seen by other triggers (see [`read-boolean` condition](read-boolean.md)).

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`write-number` effect](../effects/write-number.md)
- [`read-boolean` condition](read-boolean.md)
- [`story` condition](story.md)
- [trigger recipes](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-number` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- About 50 test games of a multi-round tournament event, Nov 2026 (the “Trigger recipes” article recipe 5); validated draft and publish on prod, beta, alpha.
- Not tested on v38.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-7.
