---
title: "Items: definitions, settings, shops and rewards"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-25
evidence:
  - "POST /validate on alpha (v39, compatibility revision 28), draft and publish, 2026-12-21: the starter item in the component layout and in the old layout, each optional item component full and empty, wrong slots; official alpha agent guide, fetched the same day"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 21, 2026)"
  - "Official draft validator, empty ItemDefinition component on a blank world, each branch, fetched 2026-12-08"
  - "POST /validate probes on the starter world, prod, beta and alpha, 2026-12-08: optional item fields, bonuses, categories, slots, tiers, starting items, item conditions and effects, rewards, length limits (draft, and publish where stated)"
  - "Blank-world snapshot for each branch: itemSettings and aiInstructions, 2026-12-08"
  - "Validator condition and effect lists and bad-link probes (conditions, effects, links examples), each branch, 2026-12-08"
  - "OpenAPI for each branch: x-media-constraints, POST /worlds/{shortId}/images/item; official agent guide, Direct image upload flow"
  - "Field survey of 2 real worlds per branch (406 item records)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Aug 25, Oct 19, Oct 23, Oct 27, Nov 2, Nov 9, Nov 13, Dec 2, Dec 5), Beta (Apr 24, Nov 30), Alpha (Oct 14, Oct 16, Oct 28, Nov 11, Nov 13, Nov 20, Nov 30, Dec 3)"
  - "Live tests of trigger-run shops and item rules on test worlds, Oct 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: starting items arrived equipped and item skill bonuses showed in the skill level; a Currency-category item was spent in a story purchase; with image and tier generation off, a story-made item had neither"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: unequipping the gloves removed their +5 from the skill level and the check; re-equipping restored it"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: pickCount 3 did not change the +2 bonus shown; mediaContent did not show on the item card; a custom neck slot showed under Trinkets; item-remove of 5 with 3 held removed 3; a trigger shop charged once; the Currencies section showed the item name, not currencyName"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the shop and the reward records with the event title in Name.name, draft and publish, 0 errors and 0 warnings; the event with the old title field failed (\"NarrativeEvent requires Name.\"); a skill's StartingItems component with a missing item id drew the invalid-reference warning"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, 2026-12-25 UTC, nothing saved, at draft (the main records also at publish), prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32): items in the prod layout and in the component layout, each item component full and empty, wrong slots, name, description and mediaContent lengths; official agent guides of all three branches, fetched the same day"
summary: "What an ItemDefinition record holds, the itemSettings defaults, how traits and story starts hand out items, and the trigger conditions and effects that make shops and item rewards."
---
Items in a Voyage world come from two places: the item records you author (`ItemDefinition`), and items the AI makes up during play. This guide covers the record, the world-wide `itemSettings`, how items reach a character, the trigger pieces that check, give and take items, and what the patch notes say about item art and AI-generated items.

Tiers have their own page: [Item tiers are required](item-tiers.md). This guide only notes what changed since.

Unless a section says otherwise, every probe below gave the same result on prod, beta and alpha.

> **Warning** Item fields moved into shared components on alpha on December 21, 2026 (compatibility revision 28), and beta (revision 30) now uses the same layout. The field tables and JSON on this page show the layout prod uses. For beta and alpha, read [On beta and alpha: item fields are components](#on-beta-and-alpha-item-fields-are-components) first.

## The ItemDefinition record

`ItemDefinition` replaced the old `itemTypes` list. It is a world definition, so keep `"Template": {}` on it, like the starter world does. See [ItemDefinition](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/ItemDefinition.html) for the reference page.

### Required fields

The validator reports these four fields as missing on an empty `ItemDefinition`:

| Field | Type | Notes |
| --- | --- | --- |
| `name` | string | 180 characters at draft, 120 at publish (`game-state.limit.item-name`) |
| `category` | string | Must match an entry in `itemSettings.itemCategories` exactly |
| `description` | string | Over 4,000 characters fails at publish only (`game-state.limit.item-description`) |
| `bonuses` | array | Use `[]` for no bonuses |

### Optional fields

These validated with no warning when added to the starter world's item:

| Field | Shape | Notes |
| --- | --- | --- |
| `tier` | string | A key from `itemSettings.tiers`, such as `mundane` |
| `slot` | string | A slot name from `itemSettings.itemSlots`, such as `head` |
| `imageUrl` | string | The item's art. A made-up `uploads/...` path drew no warning, so the validator does not check the image exists |
| `mediaContent` | string | Text the item carries, such as a book's text. Over 4,000 characters fails at publish only (`game-state.limit.item-media-content`). In round 6 play it did not show on the item card; it was only in the game state. |

The 4,000-character limits on descriptions and Media Content match the notes ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). In our probes both passed draft at 4,001 characters and failed only at publish.

