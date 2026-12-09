---
id: effect/quest-next-step-clear
kind: effect
title: "quest-next-step-clear"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-next-step-clear

## What it is

A trigger effect that clears a quest's current Next Step, the line players see above the action box. A creator uses it when a step is done and nothing replaces it yet.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md) or [`QuestTrigger`](../components/quest-trigger.md). `questId` is a [`Quest`](../components/quest.md) id. A quest also stores its step in `nextStep`.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-next-step-clear"` |
| `questId` | string | yes | a Quest id |

```json
{ "type": "quest-next-step-clear", "questId": "ques0001" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): after a clear, the line fell back to the open objective's text, and a party step shown at the time disappeared too.

Not tested yet: clearing a step set by a narrative event.

## Pitfalls

- For a Next Step not tied to any quest, use `party-next-step-clear`, which needs no quest id.
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`).

## Branch notes

Same shape on prod, beta and alpha. Players see the current objective above the action box as "Next Step" since [beta 2026-06-29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971).

## Related

- [`quest-next-step-set`](quest-next-step-set.md), `party-next-step-clear`
- [``Quest` record`](../components/quest.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs"; patch note beta Jun 29, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 6.
