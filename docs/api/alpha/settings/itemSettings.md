# World setting `itemSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## itemSettings

### What it is

`itemSettings` is the world-wide item setup: the currency name, item categories and equipment slots, items every new character starts with, switches for AI-made item art and tiers, and the item tiers (rarity bands with value ranges). Since Voyage 2.54.7 the `tiers` object is required. [official]

### Where it lives

`initialGameState.itemSettings`, a top-level world setting. `ItemDefinition` entities reference it: `category` must match `itemCategories`, `slot` must match an `itemSlots` entry, `tier` should be a key of `tiers`. [official]

### Fields

- <a id="f-setting-itemSettings-currencyName"></a>`currencyName` (string): Blank-World Default: `"mark"` (empty string validates, but keep it filled)
- <a id="f-setting-itemSettings-tiers"></a>`tiers` (object): Blank-World Default: `mundane`, `artisan`, `special`, `legendary`
- <a id="f-setting-itemSettings-tierGenerationEnabled"></a>`tierGenerationEnabled` (boolean): Blank-World Default: `true`
- <a id="f-setting-itemSettings-imageGenerationEnabled"></a>`imageGenerationEnabled` (boolean): Blank-World Default: `true`
- <a id="f-setting-itemSettings-itemSlots"></a>`itemSlots` (array): Blank-World Default: `head`, `body`, `legs`, `feet`, `hands`: each category `Armor`, quantity `1`
- <a id="f-setting-itemSettings-itemCategories"></a>`itemCategories` (array): Blank-World Default: `Currency, Armor, Weapon, Tool, Consumable`
- <a id="f-setting-itemSettings-startingItems"></a>`startingItems` (array): Blank-World Default: `[]`

Official default [official]:

```json
{
 "currencyName": "mark",
 "tiers": {
  "mundane": {
   "displayName": "Mundane",
   "color": "#bcbcbc",
   "description": "Ordinary items appropriate to the setting.\n\nNew equippable items may have up to 1 bonus picks. Prefer suitable bonuses; zero bonuses is valid. Never invent unsupported mechanics. Non-equippable items receive no equipment bonuses. Use low-to-mid world trait examples for the same type and target; explicit creator limits take priority.",
   "rarityGuidance": "Common everyday goods, broadly available in this world.",
   "generationAllowed": true,
   "valueRange": {
    "min": 1,
    "max": 100
   },
   "bonusPolicy": {
    "initialMaximumPicks": 1
   }
  },
  "artisan": {
   "displayName": "Artisan",
   "color": "#2fb6ff",
   "description": "Exceptional craftsmanship or quality without extraordinary properties.\n\nNew equippable items may have up to 2 bonus picks. Prefer suitable bonuses; zero bonuses is valid. Never invent unsupported mechanics. Non-equippable items receive no equipment bonuses. Use low-to-mid world trait examples for the same type and target; explicit creator limits take priority.",
   "rarityGuidance": "Uncommon goods made by skilled craftspeople or specialists.",
   "generationAllowed": true,
   "valueRange": {
    "min": 30,
    "max": 500
   },
   "bonusPolicy": {
    "initialMaximumPicks": 2
   }
  },
  "special": {
   "displayName": "Special",
   "color": "#ce85ff",
   "description": "Meaningful magical, supernatural, advanced-technological, or equivalent extraordinary properties relative to this world.\n\nNew equippable items may have up to 3 bonus picks. Prefer suitable bonuses; zero bonuses is valid. Never invent unsupported mechanics. Non-equippable items receive no equipment bonuses. Use low-to-mid world trait examples for the same type and target; explicit creator limits take priority.",
   "rarityGuidance": "Rare extraordinary items found in exceptional places or circumstances.",
   "generationAllowed": true,
   "valueRange": {
    "min": 300,
    "max": 3000
   },
   "bonusPolicy": {
    "initialMaximumPicks": 3
   }
  },
  "legendary": {
   "displayName": "Legendary",
   "color": "#ff7865",
   "description": "Artifacts or significant items at the upper end of this world’s hierarchy.\n\nNew equippable items may have up to 4 bonus picks. Prefer suitable bonuses; zero bonuses is valid. Never invent unsupported mechanics. Non-equippable items receive no equipment bonuses. Use low-to-mid world trait examples for the same type and target; explicit creator limits take priority.",
   "rarityGuidance": "Unique or exceedingly rare artifacts, placed deliberately by the creator.",
   "generationAllowed": false,
   "valueRange": {
    "min": 3000,
    "max": 10000
   },
   "bonusPolicy": {
    "initialMaximumPicks": 4
   }
  }
 },
 "tierGenerationEnabled": true,
 "imageGenerationEnabled": true,
 "itemSlots": [
  {
   "slot": "head",
   "category": "Armor",
   "quantity": 1
  },
  {
   "slot": "body",
   "category": "Armor",
   "quantity": 1
  },
  {
   "slot": "legs",
   "category": "Armor",
   "quantity": 1
  },
  {
   "slot": "feet",
   "category": "Armor",
   "quantity": 1
  },
  {
   "slot": "hands",
   "category": "Armor",
   "quantity": 1
  }
 ],
 "itemCategories": [
  "Currency",
  "Armor",
  "Weapon",
  "Tool",
  "Consumable"
 ],
 "startingItems": []
}
```

