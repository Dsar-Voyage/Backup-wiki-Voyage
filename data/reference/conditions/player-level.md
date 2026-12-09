---
id: condition/player-level
kind: condition
title: "player-level"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-level

## What it is

Compares the player's character level. Use it to unlock content, change systems by level, or cap levels by story period.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). The matching [player-level effect](../effects/player-level.md) changes the level.

## Shape

- `type`: `"player-level"`.
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required.

Minimal example (probed condition):

```json
{
  "type": "player-level",
  "operator": "greaterThanOrEqual",
  "value": 5
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested as a condition. Test: raise the level with the effect and read `greaterThanOrEqual` the next turn.
- Related live facts about the effect: v38, prod, Dec 8-9, 2026: `player-level` add 4 and set 25 each showed one Level Up card; lowering the level by trigger kept attributes and spent points (v37, 2026-11-12).

- Tested (v38, prod, round 6, Dec 9, 2026): `greaterThanOrEqual` 2 matched at level 3; `equals` 30 and `>= 2` at level 30.

Still needs a live test: multiplayer target.

## Pitfalls

- In multiplayer, which character's level is read is not tested.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [player-level effect](../effects/player-level.md)
- [`skill-value` condition](skill-value.md)
- [progression](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-level` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Levels, XP, abilities and resources” article: conditions `player-level`, `skill-value`, `player-resource`.
- Not tested as a condition in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 7, 11.
