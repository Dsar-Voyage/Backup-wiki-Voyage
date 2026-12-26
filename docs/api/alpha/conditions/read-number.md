# Trigger condition `read-number` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## read-number

- <a id="f-conditions-read-number-key"></a>`key`: string, required [validator]
- <a id="f-conditions-read-number-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-read-number-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "read-number", "key": "festivalOpened", "operator": "greaterThanOrEqual", "value": 3}
```

### What it is

Reads a numeric value from world storage by key and compares it. Use it for counters, such as a round or step number that drives a multi-turn event. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Written by the `write-number` effect effect or a script. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-26]

### Shape

- `type`: `"read-number"`. [validator 2026-12-26]
- `key`: string, required. [validator 2026-12-26]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-26]
- `value`: number, required. [validator 2026-12-26]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (about 50 test games, Nov 2026): a step counter read with `read-number` `equals` N drove each round of a tournament. The fixed setup passed 3 of 3 runs. Every remaining failure was a same-turn announcement made under the old note, so the next step waits a turn. [tested prod v37 2026-11] [retest due]
- Not tested: what an unwritten number key reads as (boolean keys read false; see `read-boolean` condition). Test: gate a trigger on `read-number` `equals 0` with nothing written. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): an unwritten key matched `equals` 0 (not `lessThan` 0). Same-turn readers did not see that turn's write. After a divide by 0 the key held `null` and no reader matched. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- The narrator cannot keep a tally over many turns. Fix: keep the count in storage and gate notes with `read-number`. [tested prod v38 2026-12-09] [retest due]
- Same-turn writes by typed effects are not seen by other triggers (see `read-boolean` condition). [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-number` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- About 50 test games of a multi-round tournament event, Nov 2026 (the “Trigger recipes” article recipe 5); validated draft and publish on prod, beta, alpha.
- Not tested on v38.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-7.
