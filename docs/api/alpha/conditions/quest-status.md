# Trigger condition `quest-status` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-status

- <a id="f-conditions-quest-status-questId"></a>`questId`: string, required [validator]
- <a id="f-conditions-quest-status-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-quest-status-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-status", "questId": "ques0001", "operator": "equals", "value": "accepted"}
```

### What it is

Compares the status of a quest. Use it to react to accepted, completed or abandoned quests, or to make a trigger fire only while a quest is in progress. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). Also valid inside quest triggers. [validator 2026-12-17]

### Shape

- `type`: `"quest-status"`. [validator 2026-12-17]
- `questId`: string, required. A quest id (probed example `ques0001`). References `Quest` entities (see `Quest` record). [validator 2026-12-17]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-17]
- `value`: string, required. One of the eight statuses: `hidden`, `planned`, `available`, `expired`, `accepted`, `completed`, `abandoned`, `rejected`. [validator 2026-12-17]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Live facts about the statuses (v38, prod, Dec 8-9, 2026, effect side): `quest-plan` sets `planned` (not shown in the journal), `quest-init` sets `available` (offer card and journal), `quest-accept` sets `accepted` (In Progress). `quest-complete` did nothing on an offered quest until it was accepted. [tested prod v38 2026-12-09] [retest due]
- Not tested: the typed condition itself. Test: read `quest-status equals accepted` the turn after `quest-accept`. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): `equals` completed and regex `^(accepted|completed)$` matched a completed quest; `equals` available matched an offered one. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): the value is not checked: "finished" validates with no diagnostic. [validator 2026-12-09]

### Pitfalls

- `quest-complete` on an `available` quest leaves it `available`. Fix: accept first. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `quest-status` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- `POST /validate`, a quest trigger with `story` and `quest-status`, all branches (the “Quests and story arcs” article).
- Live play, private production test world (engine v38), Dec 8-9, 2026: effect-side statuses.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 9-10, probe P21.
