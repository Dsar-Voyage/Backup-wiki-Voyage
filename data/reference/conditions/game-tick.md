---
id: condition/game-tick
kind: condition
title: "game-tick"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/time-and-clock.html
---
# game-tick

## What it is

Compares the game tick, the engine's turn counter. Use it to start loaders after the opening, to pace systems, or to roll a few turns in before a random choice.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"game-tick"`.
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required.

Minimal example (probed condition):

```json
{
  "type": "game-tick",
  "operator": "greaterThan",
  "value": 10
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, prod, Dec 8-9, 2026): the tick rose by exactly 1 on each of 15 turns, the opening being tick 0. Travel to another location, "I sleep until morning" and "I wait for one hour" each still added 1. The tick counts turns, not time.
- Tested (2026): a trigger gated on `game-tick` = 0 once failed to fire in a fresh game. Start loaders at `game-tick >= 1`.
- Field notes (v37): roll a few ticks in (3 or later) before a random pick to avoid identical starts.

- Tested (v38, prod, round 6, Dec 9, 2026): a state-phase trigger on `equals` 0 fired at the opening (tick 0) in three new games; its planning-phase twin never logged a line, so planning triggers do not run on the opening.

## Pitfalls

- `equals 0` fires at the opening only in the state phase; a planning-phase trigger (action, action-text or action-success-level condition, or `phase: planning`) misses it. Fix: keep opening triggers in the state phase, or use `greaterThanOrEqual 1`.
- Do not use the tick for in-game time; it ignores skips.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`day` condition](day.md)
- [`time-of-day` condition](time-of-day.md)
- [`story-start` condition](story-start.md)
- [time and clock](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/time-and-clock.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `game-tick` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026: +1 per turn over 15 turns (the “Time and the clock” article).
- A trigger gated on `game-tick` = 0 failed once in a fresh game, 2026 (same article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 1, M2, M8 step 1: equals 0 fires at the opening in the state phase only.
