---
id: component/ItemDefinition
kind: component
title: "ItemDefinition"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# ItemDefinition

## What it is

An item definition is an authored item type: a weapon, armor piece, tool, consumable or currency, with bonuses that apply when it is equipped. The AI can also invent items during play; authored ones are the ones you can hand out through traits, story starts, skills and triggers.

## Where it lives

- Entity with an `ItemDefinition` component plus `Template` (world definition). 406 surveyed. Same on all branches.
- Settings in `initialGameState.itemSettings` (categories, slots, tiers, currency, `startingItems`).
- Referenced by id from `Trait.startingItems`, `StoryStart.startingItems`, `Skill.startingItems`, `itemSettings.startingItems`; trigger condition `player-item`; effects `item-add`, `item-remove`.

## Shape

Required (empty-record probe): `name` (string; 180 at draft, 120 at publish), `category` (string; must equal an `itemSettings.itemCategories` entry exactly), `description` (string; over 4,000 fails at publish only), `bonuses` (array, `[]` allowed).

Optional (validated with no warning): `tier` (a key of `itemSettings.tiers`), `slot` (a slot in `itemSettings.itemSlots`), `imageUrl`, `mediaContent` (4,000 at publish). `value`, `price`, `quantity`, `rarity`, `equippable`, `refinable`, `refinement` are unknown-field warnings; there is no price field, value comes from the tier's value range.

`bonuses[]` entries: `{ "type": "resource" | "stat" | "attribute" | "skill", "variable": <name or id>, "value": number, "pickCount"?: number }`. `stat` variables in the blank world: `armor`, `damage`. Wrong `variable` is a warning. The validator does not cap how many bonuses or how large.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"item0001": {
  "id": "item0001",
  "components": {
    "ItemDefinition": {
      "name": "Gutting Knife",
      "category": "Weapon",
      "description": "A short, sharp fishing knife.",
      "bonuses": []
    },
    "Template": {}
  }
}
```

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026, rounds 1 and 2):
- Items in the story start's `startingItems` arrived equipped (gloves in the Hands slot); the inventory offered Equip and Unequip.
- An equipped item's skill bonus showed in the skill level ("Level modifiers +5 from Climbing Gloves"); the check listed only the skill ("Athletics +6"). Unequipped, the bonus was gone (athletics 7 to 2, next check "+2"); re-equipped it was back to 7.
- A Currency-category item was spent in a story purchase.
- With `imageGenerationEnabled` and `tierGenerationEnabled` off, a story-made item had no image and no tier.

Oct 2026 live tests of trigger-run shops; field notes (v37): the narrator can hand items over itself and shops charged twice when a shop trigger and the engine's item update both read the same purchase; guard items and traits separately.

- Tested (v38, prod, round 6, Dec 9, 2026): a Tide Charm with `bonuses` persuasion +2 (`pickCount` 3) and charisma +1 showed "persuasion +2" and "Charisma +1" on its card, rarity "Special", slot "Trinket · Neck"; no x3 was visible. Equipping it raised charisma 8 to 9.
- Tested (v38, prod, round 6, Dec 9, 2026): `mediaContent` did not show on the item card; it was only in the game state.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `pickCount` must be a positive whole number: 0, -1 and 1.5 are `item-tier` errors ("Bonus pick counts must be positive safe whole numbers."), "2" a schema error.

Not tested yet: what `pickCount` changes (nothing visible in round 6), tier `bonusPolicy` limits (not enforced by the validator), `target: allPlayers` effects.

## Pitfalls

- `category` is case-sensitive: `"weapon"` -> `game-state.invariant.invalid-choice`. A slot must match the item's category (a Weapon with `slot: "head"` warns).
- An unknown `tier` is a warning (`item-tier`: "This tier is not configured. The item is treated as unclassified until the tier is restored."), not an error (Prod Dec 2). `itemSettings.tiers` is required; without it error `item-tier`.
- Missing item ids in `startingItems` and triggers are `invalid-reference` warnings; use ids, not names.
- Keep `currencyName` filled in (blank items bug, Prod Nov 13).
- The item catalog as a whole is limited to 350,000 characters.

## Branch notes

- Same on prod, beta, alpha for every probe. Prod/beta/alpha notes on item tiers, art and generated items are in the items article (Prod Oct 19 to Dec 5; Beta Apr 24, Nov 30; Alpha Oct 14 to Dec 3, 2026).

## Related

[`Trait` record](trait.md), [`StoryStart` record](story-start.md), [`Skill` record](skill.md), [`Template` record](template.md), [`item-add` effect](../effects/item-add.md), [`item-remove` effect](../effects/item-remove.md), [`player-item` condition](../conditions/player-item.md), [`itemSettings` setting](../settings/item-settings.md), [Items: definitions, settings, shops and rewards](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html), [Item tiers are required](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/item-tiers.html)

## Evidence

- Validator: empty ItemDefinition, optional-field, bonus, category, slot and tier probes, Dec 8, 2026, all branches; survey 406 items.
- Live play: private production test world, engine v38, Dec 8-9, 2026; Oct 2026 shop tests.
- Field notes.
- Patch notes via the items article.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 2: pickCount not visible, mediaContent not displayed, Trinket/Neck slot.
