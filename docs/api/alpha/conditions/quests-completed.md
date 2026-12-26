# Trigger condition `quests-completed` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quests-completed

- <a id="f-conditions-quests-completed-operator"></a>`operator`: `contains` | `notContains`, required [validator]
- <a id="f-conditions-quests-completed-value"></a>`value`: any, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quests-completed", "operator": "contains", "value": "ques0001"}
```

### What it is

Checks whether a quest id is in the list of completed quests. Use it where you would use `quest-status` equals `completed`. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-26]

### Shape

- `type`: `"quests-completed"`. [validator 2026-12-26]
- `operator`: `contains`, `notContains`. Required. [validator 2026-12-26]
- `value`: any. A quest id (probed example `ques0001`). [validator 2026-12-26]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested in play. The wiki says `contains` with a quest id works in place of `quest-status` `completed` (validated). A shorter route: `win-game` in the quest's `onCompleteEffects`. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): `contains` the quest id matched; `contains` the name never did; `notContains` the id stayed silent once the quest was done. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Using an operator other than `contains` or `notContains` is a validator error. [validator 2026-12-26]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `quests-completed` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Endings, death and permadeath” article: validated as a substitute for `quest-status`.
- Not tested in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 9-10.
