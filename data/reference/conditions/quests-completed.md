---
id: condition/quests-completed
kind: condition
title: "quests-completed"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quests-completed

## What it is

Checks whether a quest id is in the list of completed quests. Use it where you would use `quest-status` equals `completed`.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"quests-completed"`.
- `operator`: `contains`, `notContains`. Required.
- `value`: any. A quest id (probed example `ques0001`).

Minimal example (probed condition):

```json
{
  "type": "quests-completed",
  "operator": "contains",
  "value": "ques0001"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested in play. The wiki says `contains` with a quest id works in place of `quest-status` `completed` (validated). A shorter route: `win-game` in the quest's `onCompleteEffects`.

- Tested (v38, prod, round 6, Dec 9, 2026): `contains` the quest id matched; `contains` the name never did; `notContains` the id stayed silent once the quest was done.

## Pitfalls

- Using an operator other than `contains` or `notContains` is a validator error.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`quest-status` condition](quest-status.md)
- [`quest-complete` effect](../effects/quest-complete.md)
- [`win-game` effect](../effects/win-game.md)
- [endings-and-death](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `quests-completed` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Endings, death and permadeath” article: validated as a substitute for `quest-status`.
- Not tested in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 9-10.
