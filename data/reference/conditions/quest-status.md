---
id: condition/quest-status
kind: condition
title: "quest-status"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# quest-status

## What it is

Compares the status of a quest. Use it to react to accepted, completed or abandoned quests, or to make a trigger fire only while a quest is in progress.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). Also valid inside quest triggers.

## Shape

- `type`: `"quest-status"`.
- `questId`: string, required. A quest id (probed example `ques0001`). References `Quest` entities (see [`Quest` record](../components/quest.md)).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. One of the eight statuses: `hidden`, `planned`, `available`, `expired`, `accepted`, `completed`, `abandoned`, `rejected`.

Minimal example (probed condition):

```json
{
  "type": "quest-status",
  "questId": "ques0001",
  "operator": "equals",
  "value": "accepted"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Live facts about the statuses (v38, prod, Dec 8-9, 2026, effect side): `quest-plan` sets `planned` (not shown in the journal), `quest-init` sets `available` (offer card and journal), `quest-accept` sets `accepted` (In Progress). `quest-complete` did nothing on an offered quest until it was accepted.
- Not tested: the typed condition itself. Test: read `quest-status equals accepted` the turn after `quest-accept`.

- Tested (v38, prod, round 6, Dec 9, 2026): `equals` completed and regex `^(accepted|completed)$` matched a completed quest; `equals` available matched an offered one.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): the value is not checked: "finished" validates with no diagnostic.

## Pitfalls

- `quest-complete` on an `available` quest leaves it `available`. Fix: accept first.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`quests-completed` condition](quests-completed.md)
- [`quest-accept` effect](../effects/quest-accept.md)
- [`quest-complete` effect](../effects/quest-complete.md)
- [`Quest` record](../components/quest.md)
- [quests-and-arcs](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `quest-status` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- `POST /validate`, a quest trigger with `story` and `quest-status`, all branches (the “Quests and story arcs” article).
- Live play, private production test world (engine v38), Dec 8-9, 2026: effect-side statuses.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 9-10, probe P21.
