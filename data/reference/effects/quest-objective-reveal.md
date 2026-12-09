---
id: effect/quest-objective-reveal
kind: effect
title: "quest-objective-reveal"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-objective-reveal

## What it is

A trigger effect that reveals a hidden objective of a quest (objective statuses are `hidden`, `active` and `completed`). A creator uses it to unfold a quest step by step.

## Where it lives

An entry in the `effects` list of a [`QuestTrigger`](../components/quest-trigger.md) (surveyed worlds: 48 uses there) or a [`TriggerDefinition`](../components/trigger-definition.md). `questId` is a [`Quest`](../components/quest.md) id, `objectiveId` an [`Objective`](../components/objective.md) id from that quest's `objectives`.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-objective-reveal"` |
| `questId` | string | yes | a Quest id |
| `objectiveId` | string | yes | an Objective id of that quest |

```json
{ "type": "quest-objective-reveal", "questId": "ques0001", "objectiveId": "obj00001" }
```

Validated at the draft stage on prod, beta and alpha (2026-12-08). The probe example with a made-up `obj1` drew the warning `game-state.invariant.invalid-reference`: `triggerDefinitions.trig0001 references missing objectives in the selected quest "obj1".` Real ids validated clean in the same family of checks (see [`quest-objective-complete`](quest-objective-complete.md)); this effect itself was not part of the wiki's full chain.

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): a card "Quest Update: New objective ..." appeared; the journal then listed only the revealed objective (hidden ones are not listed), and the Next Step line switched to it.

## Pitfalls

- The objective must be listed in the quest's `objectives` map as `{ "<objectiveId>": true }`.
- A missing id is only a warning (`game-state.invariant.invalid-reference`).

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`quest-objective-complete`](quest-objective-complete.md), [`quest-progress`](quest-progress.md)
- [``Objective` record`](../components/objective.md), [``Quest` record`](../components/quest.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026 (including the warning).
- Wiki "Quests and story arcs": field survey (48 uses in quest triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 3.
