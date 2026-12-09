---
id: effect/quest-objective-complete
kind: effect
title: "quest-objective-complete"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-objective-complete

## What it is

A trigger effect that marks one objective of a quest as `completed`. A creator uses it in a quest trigger when the story shows a step was done.

## Where it lives

An entry in the `effects` list of a [`QuestTrigger`](../components/quest-trigger.md) (surveyed worlds: 25 uses there) or a [`TriggerDefinition`](../components/trigger-definition.md). `questId` is a [`Quest`](../components/quest.md) id, `objectiveId` an [`Objective`](../components/objective.md) id listed in that quest's `objectives`.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-objective-complete"` |
| `questId` | string | yes | a Quest id |
| `objectiveId` | string | yes | an Objective id of that quest |

```json
{ "type": "quest-objective-complete", "questId": "ques0001", "objectiveId": "obj00001" }
```

Validated at the draft stage on prod, beta and alpha. The probe example with a made-up `obj1` drew the warning `game-state.invariant.invalid-reference`: `triggerDefinitions.trig0001 references missing objectives in the selected quest "obj1".` With real ids, in the wiki's quest chain, it validated with no errors or warnings at draft and publish on all three (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): on an already-completed quest, a card listed both objectives as completed, including one never revealed.

Not tested yet: whether completing every objective completes an open quest by itself.

## Pitfalls

- The objective must be listed in the quest's `objectives` map as `{ "<objectiveId>": true }`; an array fails validation.
- A missing quest or objective id is only a warning (`game-state.invariant.invalid-reference`); the validator does not check the link otherwise.
- Objectives have no create operation in the API; a new one goes under any unused key in a full-document upload, and the server returns the real id in `data.entityIds`.

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`quest-objective-reveal`](quest-objective-reveal.md), [`quest-next-step-set`](quest-next-step-set.md), [`quest-complete`](quest-complete.md)
- [``Objective` record`](../components/objective.md), [``Quest` record`](../components/quest.md), [``QuestTrigger` record`](../components/quest-trigger.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026 (including the warning).
- Wiki "Quests and story arcs": chain validated (draft and publish, all branches, Dec 8, 2026); field survey (25 uses in 505 quest triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 9.
