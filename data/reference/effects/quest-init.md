---
id: effect/quest-init
kind: effect
title: "quest-init"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-init

## What it is

A trigger effect that makes a quest `available`: the player gets a "New Quest" card with Reject and Accept. A creator uses it to offer a quest at a story moment.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), of a [`QuestTrigger`](../components/quest-trigger.md), or in a [`Quest`](../components/quest.md)'s `onCompleteEffects`. `value` is a Quest id. In surveyed real worlds, quest triggers used it 62 times.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-init"` |
| `operator` | enum | yes | `set` |
| `value` | string | yes | a Quest id |

```json
{ "type": "quest-init", "operator": "set", "value": "ques0001" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

## How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026), on a hidden quest: a "New Quest" card with Reject and Accept appeared, and the quest sat under Available in the journal. A quest the story start listed in `startingQuests` was also offered at the opening, even though its own `status` was `hidden`; the story start wins.

## Pitfalls

- A Quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`).
- The player's wording can accept an open offer on its own (see [`quest-accept`](quest-accept.md)); an offer made here may be accepted by an action such as "I offer to help".
- A world may only start a quest as `hidden`, `planned`, `available` or `accepted`. Any other starting `status` fails with `game-state.invariant.invalid-quest-starting-status`.

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`quest-plan`](quest-plan.md), [`quest-accept`](quest-accept.md)
- [`../components/quest.md`](../components/quest.md), [`../components/story-start.md`](../components/story-start.md)
- [`../systems/quests-and-arcs.md`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs": survey of 2 real worlds per branch (62 uses in quest triggers); status table.
- Live play, private production test world, engine v38, Dec 8-9 and Dec 9, 2026 (rounds 1-2).
