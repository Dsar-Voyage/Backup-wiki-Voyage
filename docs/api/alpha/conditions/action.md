# Trigger condition `action` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-24 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## action

- <a id="f-conditions-action-query"></a>`query`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "action", "query": "The player asks about the festival."}
```

### What it is

Asks the AI judge a yes/no question about what the player's action means (for example "The player asks about the festival."). Use it for intent that has no fixed wording. It runs before the narrator writes, so effects land the same turn. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with this condition runs in the planning phase, so its `story` effects reach the narrator the same turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"action"`. [validator 2026-12-23]
- `query`: string, required. The question about the player's action. Same 1,000-character publish limit as `story`. [validator 2026-12-23]
- There is no `operator` and no `value`. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (field notes, v37, 2026-10-19): the judge is unreliable for player commands. "Twenty-one days later." was judged not to be a time skip. Gate commands with a typed `action-text` regex and parse them strictly in the script. [tested prod v37 2026-10-19] [retest due]
- Keep a test list of lines that must not trigger the command. [tested prod v38 2026-12-09] [retest due]
- Not tested on v38. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): the judge matched "greets someone" on a greeting action; the control "attacks someone" did not match. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: interaction with multiplayer (`perCharacter`, alpha only). [not yet tested]

### Pitfalls

- Using `action` to catch exact commands misses variants. Fix: use `action-text` condition with a regex, and keep `action` for fuzzy intent. [tested prod v38 2026-12-09] [retest due]
- A `query` over 1,000 characters passes draft and fails publish (`game-state.limit.trigger-item-text`). [validator 2026-12-23]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Live play, v37 (field notes, Oct 19, 2026): "Twenty-one days later." judged not a skip.
- Wiki the “Trigger phases and same-turn order” article: `action` puts a trigger in the planning phase; the “Time and the clock” article repeats the skip failure.
- Not tested on v38.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 9: action judge.
