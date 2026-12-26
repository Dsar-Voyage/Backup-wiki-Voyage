---
id: component/ItemDefinition
kind: component
title: "ItemDefinition"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-25
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# ItemDefinition

## What it is

An item definition is an authored item type: a weapon, armor piece, tool, consumable or currency, with bonuses that apply when it is equipped. The AI can also invent items during play; authored ones are the ones you can hand out through traits, story starts, skills and triggers.

## Where it lives

- Entity with an `ItemDefinition` component plus `Template` (world definition). 406 surveyed. **Two layouts:** prod keeps every field inside `ItemDefinition`; beta and alpha keep only `category` and `tier` there.
- Settings in `initialGameState.itemSettings` (categories, slots, tiers, currency, `startingItems`).
- Referenced by id from the [StartingItems](starting-items.md) component of traits, story starts and skills, and from `itemSettings.startingItems`; trigger condition `player-item`; effects `item-add`, `item-remove`.

## Shape

### Prod (revision 24)

Required (empty-record probe): `name` (string; 180 at draft, 120 at publish), `category` (string; must equal an `itemSettings.itemCategories` entry exactly), `description` (string; over 4,000 fails at publish only), `bonuses` (array, `[]` allowed).

Optional (validated with no warning): `tier` (a key of `itemSettings.tiers`), `slot` (a slot in `itemSettings.itemSlots`), `imageUrl`, `mediaContent` (4,000 at publish). `value`, `price`, `quantity`, `rarity`, `equippable`, `refinable`, `refinement` are unknown-field warnings; there is no price field, value comes from the tier's value range.

`bonuses[]` entries: `{ "type": "resource" | "stat" | "attribute" | "skill", "variable": <name or id>, "value": number, "pickCount"?: number }`. `stat` variables in the blank world: `armor`, `damage`. Wrong `variable` is a warning. The validator does not cap how many bonuses or how large.

Example (prod layout; validated at draft and publish on prod, 0 errors, 0 warnings, again on 2026-12-25):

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

### Beta (revision 30) and alpha (revision 32)

| Prod field | Beta and alpha | Required there |
|---|---|---|
| `ItemDefinition.category` | not moved | yes |
| `ItemDefinition.tier` | not moved | no |
| `ItemDefinition.name` | [Name](name.md)`.name` | the guide says yes; the validator does not check |
| `ItemDefinition.description` | [Description](description.md)`.text` | the guide says yes; the validator does not check |
| `ItemDefinition.bonuses` | [ItemBonuses](item-bonuses.md)`.bonuses` | no |
| `ItemDefinition.slot` | [Equipment](equipment.md)`.slot` | no |
| `ItemDefinition.imageUrl` | [Image](image.md)`.url` | no |
| `ItemDefinition.mediaContent` | [ItemImage](item-image.md)`.mediaContent` | no |

The limits did not change: name 120 characters at publish and 180 in a draft; description and `mediaContent` 4,000 at publish and 6,000 in a draft.

Example (validated on beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-25; it fails on prod):

```json
"item0001": {
  "id": "item0001",
  "components": {
    "ItemDefinition": { "category": "Armor", "tier": "mundane" },
    "Name": { "name": "Diver's Helm" },
    "Description": { "text": "A dented copper helm." },
    "ItemBonuses": { "bonuses": [{ "type": "skill", "variable": "athletics", "value": 1 }] },
    "Equipment": { "slot": "head" },
    "ItemImage": { "mediaContent": "A round copper diving helm." },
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

- **An item in the prod layout still validates on beta and alpha, with only unknown-field warnings** (2026-12-25), and a missing `Name` or `Description` draws no message there. Such an item can lose its name, description, slot, bonuses and picture without an error. Treat every unknown-field warning on an item as an error. The beta and alpha layout fails on prod: "Expecting string at ... ItemDefinition ... name but instead got: undefined".
- `category` is case-sensitive: `"weapon"` -> `game-state.invariant.invalid-choice`. A slot must match the item's category (a Weapon with `slot: "head"` warns).
- An unknown `tier` is a warning (`item-tier`: "This tier is not configured. The item is treated as unclassified until the tier is restored."), not an error (Prod Dec 2). `itemSettings.tiers` is required; without it error `item-tier`.
- Missing item ids in `startingItems` and triggers are `invalid-reference` warnings; use ids, not names.
- Keep `currencyName` filled in (blank items bug, Prod Nov 13).
- The item catalog as a whole is limited to 350,000 characters.

## Branch notes

- prod (revision 24): every field inside `ItemDefinition`.
- alpha (since revision 28, December 21, 2026) and beta (seen at revision 30, 2026-12-24): fields in components. Rollout: item-shared-components.
- On December 21 alpha (revision 28) refused the old layout ("ItemDefinition requires Name."); on 2026-12-25 (revision 32) it only warns.
- Until December 2026 every probe gave the same answer on all branches. Prod/beta/alpha notes on item tiers, art and generated items are in the items article (Prod Oct 19 to Dec 5; Beta Apr 24, Nov 30; Alpha Oct 14 to Dec 3, 2026).

## Related

[`Trait` record](trait.md), [`StoryStart` record](story-start.md), [`Skill` record](skill.md), [`Template` record](template.md), [`item-add` effect](../effects/item-add.md), [`item-remove` effect](../effects/item-remove.md), [`player-item` condition](../conditions/player-item.md), [`itemSettings` setting](../settings/item-settings.md), [Items: definitions, settings, shops and rewards](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html), [Item tiers are required](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/item-tiers.html)

## Evidence

- Validator: empty ItemDefinition, optional-field, bonus, category, slot and tier probes, Dec 8, 2026, all branches; survey 406 items.
- Live play: private production test world, engine v38, Dec 8-9, 2026; Oct 2026 shop tests.
- Field notes.
- Patch notes via the items article.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 2: pickCount not visible, mediaContent not displayed, Trinket/Neck slot.
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC. Patch note: [Alpha] December 21st, 2026 (wiki changelog `alpha/changelog.html#r-manual-cf4b8226797d`).
