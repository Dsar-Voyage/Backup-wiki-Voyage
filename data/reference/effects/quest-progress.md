---
id: effect/quest-progress
kind: effect
title: "quest-progress"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-progress

## What it is

A trigger effect that advances a quest, named only by its quest id. It is the most common effect in surveyed quest triggers. What exactly it advances (objective, step, or status) is not written down in any source we have.

## Where it lives

An entry in the `effects` list of a [`QuestTrigger`](../components/quest-trigger.md) (418 uses in the surveyed worlds) or a [`TriggerDefinition`](../components/trigger-definition.md). `questId` is a [`Quest`](../components/quest.md) id. The server may regenerate quest-progress triggers itself.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-progress"` |
| `questId` | string | yes | a Quest id |

```json
{ "type": "quest-progress", "questId": "ques0001" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): one `quest-progress` on an accepted quest completed its main objective and the whole quest ("Quest Completed"), though the story said the task was not done. A second call showed the objective card again, plus a Major Event (154 XP) and relationship +15. `onCompleteEffects` then ran.

Not tested yet: a quest with two required objectives (does one call finish only one?).

## Pitfalls

- The server may regenerate quest-progress triggers on save. When you check a save, compare the triggers you authored, not every quest trigger in the world.
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`).

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`quest-objective-complete`](quest-objective-complete.md), [`quest-complete`](quest-complete.md)
- [``QuestTrigger` record`](../components/quest-trigger.md), [``Quest` record`](../components/quest.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs" field survey of 2 real worlds per branch (418 uses in 505 quest triggers); wiki "Saving and publishing safely" (regenerated triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 7.
