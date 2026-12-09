---
id: effect/item-remove
kind: effect
title: "item-remove"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-10-24 prod v37 (cleanup use)
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# item-remove

## What it is

Takes an authored item from the players from a trigger, quest or event reward. Use it for shop prices, trade-ins and cleanup of duplicate items.

## Where it lives

A trigger effect, valid in `TriggerDefinition.effects`, `QuestTrigger` effects and `onCompleteEffects` of a `Quest` or `NarrativeEvent`. `item` is an `ItemDefinition` id.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"item-remove"` |
| `item` | string | yes | Item record id |
| `quantity` | number | no | Positive whole number, default 1; `0`, `-3`, `1.5` fail with `game-state.schema.invalid-value` |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

```json
{ "type": "item-remove", "item": "item0001" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- v37 production play, Oct 2026: used as a cleanup (a "one of each" trigger: `player-item` of at least 2, then `item-remove` 1) because the narrator also hands out items, and in shops together with `item-add` (the shop charged twice when the engine's own item update read the same purchase).
- Tested (v38, prod, round 6, Dec 9, 2026): `quantity` 5 with 3 held removed all 3 (card "-3", row gone), no error; the narration kept mentioning the items.
- Not tested yet: `target` with several players.

## Pitfalls

- **Missing item id or an item name:** warning, `triggerDefinitions.<id> references missing items`.
- **Double charge** in shops: let the trigger own the whole purchase or pull it.
- **A status that arrives with an item** (a license): remove the previous version in the same trigger that grants the new one.

## Branch notes

Same on prod, beta and alpha; announced together with `item-add` (alpha Oct 16, prod Oct 23, 2026).

## Related

- [`item-add`](item-add.md)
- [`player-item` condition](../conditions/player-item.md)
- [Items](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes (the “Items: definitions, settings, shops and rewards” article, Dec 8, 2026): quantity, target, missing item.
- Patch notes: alpha Oct 16 and prod Oct 23, 2026.
- Live test: production v37, Oct 23-24, 2026 (field notes, items section; field notes, one-of-each cleanup).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 3.
