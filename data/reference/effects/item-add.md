---
id: effect/item-add
kind: effect
title: "item-add"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-10-24 prod v37 (trigger use)
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# item-add

## What it is

Gives the players an authored item from a trigger, quest or event reward. Use it for rewards, deliveries and shops that you control.

## Where it lives

A trigger effect: valid in `TriggerDefinition.effects`, `QuestTrigger` effects, and a `Quest` or `NarrativeEvent` `onCompleteEffects`. `item` is the id of an `ItemDefinition`. The matching condition is `player-item`.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"item-add"` |
| `item` | string | yes | Item record id, not its name |
| `quantity` | number | no | Positive whole number, default 1. The validator also prints a function form, which JSON cannot carry. |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

`quantity` of `0`, `-3` and `1.5` failed with `game-state.schema.invalid-value`.

```json
{ "type": "item-add", "item": "item0001", "quantity": 1 }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. `item-add` inside an `onCompleteEffects` list validated on all three branches. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- v37 production play, Oct 2026: a trigger-run item delivery worked when it checked `player-item` before `item-add`. The effect was used with `target: "satisfyingPlayers"`.
- The narrator also hands items over, and the engine's own item update settles purchases the story describes. A shop trigger that took a price and added the item was charged twice; a card handed over by the story a few turns early made the trigger's "has none" guard hold.
- Later notes say duplicates are rarer, including pickups a world trigger already handled (Alpha Dec 3, Prod Dec 5, 2026), but we have not retested.
- Tested (v38, prod, round 6, Dec 9, 2026): `item-add` worked on v38 (Tide Charm, Lead Sinker x3); a shop trigger that removed 2 coins and added a rope charged once (10 to 8), no double charge.
- Not tested yet: `target` with more than one player (this wiki does not test multiplayer).

## Pitfalls

- **Missing item id** (or the item's name instead of its id): only a warning at draft and publish, `triggerDefinitions.<id> references missing items "zzZZ9999"`. Read your warnings.
- **Double handing.** Add a cleanup trigger per item (count at least 2, then `item-remove` 1) and keep shop triggers only where they own the whole purchase.
- **A script-created item record.** In v38 a script cannot name a record created by the same push; set a flag and let a typed trigger add the item by its id (wiki trigger recipe 10).
- There is no `item-tier` effect (it failed validation).

## Branch notes

Same shape on prod, beta and alpha now. Alpha announced it October 16, prod October 23, 2026. On October 17 beta's validator still rejected the item types (field notes field note); the 2026-12-08 probe accepts them on beta.

## Related

- [`item-remove`](item-remove.md)
- [`player-item` condition](../conditions/player-item.md)
- [Items](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html)
- [Quest `onCompleteEffects`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)
- [Item definition component](../components/item-definition.md)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes: quantity values, `target`, missing item, `QuestTrigger` and `onCompleteEffects` (the “Items: definitions, settings, shops and rewards” article, Dec 8, 2026).
- Patch notes: alpha Oct 16 and prod Oct 23, 2026.
- Live test: production v37, Oct 23-24, 2026: double charge on shops, delivery trigger, cleanup trigger (field notes, items section).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 2, 4.
