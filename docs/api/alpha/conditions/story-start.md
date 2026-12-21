# Trigger condition `story-start` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## story-start

- <a id="f-conditions-story-start-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-story-start-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "story-start", "operator": "equals", "value": "strt0001"}
```

### What it is

Checks which Story Start the game began from, so a trigger can give one start its own items, quests or setup after the opening narration. The value is the Story Start's id. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-21]

### Shape

- `type`: `"story-start"`. [validator 2026-12-21]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-21]
- `value`: string, required. The Story Start id (probed example `strt0001`). References `StoryStart` entities (see `StoryStart` record). [validator 2026-12-21]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested yet. Test: two Story Starts, one trigger per start that adds a distinct item, and check each start gets only its own item. [not yet tested]
- A related live fact: a trigger gated on `game-tick` = 0 once failed to fire in a fresh game; start loaders at `game-tick >= 1` (see `game-tick` condition). Whether a `story-start` trigger fires on tick 0 is not tested. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the start's id fired at tick 0 (the opening) in the state phase, in two starts; the start's name never fired. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: regex over start ids. [not yet tested]

### Pitfalls

- Using the start's name instead of its id: the probe example uses the id. Whether a name is accepted or warned is not tested; use the id. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch notes: alpha, Oct 14, 2026 ("Story Start conditions give different starts their own resources, quests, or other setup after the opening narration"); beta, Oct 16, 2026; prod, Oct 19, 2026 ("Creators can now write triggers that check which Story Start a game began from"). [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `story-start` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Patch notes: alpha Oct 14, beta Oct 16, prod Oct 19, 2026 (wiki changelog).
- Not tested in live play.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 1, M8 step 1.