These field names drew `game-state.schema.unknown-field` ("Unknown field '…' is not defined by the current GameState schema and may have no effect"): `value`, `price`, `quantity`, `rarity`, `equippable`, `refinable`, `refinement`. The record has no price or value field. An item's value comes from its tier's value range (see [Item tiers](item-tiers.md)).

Survey: in 2 real worlds per branch, all 406 items carried `name`, `category`, `description` and `bonuses`, 404 carried `tier`, and 355 carried `slot`.

### On beta and alpha: item fields are components

Alpha (since compatibility revision 28) and beta (seen at revision 30 on December 24, 2026) keep only `category` and `tier` on `ItemDefinition`. The other fields sit in components on the same entity ([Alpha, December 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-cf4b8226797d); both agent guides list the same components):

| Prod field | Beta and alpha component and field | On beta and alpha |
| --- | --- | --- |
| `ItemDefinition.name` | `Name.name` | Required |
| `ItemDefinition.description` | `Description.text` | Required |
| `ItemDefinition.category` | `ItemDefinition.category` | Required, not moved |
| `ItemDefinition.tier` | `ItemDefinition.tier` | Optional, not moved |
| `ItemDefinition.bonuses` | `ItemBonuses.bonuses` | Optional. Leave the component out for no bonuses |
| `ItemDefinition.slot` | `Equipment.slot` | Optional |
| `ItemDefinition.imageUrl` | `Image.url` | Optional |
| `ItemDefinition.mediaContent` | `ItemImage.mediaContent` | Optional |

This item validated on beta and alpha at draft and publish with no errors or warnings (December 25, 2026). It fails on prod, which still needs the name and description inside `ItemDefinition`:

```json
{
  "itemhelm": { "id": "itemhelm", "components": {
    "ItemDefinition": { "category": "Armor", "tier": "mundane" },
    "Name": { "name": "Diver's Helm" },
    "Description": { "text": "A dented copper helm." },
    "ItemBonuses": { "bonuses": [ { "type": "skill", "variable": "athletics", "value": 1 } ] },
    "Equipment": { "slot": "head" },
    "Template": {}
  } }
}
```

What the beta and alpha validators said on December 25, 2026:

- **An item in the prod layout validates with only warnings.** Its `name`, `description` and `bonuses` draw `game-state.schema.unknown-field`. An item with no `Name` or `Description` draws no message at all. On December 21 alpha (revision 28) still refused both ("ItemDefinition requires Name.").
- **Old optional fields only warn.** With `Name` and `Description` in place, `slot`, `imageUrl`, `mediaContent` and `bonuses` left on `ItemDefinition` drew `game-state.schema.unknown-field` ("may have no effect") and the item still validated. Check for these warnings, or an item can lose its slot, picture or bonuses without an error.
- An empty `ItemBonuses` or `Image` component failed. An empty `Equipment` or `ItemImage` validated.
- Wrong slots gave the same two warnings as before, now at `Equipment.slot`.

The notes say existing worlds and saves are converted automatically. We have not tested the conversion. Tools and files that write items in the old layout need the change before they send items to beta or alpha.

### Bonuses

Each entry in `bonuses` has this shape, from the validator's message:

```json
{ "type": "skill", "variable": "athletics", "value": 1, "pickCount": 1 }
```

`type` is one of `resource`, `stat`, `attribute` or `skill`. Any other type is an error. `pickCount` is optional. The validator accepts it, but no source we have explains what it does, and none of the 218 bonuses in the surveyed worlds sets it. A round 6 probe found it must be a positive whole number (0, -1 and 1.5 are `item-tier` errors). In round 6 play, a +2 persuasion bonus with `pickCount` 3 showed as +2 on the item card, so what it changes is still open.

`variable` must name something the world defines. A wrong name is only a warning, and the warning lists what is allowed. In the blank world:

