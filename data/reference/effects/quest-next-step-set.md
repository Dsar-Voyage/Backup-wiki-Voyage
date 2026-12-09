---
id: effect/quest-next-step-set
kind: effect
title: "quest-next-step-set"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-next-step-set

## What it is

A trigger effect that sets a quest's Next Step, the line players see above the action box. A creator uses it to point the player at the next goal, for example after an objective or when a narrative event starts.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md) or [`QuestTrigger`](../components/quest-trigger.md). `questId` is a [`Quest`](../components/quest.md) id. The quest's own `nextStep` field has the same `text` and `source`.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-next-step-set"` |
| `questId` | string | yes | a Quest id |
| `text` | string | yes | the step text |
| `source` | enum | yes | `objective`, `narrative-event` |

```json
{ "type": "quest-next-step-set", "questId": "ques0001", "text": "Find the harbor master.", "source": "objective" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). In the wiki's quest chain (with `source: "objective"`) and narrative-event chain (with `source: "narrative-event"`) it validated with no errors or warnings at draft and publish on all three.

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): on an accepted quest, the line above the action box ("Objective: ...") changed to the new text with no card; a later `party-next-step-set` replaced it.

Not tested yet: `source: "narrative-event"` on a quest, and the effect without `source`.

## Pitfalls

- The probe lists `source` as required (not tested without it). Use `objective` for steps from a quest objective, `narrative-event` for steps owned by an event.
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`).
- Without a quest, use [`party-next-step-set`](party-next-step-set.md).

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`quest-next-step-clear`](quest-next-step-clear.md), [`party-next-step-set`](party-next-step-set.md), [`quest-objective-complete`](quest-objective-complete.md)
- [`narrative-event-start`](narrative-event-start.md)
- [``Quest` record`](../components/quest.md), [``NarrativeEvent` record`](../components/narrative-event.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html), [`Narrative events`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrative-events.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026 (required fields and enum).
- Wiki "Quests and story arcs" and "Narrative events": chains validated, draft and publish, all branches, Dec 8, 2026.
- Patch note beta Jun 29, 2026 ("Next Step").
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 4.
