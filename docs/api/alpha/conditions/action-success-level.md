# Trigger condition `action-success-level` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## action-success-level

- <a id="f-conditions-action-success-level-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-action-success-level-value"></a>`value`: string, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "action-success-level", "operator": "equals", "value": "great success"}
```

### What it is

Reacts to the tier of the player's current skill check (for example Great Success). Use it to give different story notes or effects for a failed, mixed or critical result. It targets the player whose check produced the result. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with this condition runs in the planning phase, so its `story` effects reach the narrator the same turn (see trigger phases). Tier names come from `successLevelSettings` (see skill-checks). [validator 2026-12-18]

### Shape

- `type`: `"action-success-level"`. [validator 2026-12-18]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-18]
- `value`: string, optional. A tier name from `successLevelSettings.tiers`, matched by name, not id. A number or `true` is a schema error. A missing value or an unknown name draws the warning `inactive-success-level-condition` ("No matching tier; this condition is inactive until a tier with this name exists."). [validator 2026-12-18]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, 2026-12-09): `lessThan` `"success"` matched Failure, Mixed Results and Basic Success, so tiers are ordered by rank (Basic Success is rank 3 of 7, below Success). `equals` `"Mixed Results"` matched that tier. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, 2026-12-09): `firstSuccessfulTierId` decides which tiers count as a success in the check record (`isSuccess`), separate from how the condition orders them. [tested prod v38 2026-12-09] [retest due]
- Tested (Nov 2026 test world): with a custom tier whose id differs from its name, only the name matched. [tested 2026-11] [retest due]

Still needs a live test: greaterThan ordering on custom tier sets; multiplayer: per-player targeting. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: custom tier sets were not played. The stock ordering held: `lessThan` success matched Basic Success, `greaterThanOrEqual` success matched Success. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Value is the tier name, not the id. `"great-success"` (the id) validated with warning `inactive-success-level-condition`; `"Great Success"` and `"great success"` both matched cleanly. Fix: use the name. [validator 2026-12-18]
- Combining with `story` or `story-text` is the error `game-state.invariant.trigger-action-success-level-story` ("Put the story check on a separate trigger."). `action` and `action-text` on the same trigger validated. [validator 2026-12-18]
- Renaming a tier leaves triggers inactive with only a warning. Fix: update every trigger that names it. [validator 2026-12-18]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch notes: alpha, Sep 3, 2026 (introduced; `phase` field added); alpha, Sep 21 (custom, blank or missing values load and stay inactive); beta, Sep 10; prod, Sep 14, 2026. [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `action-success-level` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- `POST /validate`, starter world, draft and publish, prod, beta, alpha, Dec 8, 2026: valid; with `story` it is the error above (the “Trigger phases and same-turn order” article).
- Live play, private production test world (engine v38), Dec 9, 2026: `lessThan` ordering and `isSuccess` (the “Skill checks, success tiers and skills” article evidence lines).
- Patch notes: alpha Sep 3 and Sep 21, beta Sep 10, prod Sep 14, 2026.
