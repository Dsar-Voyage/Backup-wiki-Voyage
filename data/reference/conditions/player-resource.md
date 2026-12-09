---
id: condition/player-resource
kind: condition
title: "player-resource"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-resource

## What it is

Compares one of the player's resources (such as health or a custom mana). Use it for low-health heals, resource-gated actions and death checks.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). References `Resource` entities (see [`Resource` record](../components/resource.md)). The blank world has `health`.

## Shape

- `type`: `"player-resource"`.
- `resource`: string, required. A resource key or id. A missing resource draws the warning `game-state.invariant.invalid-reference` ("references missing resources"); the probed example `stamina` did this.
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required.

Minimal example (probed condition):

```json
{
  "type": "player-resource",
  "resource": "stamina",
  "operator": "greaterThanOrEqual",
  "value": 10
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. It drew the warning `game-state.invariant.invalid-reference`: the trigger references missing resources "stamina" (the example ids do not exist in the probe world).

## How it works in play

- Tested (v38, prod, Dec 8-9, 2026): `player-resource` on `health` `lessThanOrEqual 0` matched on the turn health reached 0; the story only said the character's legs gave way.
- No condition reads the party's health as a whole: `player-health`, `player-health-percent` and `party-size` are rejected.

- Tested (v38, prod, round 6, Dec 9, 2026): a custom resource matched by its id and also by its name ("Grit"), despite the validator warning on names. `health` `<= 40` matched in planning before a heal.

Still needs a live test: multiplayer target.

## Pitfalls

- Case matters: `"Health"` validates but warns `invalid-reference`; `"health"` is clean. Fix: use the exact key.
- A resource that does not exist yet warns but still validates; it never matches.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [player-resource effect](../effects/player-resource.md)
- [`Resource` record](../components/resource.md)
- [endings-and-death](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)
- [progression](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-resource` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`). The probe example drew the warning above.
- Live play, private production test world (engine v38), Dec 8-9, 2026: health <= 0 matched (the “Endings, death and permadeath” article).
- Wiki the “Levels, XP, abilities and resources” article: case-sensitive ids.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 7-8.
