---
id: setting/itemSettings
kind: setting
title: "itemSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# itemSettings

## What it is

`itemSettings` is the world-wide item setup: the currency name, item categories and equipment slots, items every new character starts with, switches for AI-made item art and tiers, and the item tiers (rarity bands with value ranges). Since Voyage 2.54.7 the `tiers` object is required.

## Where it lives

`initialGameState.itemSettings`, a top-level world setting. `ItemDefinition` entities reference it: `category` must match `itemCategories`, `slot` must match an `itemSlots` entry, `tier` should be a key of `tiers`.

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `currencyName` | string | yes | `"mark"` (empty string validates, but keep it filled) |
| `itemCategories` | array of strings | yes | `Currency, Armor, Weapon, Tool, Consumable` |
| `itemSlots` | array of `{ slot, category, quantity }` | yes | `head`, `body`, `legs`, `feet`, `hands`: each category `Armor`, quantity `1` |
| `startingItems` | array of `{ item, quantity }` | yes | `[]` |
| `imageGenerationEnabled` | boolean | yes | `true` |
| `tierGenerationEnabled` | boolean | yes | `true` |
| `tiers` | object keyed by tier key, 1 to 10 tiers | yes | `mundane`, `artisan`, `special`, `legendary` |

Tier fields (probed limits): `displayName` string 0-48 characters; `color` six-digit hex; `description` 1-2000 characters; `rarityGuidance` 1-2000 characters; `generationAllowed` boolean; `valueRange` `{ min, max }` in world currency; `bonusPolicy.initialMaximumPicks` optional number.

| Tier key | Color | `valueRange` | `generationAllowed` | `initialMaximumPicks` |
| --- | --- | --- | --- | --- |
| `mundane` | `#bcbcbc` | 1-100 | true | 1 |
| `artisan` | `#2fb6ff` | 30-500 | true | 2 |
| `special` | `#ce85ff` | 300-3000 | true | 3 |
| `legendary` | `#ff7865` | 3000-10000 | false | 4 |

Validator answers (2026-12-08, prod/beta/alpha, draft and publish): `itemSettings` without `tiers` is an `item-tier` error "Item tiers must be an object."; `"tiers": {}` is an `item-tier` error "Configure between 1 and 10 item tiers."; no `itemSettings` at all is two `game-state.schema.invalid-value` errors on `$.itemSettings`. An item whose `tier` is not configured is only a warning (`item-tier`: "This tier is not configured. The item is treated as unclassified until the tier is restored."). Adding a category (`"Relic"`) and a slot (`{ "slot": "ring", "category": "Armor", "quantity": 2 }`) validated. `itemValueVariation`, `lootValueMultiplier` and `lootValueVariability` are retired and draw `game-state.schema.unknown-field`.

```json
"itemSettings": {
  "currencyName": "Gull Mark",
  "itemCategories": ["Currency", "Armor", "Weapon", "Tool", "Consumable"],
  "itemSlots": [ { "slot": "head", "category": "Armor", "quantity": 1 } ],
  "startingItems": [ { "item": "itemcoin", "quantity": 20 } ],
  "imageGenerationEnabled": true,
  "tierGenerationEnabled": true,
  "tiers": {
    "mundane": { "displayName": "Mundane", "color": "#bcbcbc", "description": "Ordinary items.", "rarityGuidance": "Common everyday goods.", "generationAllowed": true, "valueRange": { "min": 1, "max": 100 }, "bonusPolicy": { "initialMaximumPicks": 1 } }
  }
}
```

Not validated as one block. The pieces validated: the blank-world value, and `startingItems` with an authored coin item on the starter world (draft and publish, three branches, 2026-12-08).

## How it works in play

Tested on a private production test world, engine v38, 2026-12-08/09.
- `startingItems` listed in a story start arrived equipped (gloves went into the Hands slot); inventory offered Equip and Unequip. An equipped item's skill bonus showed in the skill level; unequipping removed it (athletics 7 to 2) and re-equipping restored it.
- `imageGenerationEnabled: false`: an item the story made had no image. `tierGenerationEnabled: false`: a story-made item had no tier; its record held only name, category, bonuses and description.
- A coin item in category `Currency` showed in a Currencies section; a purchase narrated in the story took 2 of them. No separate money counter appeared: the item is the money.
- Earlier shop tests (Oct 2026, trigger-run shops) used the same pattern.

- Tested (v38, prod, round 6, Dec 9, 2026): the inventory's Currencies section showed the currency item's name ("Gull Mark x10"), not `currencyName` "mark". A custom `neck` slot for a custom Trinket category showed in a "Trinkets" group.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `generationAllowed: false` on a tier is valid.

Not tested yet: where `currencyName` shows (not in the inventory), `valueRange` and `generationAllowed` on AI-made items, `bonusPolicy.initialMaximumPicks`, and world-level `startingItems` in the creator.

## Pitfalls

- **No `tiers`** fails validation. A world rebuilt from an older download lacks the migrated tiers; copy in the four default tiers.
- **Empty `currencyName`** validates but earlier bugs gave blank new items and placeholder descriptions (Prod Nov 13, Alpha Nov 13). Keep it filled.
- **An item's `category` or `slot`** must match these lists exactly.
- **Unknown tier on an item** only warns and the item becomes "unclassified"; fix the key.
- **Retired fields** (`itemValueVariation` and the two loot fields) are warnings only.

## Branch notes

Same defaults, required fields and validator answers on prod, beta and alpha (2026-12-08, no differences). Some item notes reached alpha first (per-tier art and location-based tier and value on Nov 30; reward caps Nov 13); prod and beta have matching notes. Unknown-tier-is-a-warning: Beta Nov 30, Prod Dec 2, Alpha Nov 20 (items keep bonuses and value).

## Related

- [Items: definitions, settings, shops and rewards](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html)
- [Item tiers are required](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/item-tiers.html)
- [`ItemDefinition` record](../components/item-definition.md)
- [`item-add` effect](../effects/item-add.md), [`item-remove` effect](../effects/item-remove.md), [`player-item` condition](../conditions/player-item.md)
- [`aiInstructions` setting](ai-instructions.md) (`ItemGenerationAndUsage` task)

## Evidence

- Blank-world `itemSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/itemSettings.json`).
- `POST /validate` probes Dec 8, 2026: missing tiers, empty tiers, unknown item tier, category and slot additions, `startingItems` (wiki items, item-tiers).
- Field survey, 2 real worlds per branch.
- Patch notes: Prod Nov 13, Prod Dec 2, Beta Nov 30, Alpha Nov 13, Nov 20, Nov 30.
- Live play, private production test world, v38, Dec 8, 2026/09 rounds 1-2: equipped starting items, image and tier generation off, Currency item spent.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 1-2, probe P11.
