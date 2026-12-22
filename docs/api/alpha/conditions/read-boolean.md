# Trigger condition `read-boolean` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## read-boolean

- <a id="f-conditions-read-boolean-key"></a>`key`: string, required [validator]
- <a id="f-conditions-read-boolean-operator"></a>`operator`: `equals` | `notEquals`, required [validator]
- <a id="f-conditions-read-boolean-value"></a>`value`: boolean, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "read-boolean", "key": "festivalOpened", "operator": "equals", "value": true}
```

### What it is

Reads a boolean flag from world storage by key. Use it as a done flag, a switch set by another trigger, or the gate on a one-shot that must retry. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. The flag is set by the `write-boolean` effect effect or by a script writing `storage`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-22]

### Shape

- `type`: `"read-boolean"`. [validator 2026-12-22]
- `key`: string, required. The storage key. [validator 2026-12-22]
- `operator`: `equals`, `notEquals`. Required. [validator 2026-12-22]
- `value`: boolean, required. [validator 2026-12-22]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 4, 2026-12-09): a key nothing had written read as false. `equals false` and `notEquals true` fired; `equals true` did not. The key did not appear in storage until something wrote it. [tested prod v38 2026-12-09] [retest due]
- Tested (25-tester rounds, Nov 2026): a flag written with a typed `write-boolean` is not visible to other triggers' conditions in the same turn. A flag set by a script-based dispatcher did chain within the turn. Gate follow-ups on the starter's own conditions, or let them act next turn. [tested 2026-11] [retest due]
- Tested (field notes, v37): typed `read-boolean` gates cost no script budget; use them to keep every-turn scripts quiet. [tested v37] [retest due]
- Draft and publish validation: a trigger with 5 `read-boolean` conditions passed; 6 failed at publish only (`game-state.limit.trigger-condition-count`). [validator 2026-12-22]
- Tested (v38, prod, round 6, Dec 9, 2026): a typed `write-boolean` (and a `toggle`) was not seen by same-turn readers; the next turn saw it. Confirmed again on v38. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Gating a follow-up on a flag written by a typed effect in the same turn sees false. Fix: gate on the starter's conditions or wait a turn. [tested prod v38 2026-12-09] [retest due]
- Ending a one-shot by setting `skip = true` in its script left a non-recurring trigger firing every turn. Fix: use a recurring trigger gated on a done flag. [tested prod v38 2026-12-09] [retest due]
- To clear a stored value, set it to `""`; `delete storage[key]` did not stick. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-boolean` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), round 4, Dec 9, 2026: never-written flag reads false (the “Trigger recipes” article).
- 25-tester rounds on one event chain, Nov 2026: same-turn visibility of typed writes.
- `POST /validate`, starter world, draft and publish, prod, beta, alpha, Dec 8, 2026: 5 vs 6 conditions.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-4.
