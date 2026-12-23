# Trigger condition `game-tick` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## game-tick

- <a id="f-conditions-game-tick-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-game-tick-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "game-tick", "operator": "greaterThan", "value": 10}
```

### What it is

Compares the game tick, the engine's turn counter. Use it to start loaders after the opening, to pace systems, or to roll a few turns in before a random choice. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-23]

### Shape

- `type`: `"game-tick"`. [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-23]
- `value`: number, required. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, Dec 8-9, 2026): the tick rose by exactly 1 on each of 15 turns, the opening being tick 0. Travel to another location, "I sleep until morning" and "I wait for one hour" each still added 1. The tick counts turns, not time. [tested prod v38 2026-12-09] [retest due]
- Tested (2026): a trigger gated on `game-tick` = 0 once failed to fire in a fresh game. Start loaders at `game-tick >= 1`. [tested prod v38 2026-12-09] [retest due]
- Field notes (v37): roll a few ticks in (3 or later) before a random pick to avoid identical starts. [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a state-phase trigger on `equals` 0 fired at the opening (tick 0) in three new games; its planning-phase twin never logged a line, so planning triggers do not run on the opening. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- `equals 0` fires at the opening only in the state phase; a planning-phase trigger (action, action-text or action-success-level condition, or `phase: planning`) misses it. Fix: keep opening triggers in the state phase, or use `greaterThanOrEqual 1`. [tested prod v38 2026-12-09] [retest due]
- Do not use the tick for in-game time; it ignores skips. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `game-tick` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026: +1 per turn over 15 turns (the “Time and the clock” article).
- A trigger gated on `game-tick` = 0 failed once in a fresh game, 2026 (same article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 1, M2, M8 step 1: equals 0 fires at the opening in the state phase only.
