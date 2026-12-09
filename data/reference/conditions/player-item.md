---
id: condition/player-item
kind: condition
title: "player-item"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-10 prod v37
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# player-item

## What it is

Compares how many of an item the player holds. Use it for shops, key-item gates and delivery quests.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). The item effects are [`item-add` effect](../effects/item-add.md) and [`item-remove` effect](../effects/item-remove.md); there is no `player-item` effect.

## Shape

- `type`: `"player-item"`.
- `item`: string, required. An item id (probed example `item0001`). References `ItemDefinition` entities (see [`ItemDefinition` record](../components/item-definition.md)).
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required. The quantity to compare.

Minimal example (probed condition):

```json
{
  "type": "player-item",
  "item": "item0001",
  "operator": "greaterThanOrEqual",
  "value": 1
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (Oct 2026 test worlds): a shop is a recurring `action` trigger that checks coins with `player-item`, then removes coins and adds the item. Watch for double-settled purchases.
- Tested (field notes, v37): one typed trigger per item, gated on the event's done flag and `player-item < 1`, gives each item once; a trigger's `player-item < 1` guard held.
- Tested (v38, prod, Dec 2026): a Currency-category item counts as money; a purchase in the story took 2 coins (effect side).
- In a script, `check({type:'player-item', item})` can return a map per character instead of a number. Turn it into a number before comparing, or an "enough coins?" test silently passes.

Still needs a live test: v38 typed condition with a per-character map in multiplayer.

- Tested (v38, prod, round 6, Dec 9, 2026): by id on v38: `equals` 0, `greaterThanOrEqual` 1 and `equals` 10 (coins) matched; after a shop trigger, `equals` 8 matched. A name variant correctly stayed silent (it warns at validation).

## Pitfalls

- Comparing a per-character map as if it were a number. Fix: sum or pick the character.
- Using item names (field notes, v37, say the condition took an item name; the probed example uses an id). Use ids on v38.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Source note: first seen on alpha (Oct 17, 2026); prod validator accepted it with release 2.51.7 (field notes); beta rejected it on Oct 17, 2026 but accepts it now.

## Related

- [`item-add` effect](../effects/item-add.md)
- [`item-remove` effect](../effects/item-remove.md)
- [`ItemDefinition` record](../components/item-definition.md)
- [items](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `player-item` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live tests of trigger-run shops on test worlds, Oct 2026 (the “Items: definitions, settings, shops and rewards” article).
- Field notes (v37): field notes items section.
- Patch note: alpha, Oct 17, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 3-4.
