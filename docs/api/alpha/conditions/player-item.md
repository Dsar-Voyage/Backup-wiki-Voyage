# Trigger condition `player-item` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-item

- <a id="f-conditions-player-item-item"></a>`item`: string, required [validator]
- <a id="f-conditions-player-item-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-player-item-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-item", "item": "item0001", "operator": "greaterThanOrEqual", "value": 1}
```

### What it is

Compares how many of an item the player holds. Use it for shops, key-item gates and delivery quests. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). The item effects are `item-add` effect and `item-remove` effect; there is no `player-item` effect. [validator 2026-12-23]

### Shape

- `type`: `"player-item"`. [validator 2026-12-23]
- `item`: string, required. An item id (probed example `item0001`). References `ItemDefinition` entities (see `ItemDefinition` record). [validator 2026-12-23]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-23]
- `value`: number, required. The quantity to compare. [validator 2026-12-23]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (Oct 2026 test worlds): a shop is a recurring `action` trigger that checks coins with `player-item`, then removes coins and adds the item. Watch for double-settled purchases. [tested prod v37 2026-10] [retest due]
- Tested (field notes, v37): one typed trigger per item, gated on the event's done flag and `player-item < 1`, gives each item once; a trigger's `player-item < 1` guard held. [tested v37] [retest due]
- Tested (v38, prod, Dec 2026): a Currency-category item counts as money; a purchase in the story took 2 coins (effect side). [tested prod v38 2026-12] [retest due]
- In a script, `check({type:'player-item', item})` can return a map per character instead of a number. Turn it into a number before comparing, or an "enough coins?" test silently passes. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: v38 typed condition with a per-character map in multiplayer. [not yet tested]

- Tested (v38, prod, round 6, Dec 9, 2026): by id on v38: `equals` 0, `greaterThanOrEqual` 1 and `equals` 10 (coins) matched; after a shop trigger, `equals` 8 matched. A name variant correctly stayed silent (it warns at validation). [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Comparing a per-character map as if it were a number. Fix: sum or pick the character. [tested prod v38 2026-12-09] [retest due]
- Using item names (field notes, v37, say the condition took an item name; the probed example uses an id). Use ids on v38. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Source note: first seen on alpha (Oct 17, 2026); prod validator accepted it with release 2.51.7 (field notes); beta rejected it on Oct 17, 2026 but accepts it now. [tested prod v37 2026-10-17] [retest due]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-item` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live tests of trigger-run shops on test worlds, Oct 2026 (the “Items: definitions, settings, shops and rewards” article).
- Field notes (v37): field notes items section.
- Patch note: alpha, Oct 17, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 3-4.
