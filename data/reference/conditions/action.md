---
id: condition/action
kind: condition
title: "action"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-10-19 prod v37
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html
---
# action

## What it is

Asks the AI judge a yes/no question about what the player's action means (for example "The player asks about the festival."). Use it for intent that has no fixed wording. It runs before the narrator writes, so effects land the same turn.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with this condition runs in the planning phase, so its `story` effects reach the narrator the same turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"action"`.
- `query`: string, required. The question about the player's action. Same 1,000-character publish limit as `story`.
- There is no `operator` and no `value`.

Minimal example (probed condition):

```json
{
  "type": "action",
  "query": "The player asks about the festival."
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (field notes, v37, 2026-10-19): the judge is unreliable for player commands. "Twenty-one days later." was judged not to be a time skip. Gate commands with a typed `action-text` regex and parse them strictly in the script.
- Keep a test list of lines that must not trigger the command.
- Not tested on v38.

- Tested (v38, prod, round 6, Dec 9, 2026): the judge matched "greets someone" on a greeting action; the control "attacks someone" did not match.

Still needs a live test: interaction with multiplayer (`perCharacter`, alpha only).

## Pitfalls

- Using `action` to catch exact commands misses variants. Fix: use [`action-text` condition](action-text.md) with a regex, and keep `action` for fuzzy intent.
- A `query` over 1,000 characters passes draft and fails publish (`game-state.limit.trigger-item-text`).

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`action-text` condition](action-text.md)
- [`story` condition](story.md)
- [`action-success-level` condition](action-success-level.md)

## Evidence

- Live play, v37 (field notes, Oct 19, 2026): "Twenty-one days later." judged not a skip.
- Wiki the “Trigger phases and same-turn order” article: `action` puts a trigger in the planning phase; the “Time and the clock” article repeats the skip failure.
- Not tested on v38.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 9: action judge.
