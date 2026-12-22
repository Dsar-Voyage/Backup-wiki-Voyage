# Trigger condition `player-resource` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-resource

- <a id="f-conditions-player-resource-resource"></a>`resource`: string, required [validator]
- <a id="f-conditions-player-resource-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-player-resource-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-resource", "resource": "stamina", "operator": "greaterThanOrEqual", "value": 10}
```

### What it is

Compares one of the player's resources (such as health or a custom mana). Use it for low-health heals, resource-gated actions and death checks. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). References `Resource` entities (see `Resource` record). The blank world has `health`. [validator 2026-12-21]

### Shape

- `type`: `"player-resource"`. [validator 2026-12-21]
- `resource`: string, required. A resource key or id. A missing resource draws the warning `game-state.invariant.invalid-reference` ("references missing resources"); the probed example `stamina` did this. [validator 2026-12-21]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-21]
- `value`: number, required. [validator 2026-12-21]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. It drew the warning `game-state.invariant.invalid-reference`: the trigger references missing resources "stamina" (the example ids do not exist in the probe world). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, Dec 8-9, 2026): `player-resource` on `health` `lessThanOrEqual 0` matched on the turn health reached 0; the story only said the character's legs gave way. [tested prod v38 2026-12-09] [retest due]
- No condition reads the party's health as a whole: `player-health`, `player-health-percent` and `party-size` are rejected. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a custom resource matched by its id and also by its name ("Grit"), despite the validator warning on names. `health` `<= 40` matched in planning before a heal. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: multiplayer target. [not yet tested]

### Pitfalls

- Case matters: `"Health"` validates but warns `invalid-reference`; `"health"` is clean. Fix: use the exact key. [validator 2026-12-21]
- A resource that does not exist yet warns but still validates; it never matches. [validator 2026-12-21]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-resource` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`). The probe example drew the warning above.
- Live play, private production test world (engine v38), Dec 8-9, 2026: health <= 0 matched (the “Endings, death and permadeath” article).
- Wiki the “Levels, XP, abilities and resources” article: case-sensitive ids.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 7-8.
