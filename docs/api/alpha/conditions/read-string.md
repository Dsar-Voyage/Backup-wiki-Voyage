# Trigger condition `read-string` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## read-string

- <a id="f-conditions-read-string-key"></a>`key`: string, required [validator]
- <a id="f-conditions-read-string-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-read-string-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "read-string", "key": "festivalOpened", "operator": "equals", "value": "harbor"}
```

### What it is

Reads a string from world storage by key and compares it. Use it to track a named state such as a season (the validator has no `season` or `weather` condition type). [validator 2026-12-23]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Written by the `write-string` effect effect or a script. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"read-string"`. [validator 2026-12-23]
- `key`: string, required. [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-23]
- `value`: string, required. Capped at 100 characters (JSON-escaped). [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested yet. Test: write a string with `write-string`, then check `equals`, `contains` and `regex` the next turn and in the same turn; also check an unwritten key (probably empty, not verified). [not yet tested]
- A write-string `value` is limited to 98 characters of text at publish; condition values to 100. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): an unwritten key matched `equals` "". Matching is case-sensitive: lowercase `equals`, `contains` and regex failed on "Bell"; the exact value, `contains` "Bell" and an anchored regex matched. Same-turn readers did not see the write. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Typed condition values are capped at 100 characters, counted in JSON-escaped form (a backslash counts twice). One oversized value made the engine discard every trigger mutation of that phase ("Trigger mutations discarded ... exceeds the 100 character limit"), and the draft validator once missed it (field notes, v37, 2026-10-19). Fix: keep `len(json.dumps(value)) - 2 <= 100`. [tested v37 2026-10-19] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-string` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Time and the clock” article: suggests `read-string` for seasons.
- Not tested in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-3.
