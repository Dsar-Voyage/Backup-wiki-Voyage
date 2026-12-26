# Record `ItemDefinition` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## ItemDefinition

### What it is

An item definition is an authored item type: a weapon, armor piece, tool, consumable or currency, with bonuses that apply when it is equipped. The AI can also invent items during play; authored ones are the ones you can hand out through traits, story starts, skills and triggers. [official]

### Where it lives

- Entity with an `ItemDefinition` component plus `Template` (world definition). 406 surveyed. **Two layouts:** prod keeps every field inside `ItemDefinition`; beta and alpha keep only `category` and `tier` there. [survey]
- Settings in `initialGameState.itemSettings` (categories, slots, tiers, currency, `startingItems`). [official]
- Referenced by id from the StartingItems component of traits, story starts and skills, and from `itemSettings.startingItems`; trigger condition `player-item`; effects `item-add`, `item-remove`. [official]
### Fields

- <a id="f-record-ItemDefinition-bonuses"></a>`bonuses` (array; required [validator]; seen in 406 surveyed records [survey])
- <a id="f-record-ItemDefinition-category"></a>`category` (string; required [validator]; seen in 406 surveyed records [survey])
- <a id="f-record-ItemDefinition-description"></a>`description` (string; required [validator]; seen in 406 surveyed records [survey])
- <a id="f-record-ItemDefinition-name"></a>`name` (string; required [validator]; seen in 406 surveyed records [survey])
- <a id="f-record-ItemDefinition-slot"></a>`slot` (string; optional; seen in 355 surveyed records [survey])
- <a id="f-record-ItemDefinition-tier"></a>`tier` (string; optional; seen in 404 surveyed records [survey])

Starter example (validated with the starter world) [validator]:

```json
{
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
}
```

### Shape

**Prod (revision 24)**

Required (empty-record probe): `name` (string; 180 at draft, 120 at publish), `category` (string; must equal an `itemSettings.itemCategories` entry exactly), `description` (string; over 4,000 fails at publish only), `bonuses` (array, `[]` allowed). [validator 2026-12-26]

Optional (validated with no warning): `tier` (a key of `itemSettings.tiers`), `slot` (a slot in `itemSettings.itemSlots`), `imageUrl`, `mediaContent` (4,000 at publish). `value`, `price`, `quantity`, `rarity`, `equippable`, `refinable`, `refinement` are unknown-field warnings; there is no price field, value comes from the tier's value range. [validator 2026-12-26]

`bonuses[]` entries: `{ "type": "resource" | "stat" | "attribute" | "skill", "variable": <name or id>, "value": number, "pickCount"?: number }`. `stat` variables in the blank world: `armor`, `damage`. Wrong `variable` is a warning. The validator does not cap how many bonuses or how large. [validator 2026-12-26]

Example (prod layout; validated at draft and publish on prod, 0 errors, 0 warnings, again on 2026-12-25): [validator 2026-12-25]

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

**Beta (revision 30) and alpha (revision 32)**

The limits did not change: name 120 characters at publish and 180 in a draft; description and `mediaContent` 4,000 at publish and 6,000 in a draft. [validator 2026-12-26]

Example (validated on beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-25; it fails on prod): [validator 2026-12-25]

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

### How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026, rounds 1 and 2): [tested prod v38 2026-12-09] [retest due]

- Items in the story start's `startingItems` arrived equipped (gloves in the Hands slot); the inventory offered Equip and Unequip. [tested prod v38 2026-12-09] [retest due]
- An equipped item's skill bonus showed in the skill level ("Level modifiers +5 from Climbing Gloves"); the check listed only the skill ("Athletics +6"). Unequipped, the bonus was gone (athletics 7 to 2, next check "+2"); re-equipped it was back to 7. [tested prod v38 2026-12-09] [retest due]
- A Currency-category item was spent in a story purchase. [tested prod v38 2026-12-09] [retest due]
- With `imageGenerationEnabled` and `tierGenerationEnabled` off, a story-made item had no image and no tier. [tested prod v38 2026-12-09] [retest due]

Oct 2026 live tests of trigger-run shops; field notes (v37): the narrator can hand items over itself and shops charged twice when a shop trigger and the engine's item update both read the same purchase; guard items and traits separately. [tested v37 2026-10] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): a Tide Charm with `bonuses` persuasion +2 (`pickCount` 3) and charisma +1 showed "persuasion +2" and "Charisma +1" on its card, rarity "Special", slot "Trinket · Neck"; no x3 was visible. Equipping it raised charisma 8 to 9. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `mediaContent` did not show on the item card; it was only in the game state. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `pickCount` must be a positive whole number: 0, -1 and 1.5 are `item-tier` errors ("Bonus pick counts must be positive safe whole numbers."), "2" a schema error. [validator 2026-12-09]

Not tested yet: what `pickCount` changes (nothing visible in round 6), tier `bonusPolicy` limits (not enforced by the validator), `target: allPlayers` effects. [not yet tested]

### Pitfalls

- **An item in the prod layout still validates on beta and alpha, with only unknown-field warnings** (2026-12-25), and a missing `Name` or `Description` draws no message there. Such an item can lose its name, description, slot, bonuses and picture without an error. Treat every unknown-field warning on an item as an error. The beta and alpha layout fails on prod: "Expecting string at ... ItemDefinition ... name but instead got: undefined". [validator 2026-12-25]
- `category` is case-sensitive: `"weapon"` -> `game-state.invariant.invalid-choice`. A slot must match the item's category (a Weapon with `slot: "head"` warns). [validator 2026-12-26]
- An unknown `tier` is a warning (`item-tier`: "This tier is not configured. The item is treated as unclassified until the tier is restored."), not an error (Prod Dec 2). `itemSettings.tiers` is required; without it error `item-tier`. [validator 2026-12-26]
- Missing item ids in `startingItems` and triggers are `invalid-reference` warnings; use ids, not names. [validator 2026-12-26]
- Keep `currencyName` filled in (blank items bug, Prod Nov 13). [tested prod]
- The item catalog as a whole is limited to 350,000 characters. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- prod (revision 24): every field inside `ItemDefinition`. [validator 2026-12-26]
- alpha (since revision 28, December 21, 2026) and beta (seen at revision 30, 2026-12-24): fields in components. Rollout: item-shared-components. [validator 2026-12-24]
- On December 21 alpha (revision 28) refused the old layout ("ItemDefinition requires Name."); on 2026-12-25 (revision 32) it only warns. [validator 2026-12-25]
- Until December 2026 every probe gave the same answer on all branches. Prod/beta/alpha notes on item tiers, art and generated items are in the items article (Prod Oct 19 to Dec 5; Beta Apr 24, Nov 30; Alpha Oct 14 to Dec 3, 2026). [validator 2026-12-03]

Evidence:
- Validator: empty ItemDefinition, optional-field, bonus, category, slot and tier probes, Dec 8, 2026, all branches; survey 406 items.
- Live play: private production test world, engine v38, Dec 8-9, 2026; Oct 2026 shop tests.
- Field notes.
- Patch notes via the items article.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 2: pickCount not visible, mediaContent not displayed, Trinket/Neck slot.
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC. Patch note: [Alpha] December 21st, 2026 (wiki changelog `alpha/changelog.html#r-manual-cf4b8226797d`).

Key rule: `category` must match an item category id exactly. In the blank world those are `Armor`, `Consumable`, `Currency`, `Tool` and `Weapon`; lower-case `"weapon"` drew a validator warning. [validator]
