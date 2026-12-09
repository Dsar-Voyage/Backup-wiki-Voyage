---
id: effect/quest-accept
kind: effect
title: "quest-accept"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-accept

## What it is

A trigger effect that puts a quest straight into the `accepted` status, so the player is already on it. A creator uses it when the story hands the player a job without an offer card, or to start a follow-up quest when one ends.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), of a [`QuestTrigger`](../components/quest-trigger.md), or in a [`Quest`](../components/quest.md)'s `onCompleteEffects` (the follow-up pattern). `value` is a Quest id.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"quest-accept"` |
| `operator` | enum | yes | `set` |
| `value` | string | yes | a Quest id |

```json
{ "type": "quest-accept", "operator": "set", "value": "ques0001" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). The same effect inside a quest's `onCompleteEffects` (wiki's arc/objective/follow-up chain) validated with no errors or warnings at draft and publish on all three.

## How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026), on a hidden quest: the quest appeared under In Progress, set active, with its objective in the story. No offer card.

- On the same turn, another authored quest that was on offer also became accepted, and an offer the narrator had made expired. The player's action that turn was "I offer to help Oswin with his oar" and the other quest's offer card was on screen; this repeated in a second test. A later `quest-accept` on an action that only asked a question ("I ask Bram about the lost buoy") left another open offer alone. So the player's words can accept an open offer on their own.
- `quest-plan` on a quest that was already accepted changed nothing (see [`quest-plan`](quest-plan.md)).

- Tested (v38, prod, round 6, Dec 9, 2026): on a `hidden` quest, the quest went straight to In Progress with no offer card; the authored `nextStep` showed above the action box.

## Pitfalls

- A Quest id that does not exist is only a warning: `game-state.invariant.invalid-reference`. Check the id yourself.
- Keep the trigger's keywords away from phrases such as "I'll help" if other quests are on offer; the player's wording may accept them too.
- Use `quest-init` instead when the player should get a "New Quest" card and a choice.

## Branch notes

Same shape on prod, beta and alpha. The patch notes pair `quest-accept` with quests that start accepted ([alpha 2026-09-10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547748972137807934); prod 2026-09-21 gave creators control over when quests become available or accepted).

## Related

- [`quest-plan`](quest-plan.md), [`quest-init`](quest-init.md), [`quest-complete`](quest-complete.md)
- [``Quest` record`](../components/quest.md), [``QuestTrigger` record`](../components/quest-trigger.md)
- [``quest-status` condition`](../conditions/quest-status.md)
- [`Quests and story arcs`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs": chain with `quest-accept` in `onCompleteEffects` validated, draft and publish, all branches, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (rounds 1-2): status result and same-turn offer acceptance.
- Patch notes alpha Sep 10, 2026, prod Sep 21, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 2.
