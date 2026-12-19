# Trigger condition `player-level` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-19 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-level

- <a id="f-conditions-player-level-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-player-level-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-level", "operator": "greaterThanOrEqual", "value": 5}
```

### What it is

Compares the player's character level. Use it to unlock content, change systems by level, or cap levels by story period. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). The matching player-level effect changes the level. [validator 2026-12-19]

### Shape

- `type`: `"player-level"`. [validator 2026-12-19]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-19]
- `value`: number, required. [validator 2026-12-19]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested as a condition. Test: raise the level with the effect and read `greaterThanOrEqual` the next turn. [not yet tested]
- Related live facts about the effect: v38, prod, Dec 8-9, 2026: `player-level` add 4 and set 25 each showed one Level Up card; lowering the level by trigger kept attributes and spent points (v37, 2026-11-12). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `greaterThanOrEqual` 2 matched at level 3; `equals` 30 and `>= 2` at level 30. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: multiplayer target. [not yet tested]

### Pitfalls

- In multiplayer, which character's level is read is not tested. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-level` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Levels, XP, abilities and resources” article: conditions `player-level`, `skill-value`, `player-resource`.
- Not tested as a condition in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 7, 11.