| `type` | Allowed `variable` values in the blank world | Warning code for a wrong name |
| --- | --- | --- |
| `stat` | `armor`, `damage` | `game-state.invariant.invalid-choice` |
| `attribute` | `strength`, `dexterity`, `constitution`, `intelligence`, `wisdom`, `charisma` (from `attributeSettings.attributeNames`) | `game-state.invariant.invalid-choice` |
| `skill` | the world's `Skill` record ids (`acrobatics`, `athletics`, …) | `game-state.invariant.invalid-reference` |
| `resource` | the world's `Resource` record ids (`health`) | `game-state.invariant.invalid-reference` |

The validator does not limit how many bonuses an item has or how big they are. A bonus of 500, a negative bonus, and five bonuses on a `mundane` item all validated at draft and publish with no warning, even though the default `mundane` tier allows 1 bonus pick (`bonusPolicy.initialMaximumPicks`). The tier bonus limits are a Studio and generation setting ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)), and the validator does not check them.

The notes treat bonuses as equipment bonuses. Equipment with skill bonuses no longer raises the XP needed to train that skill ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)), and removing a whole stack of an equipped item removes its bonuses ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). In a December 2026 prod test, items in the story start's `startingItems` arrived equipped (gloves in the Hands slot), and the inventory offered Equip and Unequip. An equipped item's skill bonus showed as part of the skill level ("Level modifiers +5 from Climbing Gloves"), and the check listed only the skill ("Athletics +6"), never the item. Unequipped, the bonus is gone: taking the gloves off dropped athletics from level 7 to 2, the "Level modifiers" line disappeared, and the next check read "Athletics +2". Putting them back on restored +7.

### Categories and slots

- `category` is case-sensitive. `"weapon"` drew `game-state.invariant.invalid-choice`: "Invalid category "weapon" … Allowed IDs: Armor, Consumable, Currency, Tool, Weapon." An unknown category is a warning at publish too, not an error.
- `slot` must be a slot name. `"tail"` drew `invalid-choice` with "Allowed IDs: body, feet, hands, head, legs".
- The slot's category must match the item's. A `Weapon` with `slot: "head"` drew: "Slot "head" is for category "Armor", but item category is "Weapon"." Also only a warning.

In round 6 play, a custom `neck` slot for a custom `Trinket` category showed in the equipment panel under a "Trinkets" group, the item card read "Trinket · Neck", and equipping the item there applied its attribute bonus.

Studio once lost slot details when you changed a slot's category. The notes say this was fixed ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)).

## itemSettings

`initialGameState.itemSettings` holds the world-wide item setup. See [itemSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/itemSettings.html). A blank world has the same values on all three branches:

| Field | Blank-world value | Notes |
| --- | --- | --- |
| `currencyName` | `"mark"` | An empty string validated with no warning |
| `itemCategories` | `["Currency", "Armor", "Weapon", "Tool", "Consumable"]` | Adding a category (for example `"Relic"`) validated |
| `itemSlots` | five entries, `head`, `body`, `legs`, `feet`, `hands`, each `{ "slot": …, "category": "Armor", "quantity": 1 }` | Adding `{ "slot": "ring", "category": "Armor", "quantity": 2 }` validated |
| `startingItems` | `[]` | Items for every new character, as `{ "item": id, "quantity": number }` |
| `imageGenerationEnabled` | `true` | With it off, an item the story made had no image (December 2026 prod test) |
| `tierGenerationEnabled` | `true` | With it off, an item the story made had no tier; its record held only name, category, bonuses and description (December 2026 prod test) |
| `tiers` | four tiers: `mundane`, `artisan`, `special`, `legendary` | Required. Without it: error `item-tier` "Item tiers must be an object." See [Item tiers](item-tiers.md) |

An unknown field in `itemSettings`, including the retired `itemValueVariation`, draws `game-state.schema.unknown-field`.

Keep `currencyName` filled in. The notes fixed a bug where new items arrived blank in worlds with item tiers but no currency name ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). On alpha, it caused placeholder descriptions ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)).

The item catalog as a whole is limited to 350,000 characters ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). See [Limits](limits.md).

### Tiers: what changed