### Shape

Tier fields (probed limits): `displayName` string 0-48 characters; `color` six-digit hex; `description` 1-2000 characters; `rarityGuidance` 1-2000 characters; `generationAllowed` boolean; `valueRange` `{ min, max }` in world currency; `bonusPolicy.initialMaximumPicks` optional number. [validator 2026-12-23]

Validator answers (2026-12-08, prod/beta/alpha, draft and publish): `itemSettings` without `tiers` is an `item-tier` error "Item tiers must be an object."; `"tiers": {}` is an `item-tier` error "Configure between 1 and 10 item tiers."; no `itemSettings` at all is two `game-state.schema.invalid-value` errors on `$.itemSettings`. An item whose `tier` is not configured is only a warning (`item-tier`: "This tier is not configured. The item is treated as unclassified until the tier is restored."). Adding a category (`"Relic"`) and a slot (`{ "slot": "ring", "category": "Armor", "quantity": 2 }`) validated. `itemValueVariation`, `lootValueMultiplier` and `lootValueVariability` are retired and draw `game-state.schema.unknown-field`. [validator 2026-12-08]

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

Not validated as one block. The pieces validated: the blank-world value, and `startingItems` with an authored coin item on the starter world (draft and publish, three branches, 2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38, 2026-12-08/09. [tested prod v38 2026-12-08] [retest due]

- `startingItems` listed in a story start arrived equipped (gloves went into the Hands slot); inventory offered Equip and Unequip. An equipped item's skill bonus showed in the skill level; unequipping removed it (athletics 7 to 2) and re-equipping restored it. [tested prod v38 2026-12-09] [retest due]
- `imageGenerationEnabled: false`: an item the story made had no image. `tierGenerationEnabled: false`: a story-made item had no tier; its record held only name, category, bonuses and description. [tested prod v38 2026-12-09] [retest due]
- A coin item in category `Currency` showed in a Currencies section; a purchase narrated in the story took 2 of them. No separate money counter appeared: the item is the money. [tested prod v38 2026-12-09] [retest due]
- Earlier shop tests (Oct 2026, trigger-run shops) used the same pattern. [tested 2026-10] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the inventory's Currencies section showed the currency item's name ("Gull Mark x10"), not `currencyName` "mark". A custom `neck` slot for a custom Trinket category showed in a "Trinkets" group. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `generationAllowed: false` on a tier is valid. [validator 2026-12-09]

Not tested yet: where `currencyName` shows (not in the inventory), `valueRange` and `generationAllowed` on AI-made items, `bonusPolicy.initialMaximumPicks`, and world-level `startingItems` in the creator. [not yet tested]

### Pitfalls

- **No `tiers`** fails validation. A world rebuilt from an older download lacks the migrated tiers; copy in the four default tiers. [validator 2026-12-23]
- **Empty `currencyName`** validates but earlier bugs gave blank new items and placeholder descriptions (Prod Nov 13, Alpha Nov 13). Keep it filled. [validator 2026-12-23]
- **An item's `category` or `slot`** must match these lists exactly. [tested prod v38 2026-12-09] [retest due]
- **Unknown tier on an item** only warns and the item becomes "unclassified"; fix the key. [tested prod v38 2026-12-09] [retest due]
- **Retired fields** (`itemValueVariation` and the two loot fields) are warnings only. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same defaults, required fields and validator answers on prod, beta and alpha (2026-12-08, no differences). Some item notes reached alpha first (per-tier art and location-based tier and value on Nov 30; reward caps Nov 13); prod and beta have matching notes. Unknown-tier-is-a-warning: Beta Nov 30, Prod Dec 2, Alpha Nov 20 (items keep bonuses and value). [validator 2026-12-08]

Evidence:
- Blank-world `itemSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/itemSettings.json`).
- `POST /validate` probes Dec 8, 2026: missing tiers, empty tiers, unknown item tier, category and slot additions, `startingItems` (wiki items, item-tiers).
- Field survey, 2 real worlds per branch.
- Patch notes: Prod Nov 13, Prod Dec 2, Beta Nov 30, Alpha Nov 13, Nov 20, Nov 30.
- Live play, private production test world, v38, Dec 8, 2026/09 rounds 1-2: equipped starting items, image and tier generation off, Currency item spent.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 1-2, probe P11.
