---
id: effect/quest-complete
kind: effect
title: "quest-complete"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-complete

## What it is

A trigger effect that completes a quest. A creator uses it to close a quest when an event or a flag shows its goal was reached, independent of the quest's own `completionCondition`.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md) or [`QuestTrigger`](../components/quest-trigger.md). `questId` is a [`Quest`](../components/quest.md) id. The quest's `onCompleteEffects` run when it completes (follow-up quests, events, rewards, an ending).

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-complete"` |
| `questId` | string | yes | a Quest id |

```json
{ "type": "quest-complete", "questId": "ques0001" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

## How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026):

- On an accepted quest, it completed the quest, gave XP (357 for one quest) and showed a "Quest Completed" card.
- On a quest that was only on offer (`available`), the trigger fired but the quest stayed `available` and its offer card came back. After the player accepted it, the same trigger completed it. So a quest must be accepted first.
- In the same test, completing both authored quests of an arc left the arc `active`; the effect does not end an arc.
- the field notes' patterns use one `quest-complete` per closer trigger for events with several endings.

## Pitfalls

- Completing an `available` quest does nothing, and the offer card reappears. Run `quest-accept` first, or let the player accept.
- No effect fails, abandons, expires or rejects a quest: `quest-fail`, `quest-abandon`, `quest-expire` and `quest-reject` are not in the validator's lists.
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`).

## Branch notes

Same shape on prod, beta and alpha. Completion rewards: the quest's `onCompleteEffects` can hold a `win-game` effect to end the game (validated draft and publish, all branches, 2026-12-08).

## Related

- [`quest-accept`](quest-accept.md), [`quest-progress`](quest-progress.md), [`win-game`](win-game.md)
- [``Quest` record`](../components/quest.md)
- [``quest-status` condition`](../conditions/quest-status.md), [``quests-completed` condition`](../conditions/quests-completed.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 9, 2026 (round 3): `quest-complete` on an offered quest did nothing until accepted; XP 357; arc stayed active.
- Field notes.
