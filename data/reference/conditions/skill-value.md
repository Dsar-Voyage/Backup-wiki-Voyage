---
id: condition/skill-value
kind: condition
title: "skill-value"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html
---
# skill-value

## What it is

Compares a player's level in one skill. Use it to branch on trained skills or gate content behind a skill rank.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). References `Skill` entities (see [`Skill` record](../components/skill.md)).

## Shape

- `type`: `"skill-value"`.
- `skill`: string, required. A skill id (blank-world skills use ids such as `athletics`). A skill name or unknown id draws the warning "references missing skills"; the world still validates at publish.
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required. A string `"5"` is an error.

Minimal example (probed condition):

```json
{
  "type": "skill-value",
  "operator": "greaterThanOrEqual",
  "value": 2,
  "skill": "athletics"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, prod, Dec 8-9, 2026): `skill-value` on `athletics` `greaterThanOrEqual 0` matched although the player had not trained athletics; `greaterThanOrEqual 99` did not. A missing skill reads as level 0 (alpha patch note, Nov 13-14, 2026; prod and beta notes silent).
- Item skill bonuses show in the skill level (v38 test, items article); whether `skill-value` includes them is not tested.

- Tested (v38, prod, round 6, Dec 9, 2026): an untrained skill read 0 even with +5 gloves equipped; after a trigger raised it to 1 it read 6 (item bonus counted once trained). `player-skill` `set` 40 read 25 (`maxSkillLevel`).

Still needs a live test: multiplayer target.

## Pitfalls

- Using the skill name: warns and never matches. Fix: use the id.
- `value` as a string is a schema error.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Patch notes: alpha Sep 5, prod Sep 14, 2026 (skill-level triggers); alpha Nov 13-14, 2026 (missing skills read 0).

## Related

- [`Skill` record](../components/skill.md)
- [skill-checks](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html)
- [`action-success-level` condition](action-success-level.md)
- [`player-level` condition](player-level.md)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `skill-value` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- `POST /validate`, starter world with a Skill record, draft and publish, prod, beta, alpha, Dec 8, 2026.
- Live play, private production test world (engine v38), Dec 8-9, 2026: >= 0 matched untrained, >= 99 did not (the “Trigger phases and same-turn order” article).
- Patch notes: alpha Sep 5, prod Sep 14, alpha Nov 13-14, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 2-4, 9.
