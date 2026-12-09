---
id: condition/read-boolean
kind: condition
title: "read-boolean"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# read-boolean

## What it is

Reads a boolean flag from world storage by key. Use it as a done flag, a switch set by another trigger, or the gate on a one-shot that must retry.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. The flag is set by the [`write-boolean` effect](../effects/write-boolean.md) effect or by a script writing `storage`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"read-boolean"`.
- `key`: string, required. The storage key.
- `operator`: `equals`, `notEquals`. Required.
- `value`: boolean, required.

Minimal example (probed condition):

```json
{
  "type": "read-boolean",
  "key": "festivalOpened",
  "operator": "equals",
  "value": true
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, prod, round 4, 2026-12-09): a key nothing had written read as false. `equals false` and `notEquals true` fired; `equals true` did not. The key did not appear in storage until something wrote it.
- Tested (25-tester rounds, Nov 2026): a flag written with a typed `write-boolean` is not visible to other triggers' conditions in the same turn. A flag set by a script-based dispatcher did chain within the turn. Gate follow-ups on the starter's own conditions, or let them act next turn.
- Tested (field notes, v37): typed `read-boolean` gates cost no script budget; use them to keep every-turn scripts quiet.
- Draft and publish validation: a trigger with 5 `read-boolean` conditions passed; 6 failed at publish only (`game-state.limit.trigger-condition-count`).

- Tested (v38, prod, round 6, Dec 9, 2026): a typed `write-boolean` (and a `toggle`) was not seen by same-turn readers; the next turn saw it. Confirmed again on v38.

## Pitfalls

- Gating a follow-up on a flag written by a typed effect in the same turn sees false. Fix: gate on the starter's conditions or wait a turn.
- Ending a one-shot by setting `skip = true` in its script left a non-recurring trigger firing every turn. Fix: use a recurring trigger gated on a done flag.
- To clear a stored value, set it to `""`; `delete storage[key]` did not stick.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`write-boolean` effect](../effects/write-boolean.md)
- [`read-number` condition](read-number.md)
- [`read-string` condition](read-string.md)
- [trigger recipes](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html)
- [trigger scripts](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-scripts.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `read-boolean` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), round 4, Dec 9, 2026: never-written flag reads false (the “Trigger recipes” article).
- 25-tester rounds on one event chain, Nov 2026: same-turn visibility of typed writes.
- `POST /validate`, starter world, draft and publish, prod, beta, alpha, Dec 8, 2026: 5 vs 6 conditions.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-4.