An item whose `tier` names a tier the world does not define is now a warning, not a blocker. On all three branches, `"tier": "zzbogus"` validated at draft and publish with one warning, code `item-tier`: "This tier is not configured. The item is treated as unclassified until the tier is restored." The notes match: unknown tiers no longer block publishing or starting a game ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)), creators get a warning instead ([Beta, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614)), and items keep their bonuses and value ([Alpha, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615)).

An item with no `tier` field at all drew no warning. The starter world's knife has no tier and validates clean.

## How items reach a character

These fields hand out items. Each takes a list of `{ "item": "<item id>", "quantity": number }`:

| Where | Field |
| --- | --- |
| Every new character | `itemSettings.startingItems` |
| A trait | The trait's `StartingItems.items` component |
| A story start | The start's `StartingItems.items` component |
| A skill | The skill's optional `StartingItems.items` component (since 2.67; it was `Skill.startingItems`, an empty list on each blank-world skill) |

A missing item id in any of these is only a warning (`game-state.invariant.invalid-reference`), and the world still passes publish; on December 15, 2026 a skill's `StartingItems` gave the same warning on all three branches. The warning lists the allowed ids, for example "Allowed IDs: Gutting Knife (item0001)". Check your ids yourself. Traits and story starts moved their lists to `StartingItems` on production on December 22, 2026 ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)); a `startingItems` list left inside `Trait` or `StoryStart` now draws an unknown-field warning and may have no effect. A quantity of 0, -1 or 1.5 also validated on December 23, so check quantities too.

The notes say characters joining an already-started game get the world-defined inventory from all of these: general, trait, story-start and skill items ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). New characters created after a world update get the updated items ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)).

Traits, story starts and their links are covered in [Character creation](character-creation.md).

In the survey, 313 trait `startingItems` entries and 79 trigger conditions and 45 trigger effects named an item.

## Trigger pieces

Triggers can check, give and take items since October ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953); [Prod, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1563268275587121212)). Use the item's record id, not its name.

| Piece | Shape (from the validator) |
| --- | --- |
| [`player-item`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-player-item) condition | `{ "type": "player-item", "item": id, "operator": …, "value": number }`; `operator` is `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual` or `lessThanOrEqual`; `value` is the quantity |
| [`item-add`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-item-add) effect | `{ "type": "item-add", "item": id }`, optional `quantity`, optional `target` |
| [`item-remove`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-item-remove) effect | `{ "type": "item-remove", "item": id }`, optional `quantity`, optional `target` |

What the probes showed:

- `quantity` of `1`, or no `quantity`, validated. `0`, `-3` and `1.5` were errors (`game-state.schema.invalid-value`).
- In round 6 play, `item-remove` with a `quantity` of 5 when the player held 3 removed all 3 (card "-3"), with no error. The narration kept mentioning the items. `player-item` matched by id: `equals` 0, `greaterThanOrEqual` 1 and an exact count all worked.
- `target` accepts `allPlayers` and `satisfyingPlayers`. Both validated. Their effect with more than one player is untested here. The NPC side of the same idea, `satisfyingNPCs`, is in [Trigger recipe 11](trigger-recipes.md#11-act-only-on-the-npcs-that-matched).
- An item that does not exist, in a condition or an effect, is only a warning at draft and publish: "triggerDefinitions.<id> references missing items "zzZZ9999"." Writing the item's name instead of its id gets the same warning.
- There is no `item-tier` effect and no `player-item` effect. Neither is in the validator's effect list, and an `item-tier` effect was an error.
- `QuestTrigger` effects accept `item-add` and `item-remove` too.

### Example: a shop

The notes say the official trigger guide includes a Shop purchase example ([Prod, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1563268275587121212)). The agent guide this wiki stores has no such example, so this one is our own.

It defines a coin item and two goods, gives each new character 20 coins, and adds two triggers: one sells a lantern for 10 coins, the other answers when the player cannot pay. Build it on the [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/build.html#starter), which holds `npc00001` (Mara Venn).

```json
{
  "itemcoin": { "id": "itemcoin", "components": { "ItemDefinition": {
    "name": "Gull Mark", "category": "Currency",
    "description": "A stamped copper coin of Gullhaven.", "bonuses": [], "tier": "mundane"
  }, "Template": {} } },
  "itemlant": { "id": "itemlant", "components": { "ItemDefinition": {
    "name": "Storm Lantern", "category": "Tool",
    "description": "A brass lantern that stays lit in the wind.", "bonuses": [], "tier": "mundane"
  }, "Template": {} } },
  "itemhelm": { "id": "itemhelm", "components": { "ItemDefinition": {
    "name": "Diver's Helm", "category": "Armor",
    "description": "A dented copper helm for harbor divers.",
    "bonuses": [
      { "type": "skill", "variable": "athletics", "value": 1 },
      { "type": "attribute", "variable": "constitution", "value": 1 },
      { "type": "resource", "variable": "health", "value": 5 }
    ],
    "tier": "artisan", "slot": "head"
  }, "Template": {} } },
  "trigshop": { "id": "trigshop", "components": { "TriggerDefinition": {
    "recurring": true,
    "conditions": [
      { "type": "action", "query": "The player buys a storm lantern from Mara Venn." },
      { "type": "player-item", "item": "itemcoin", "operator": "greaterThanOrEqual", "value": 10 }
    ],
    "effects": [
      { "type": "item-remove", "item": "itemcoin", "quantity": 10 },
      { "type": "item-add", "item": "itemlant", "quantity": 1 },
      { "type": "story", "instruction": "Mara takes ten Gull Marks and hands over a storm lantern." }
    ]
  }, "Name": { "name": "Buy a storm lantern" }, "Template": {} } },
  "trigshp2": { "id": "trigshp2", "components": { "TriggerDefinition": {
    "recurring": true,
    "conditions": [
      { "type": "action", "query": "The player tries to buy a storm lantern from Mara Venn." },
      { "type": "player-item", "item": "itemcoin", "operator": "lessThan", "value": 10 }
    ],
    "effects": [
      { "type": "story", "instruction": "Mara shakes her head: a storm lantern costs ten Gull Marks." }
    ]
  }, "Name": { "name": "Lantern: not enough marks" }, "Template": {} } }
}
```

with this in `itemSettings`:

```json
"startingItems": [ { "item": "itemcoin", "quantity": 20 } ]
```

This document validated with no errors or warnings at the draft and publish stages on prod, beta and alpha (last on December 15, 2026). Alpha and beta have since moved the item fields, so convert the three items [as shown above](#on-beta-and-alpha-item-fields-are-components) before you use it there. That shows the records are well formed. It does not show how the shop plays.

Why it is built this way:

- `recurring: true` lets the player buy more than once.
- The `action` condition puts both triggers in the planning phase, so the story note reaches the narrator on the same turn. See [Trigger phases](trigger-phases.md).
- The coin is an authored item with category `Currency`, so `player-item` can count it. In a December 2026 prod test, such an item showed in a Currencies section of the inventory, and a purchase in the story ("I buy a loaf … for 2 Gull Marks") took 2 of them and added the loaf. No separate money counter appeared, so the item is the money. A round 6 test agreed: the Currencies section showed the item's name and count, not `currencyName`.

What our live tests in October showed for shops run by triggers and scripts:

- **Purchases could apply twice.** Voyage's own item updates also settle a purchase the story describes, so a trigger-run purchase was doubled. Our fix was to store the target state (coins and each item's count), correct to it after the story, and check again the next turn. Later notes say duplicates are rarer, including pickups a world trigger already handled ([Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915); [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). In a round 6 prod retest (December 2026), a trigger-run purchase took 2 coins and added the item once, with no double charge.
- **Shop scripts placed last were skipped on busy turns.** The shared planning-phase time ran out first. Put player-facing scripts at the front of the trigger list. See [Trigger scripts](trigger-scripts.md#time-budgets-errors-and-skipped-scripts).
- **In a script, `check({ type: "player-item", item })` can return a map per character instead of a number.** Turn it into a number before you compare it, or an "enough coins?" test silently passes.
- In v38, a script cannot name an item a full-document upload adds under a generated id. Use a typed trigger, as in [Trigger recipe 10](trigger-recipes.md#10-add-new-v38-records-through-typed-triggers).

A trigger applies at most 10 effects in a turn and holds at most 5 conditions. See [Limits](limits.md).

### Example: quest and event rewards

`onCompleteEffects` on a `Quest` or a `NarrativeEvent` accept `item-add` and `item-remove`. The notes announced this together with the trigger pieces ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953)). These records, added to the three items above on the starter world, validated with no errors or warnings at draft and publish on prod, beta and alpha on December 15, 2026. Since Voyage 2.67 the event's title sits in `Name.name` ([Narrative events](narrative-events.md#the-narrativeevent-record)):

```json
{
  "ques0001": { "id": "ques0001", "components": { "Quest": {
    "questSource": "npc00001", "questLocation": "loc00001",
    "creationTick": 0, "detailType": "basic", "status": "available",
    "mainObjective": "Bring Mara new nets.",
    "completionCondition": { "type": "story", "query": "The player gives Mara Venn the new nets." },
    "onCompleteEffects": [
      { "type": "item-add", "item": "itemlant", "quantity": 1 },
      { "type": "item-add", "item": "itemcoin", "quantity": 25 }
    ]
  }, "Name": { "name": "Fresh Nets" }, "Template": {} } },
  "nevt0001": { "id": "nevt0001", "components": { "NarrativeEvent": {
    "beats": "Stalls go up along the docks; Mara runs a ring-toss for prizes.",
    "status": "inactive", "turnsActive": 0, "targetTurns": 4,
    "onCompleteEffects": [
      { "type": "item-add", "item": "itemhelm", "quantity": 1 },
      { "type": "item-remove", "item": "itemcoin", "quantity": 5 }
    ]
  }, "Name": { "name": "The Harbor Fair" }, "Template": {} } },
  "qtrg0001": { "id": "qtrg0001", "components": { "QuestTrigger": {
    "recurring": false,
    "conditions": [
      { "type": "quest-status", "questId": "ques0001", "operator": "equals", "value": "accepted" },
      { "type": "story", "query": "The player gives Mara Venn the new nets." }
    ],
    "effects": [
      { "type": "item-add", "item": "itemcoin", "quantity": 25 },
      { "type": "quest-complete", "questId": "ques0001" }
    ]
  }, "Name": { "name": "Nets delivered" }, "Template": {} } }
}
```

The quest trigger is shown only to prove that `QuestTrigger` effects take items as well. In a real world, give a reward in one place: here the quest's `onCompleteEffects` and the quest trigger would each add 25 coins. Quest records and their triggers are covered in [Quests and story arcs](quests-and-arcs.md).

## Item art

The notes added item artwork in August ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)). The Creator API can upload it ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)) and generate it ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).

