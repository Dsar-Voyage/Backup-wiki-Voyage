---
id: effect/quest-plan
kind: effect
title: "quest-plan"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-plan

## What it is

A trigger effect that sets a quest to `planned`: reserved, not shown to the player, not in the journal. A creator uses it to hold a quest back until a later trigger offers or accepts it.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), of a [`QuestTrigger`](../components/quest-trigger.md), or in a [`Quest`](../components/quest.md)'s `onCompleteEffects`. `value` is a Quest id.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-plan"` |
| `operator` | enum | yes | `set` |
| `value` | string | yes | a Quest id |

```json
{ "type": "quest-plan", "operator": "set", "value": "ques0001" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

## How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026), on a hidden quest: the quest became `planned` and the player saw nothing; planned quests are not in the journal. `quest-plan` on a quest that was already accepted changed nothing.

## Pitfalls

- A Quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`).
- Planned does not mean offered; use [`quest-init`](quest-init.md) to put it on offer.

## Branch notes

Same shape on prod, beta and alpha. The patch notes pair `quest-plan` with reserved questlines ([alpha 2026-09-10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547748972137807934)); the `planned` status is also a legal starting status.

## Related

- [`quest-init`](quest-init.md), [`quest-accept`](quest-accept.md)
- [``Quest` record`](../components/quest.md)
- [``quest-status` condition`](../conditions/quest-status.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026: status and visibility; no effect on an accepted quest.
- Patch note alpha Sep 10, 2026.