**Upload your own.** The upload target is `ITEM_IMAGE`. From the OpenAPI `x-media-constraints` (all three branches): at least 600 × 600 pixels, 1000 × 1000 recommended, no maximum size or aspect rule, at most 5 MiB, PNG, JPEG or WebP. The same minimum and recommendation were announced in [Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803). The official agent guide's flow:

1. [`POST /uploads`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-uploads) with `target`, `width`, `height` and `mimeType`.
2. PUT the bytes to the returned `directUploadUrl` before it expires.
3. [`POST /worlds/{shortId}/uploads/{uploadId}/moderate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-uploads-uploadid-moderate) with `{ "target": "ITEM_IMAGE" }`.
4. Put the returned `data.imageUrl` in the item's `ItemDefinition.imageUrl` and save the world with the current `ETag`.

Uploading your own image uses no Usage. Daily caps, approval and short links are covered in [Images, uploads and approval](images-uploads.md). Sizes for every target are on [Image sizes](https://dsar-voyage.github.io/Backup-wiki-Voyage/images.html).

**Generate.** [`POST /worlds/{shortId}/images/item`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-item) needs `itemName` and an `Idempotency-Key` header. It can also take `itemCategory`, `itemDescription`, `itemSlot`, `mediaContent` and `imagePrompt`, plus the shared image fields `excludedUrls`, `imageModelSource` and `imagePromptConfiguration`. It uses the Usage of a paid Voyage plan; without one it returns 403. The agent guide says image responses do not edit the world: you place the returned link yourself.

**Per-tier art (untested).** The notes say creators can direct item artwork by tier with a custom item image prompt ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)), set as `items` in the world's image prompt settings ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). The blank world has no image prompt field, and the notes do not name the world field. In the API, the image request's `imagePromptConfiguration` object has an `items` string next to `areas`, `locations`, `npcs` and `regions`. We have not tested either.

## Items the AI makes

During play the AI can create items that are not in your catalog. Settings and notes that shape them:

- **`aiInstructions.ItemGenerationAndUsage`** is `{ "custom": "" }` in a blank world. A custom text validated; its size limits are in [AI task instructions](ai-instructions.md#the-17-ai-tasks). Separate guidance for how items are found and how they are used arrived in [Beta, April 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1497374721711276092). See [aiInstructions](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/aiInstructions.html).
- **`aiInstructions.generateStory.items`** holds the narrator's default item rule: "Use established item facts. A tier alone does not confer powers, bonuses or action success. Do not invent missing values. Keep completed gains, losses and refinements consistent with the action results."
- **Tiers.** Each tier has `generationAllowed`, a `valueRange` and a `bonusPolicy`; see [Item tiers](item-tiers.md). The default tier descriptions say new equippable items may have up to 1 to 4 bonus picks by tier, and that non-equippable items get no equipment bonuses.
- **Place.** New items take their tier and value from the current location ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). On alpha they can use your region and location descriptions ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)).
- **Reward caps.** AI-given items, stats and rewards stay within the world's scale, and a reduced reward is marked "(capped)" ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). On alpha, creator-authored rewards, natural progression, existing gear, Creative Mode and the DM's own requests are exempt ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)), and the limits follow the world's prices and starting money ([Alpha, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615)). A later fix stopped "(capped)" from showing up in the story and from shrinking ordinary buffs ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)).
- **Slots.** AI item creation rejects a slot that does not fit the item's category and returns the valid slots instead ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).

What we saw in live tests: the narrator quoted prices it found in lore, but did not follow equipment prices written only in `ItemGenerationAndUsage`. Rules given only to the narrator did not stop players from taking goods without paying. The same rule in `ItemGenerationAndUsage` did. Put shop and price rules for AI-made items in `ItemGenerationAndUsage`, and put prices you want quoted in lore.

## Branch differences

Alpha (since December 21, 2026) and beta store item fields in [shared components](#on-beta-and-alpha-item-fields-are-components); prod does not. Before that, on 2026-12-08, prod, beta and alpha gave the same answers to every probe on this page: the same `itemSettings` defaults, required fields, warnings, limits and trigger shapes. Some notes reached alpha first (per-tier art and location-based tier and value on November 30; reward-cap details on November 13). Prod and beta have since posted matching notes.

## Summary

- `ItemDefinition` needs `name`, `category`, `description` and `bonuses`. `tier`, `slot`, `imageUrl` and `mediaContent` are optional. `value`, `price`, `quantity`, `rarity` and `refinable` are unknown fields.
- On beta and alpha, `Name`, `Description`, `ItemBonuses`, `Equipment`, `Image` and `ItemImage` components hold everything but `category` and `tier`.
- Bonuses are `{ type, variable, value, pickCount? }` with type `resource`, `stat`, `attribute` or `skill`. A wrong variable, category or slot is only a warning, and the validator does not enforce tier bonus limits.
- `itemSettings` holds `currencyName`, `itemCategories`, `itemSlots`, `startingItems`, `imageGenerationEnabled`, `tierGenerationEnabled` and the required `tiers`. An unknown tier on an item is now a warning (`item-tier`), not a blocker.
- Items reach characters through `itemSettings.startingItems` and the `StartingItems` component of traits, story starts and skills. A bad id there is only a warning.
- Triggers use the `player-item` condition and the `item-add` / `item-remove` effects (whole-number `quantity` of at least 1, optional `target`). Quest and narrative-event `onCompleteEffects` and quest triggers accept the same effects.
- A shop is a recurring `action` trigger that checks coins with `player-item`, then removes coins and adds the item. In live tests, watch for double-settled purchases and per-character `check()` results.
- Item art: upload with `ITEM_IMAGE` (600 × 600 minimum, 1000 × 1000 recommended) or generate with `POST /worlds/{shortId}/images/item` on a paid plan.

**Read more:** [Item tiers are required](item-tiers.md), [Trigger recipes](trigger-recipes.md), [Quests and story arcs](quests-and-arcs.md), [Character creation](character-creation.md), [Images, uploads and approval](images-uploads.md), [Trigger phases](trigger-phases.md), [Limits](limits.md), [ItemDefinition](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/ItemDefinition.html), [itemSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/itemSettings.html), [Trigger conditions](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html), [Trigger effects](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html)
