---
title: "Levels, XP, abilities and resources"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "Official blank world for each branch (progressionSettings, combatSettings, aiInstructions.generateLearnedAbilities, the health Resource), fetched 2026-12-08"
  - "Validator probes of empty Ability and Resource components, and the effect and condition shapes from the trigger probes, fetched 2026-12-08"
  - "POST /validate of the starter world with the records, settings and triggers shown here, draft and publish stages, all three branches, 2026-12-08 (nothing saved)"
  - "Field survey of real worlds (Ability, Resource, NPC tier, progressionSettings, combatSettings)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 20 to Dec 5), Beta (Jun 4 to Jul 10), Alpha (May 7 to Dec 1)"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the Resource with its name and description in Name and Description and the trigger examples, draft and publish, 0 errors and 0 warnings; a Resource with the old name field failed (\"Resource requires Name.\"); a Resource without Description validated; Beta patch notes of December 14, 2026 (2.67.0)"
  - "Live play of test worlds, Sep and Nov 2026 (level-up rewards, ability requirements and cooldowns, XP pace, Level Up cards)"
  - "POST /validate gap probes, 2026-12-08, prod, beta and alpha: combatSettings sent as a number on prod (the validator prints its type), 54 guessed setting names in combatSettings on all three branches (only abilityLearningInterval is a real field), abilityLearningInterval values 5, 0, -1 and 1.5 with and without tiers, and player-level effects with a string or object value"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: player-level add 4 and set 25 mid-game each showed one Level Up card listing all levels gained; a skill level-up gave 174 XP to the skill and the character with charXPPerSkillLevel 7; maxAttributeValue 20 capped a set of 40; locationDiscoveryXP 37 gave 37 XP at the opening; known-entity gave no XP"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: skill level-ups gave the character 3,625 and 4,125 XP with charXPPerSkillLevel 500 (174 with 7): setting x new level + 125; trigger-raised skills gave none"
  - "Live play on a private production test world (engine v38), round 3, Dec 9, 2026: abilityLearningInterval 3 gave no learn chance over seven turns without ability points; level 25 needed 10,600 XP"
  - "Live play on a private production test world (engine v38), round 4, Dec 9, 2026: a skill level-up at character level 25 gave 500 x 7 + 125 XP; skills must be learned from a 'New skill unlocked' card, which gave 200 XP; skill XP needed rose from 100 to 140"
  - "Live play on a private production test world (engine v38), round 5, Dec 9, 2026: with abilityLearningInterval 3 and 24 ability points, Learn Abilities showed 1 ready; the learn screen said discoveries are at least 3 turns apart; after one unlock it stayed at 0 ready for 5 turns with no countdown (only one eligible ability existed)"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: player-experience add, subtract (stops at 0) and set; player-level subtract kept max health; trigger-added abilities used their own bonus and ignored a level requirement; maxCharacterLevel 30 capped a set of 99; the level-up pool's traits were offered at 10 and 20, not 30; baseXPFromSkillUpgrade is the fixed part of skill level-up XP; a second resource recharged by its rechargeRate"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), a very high character level cap no longer stops a world from starting; Alpha and Beta (Dec 9, 2026) list the same"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "The settings that shape character growth, the Ability and Resource records, and the trigger effects and conditions that read or change level, XP, skills, attributes, abilities and resources."
---
Character growth in a Voyage world comes from two settings blocks and two record types. [`progressionSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/progressionSettings.html) sets the XP curve and what each level grants. [`combatSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/combatSettings.html) sets combat XP and ability tiers. [`Ability`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Ability.html) and [`Resource`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Resource.html) records define what characters can use and spend. Triggers can read and change all of it.

Both settings blocks sit at the top of `initialGameState`, outside `entities`. All three branches have the same blank-world defaults for everything on this page.

## Level curve and level-up rewards

| `progressionSettings` field | Blank-world default | What the evidence says |
| --- | --- | --- |
| `startingCharacterLevelUpRequirement` | `1000` | XP needed to reach level 2. See the curve below. |
| `extraRequiredXPPerCharacterLevel` | `400` | How much more XP each later level needs than the one before. |
| `maxCharacterLevel` | `100` | The level cap. The official agent guide says AI playtests can start testers at levels 1 to 100 "within the world's level cap". In a round 6 test with it at 30, `player-level` `set` 99 gave level 30. A world with a very high cap could fail to start and stall other games; that is fixed on all three branches ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). The notes do not say how high "very high" is. |
| `abilityPointEveryLevels`, `abilityPointsPerGrant` | `1`, `1` | How often a level grants ability points, and how many. |
| `attributePointEveryLevels`, `attributePointsPerGrant` | `5`, `1` | The same for attribute points. |
| `maxAttributeValue` | `999` | The highest an attribute can go. In a December 2026 prod test with it set to 20, a `player-attribute` `set` of 40 gave 20. It is a separate field from `attributeSettings.maxStartingAttribute` (default 16), the cap on premade characters' starting attributes; see [Character creation](character-creation.md). |
| `traitPickEveryLevels`, `traitPicksPerGrant` | `10`, `1` | How often a level grants trait picks, and how many. |
| `levelUpTraitPool` | `[]` | Trait ids offered at those picks. See below. |
| `milestoneTitles` | 6 titles, see below | `{ "levelGranted", "title" }` pairs. |
| `locationDiscoveryXP` | `10` | XP for discovering a location. In a December 2026 prod test with it set to 37, a new character started with 37 XP (the starting location). Revealing a location with `known-entity` gave none; the first visit came with a story event worth 164 XP. |

The Level Progression editor that sets XP cadence, ability and attribute point awards, trait-pick pools and milestone titles arrived in [Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525247313079959623). Players spend points, pick traits and equip titles from the character panel. Since [Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870), a single Level Up card summarizes the new level, resource increases, ability and attribute points, trait choices and earned titles.

### How the curve works

In a September 2026 test world set to `startingCharacterLevelUpRequirement` 600, `extraRequiredXPPerCharacterLevel` 100 and `abilityPointEveryLevels` 2, reaching level 2 showed the bar as "36 / 700 XP" and granted no ability point. So the bar counts XP within the current level, each level needs `extra` more than the last, and points follow the "every N levels" settings. In that test, level-up grants matched `progressionSettings` exactly.

Applied to the blank-world defaults, the same rule gives the totals below. These are computed, not observed.

| Level | XP for this level | Total XP |
| --- | --- | --- |
| 2 | 1,000 | 1,000 |
| 3 | 1,400 | 2,400 |
| 5 | 2,200 | 6,400 |
| 10 | 4,200 | 23,400 |

### Milestone titles and the trait pool

The blank world's titles are Initiate (level 1), Adept (10), Veteran (20), Expert (30), Master (40) and Legend (50). A custom list with different levels, such as `[{ "levelGranted": 1, "title": "Novice" }, { "levelGranted": 15, "title": "Warden" }]`, validated on all three branches.

In a round 6 prod test, a level jump to the cap showed the titles reached as "4 Milestone Titles Available", each selectable.

`levelUpTraitPool` takes trait ids. `["trat0001"]` validated on the starter world. In the same test, the pool's two traits were offered under "Unlockable Traits" at the level-up picks. With `traitPickEveryLevels` 10 and the cap at 30, picks came at levels 10 and 20 but not at 30. A missing id fails at draft and publish with `game-state.invariant.progression-level-up-trait-missing` ("Level-up trait pool references missing trait ...") and also draws an `invalid-reference` warning that lists the allowed ids. Trait picks also tie into [Character creation](character-creation.md).

## Where XP comes from

### Combat XP by NPC tier

`combatSettings.tierXPRewards` sets the XP for defeating an NPC of each tier ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). Every NPC `tier` value in the field survey (`trivial`, `average`, `strong`, `elite`, `boss`, `mythic`) is one of its keys.

| Tier | Default XP |
| --- | --- |
| `trivial` | 10 |
| `weak` | 50 |
| `average` | 100 |
| `strong` | 150 |
| `elite` | 200 |
| `boss` | 400 |
| `mythic` | 1000 |

All seven keys are required. `"tierXPRewards": { "boss": 600 }` fails with an `invalid-value` error for each missing tier, so copy the whole object when you change one value.

On alpha, combat XP no longer uses the [New Game+](game-modes.md#new-game) multiplier, and every party member receives the amount shown in the defeat message ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). This is not yet in the stored production or beta notes.

### Other sources

- **Quests and events.** In September 2026 play, quest steps and Major Events gave about 150 to 190 XP each. Level 5 took 21 to 25 turns in that world.
- **Skills.** In the same play, skill level-ups also added character XP. The blank world's `skillSettings` has `charXPPerSkillLevel` (default `5`). In a December 2026 prod test with it set to 7, a skill level-up from 6 to 7 showed "+174 XP" and added 174 to the character's XP too, In a second test with the setting at 500, the level-ups from 6 to 7 and 7 to 8 gave 3,625 and 4,125 XP. All three fit one rule: the character gets `charXPPerSkillLevel` × the new skill level + 125 (7 × 7 + 125 = 174; 500 × 7 + 125 = 3,625; 500 × 8 + 125 = 4,125). The 125 is `baseXPFromSkillUpgrade`: with it set to 77 in a round 6 test, the same level-ups gave 3,577 and 4,077. The rule held at character level 25 too: a 6 to 7 athletics level-up there gave the same 3,625 XP.

**Learning a skill.** A skill is not trained until the player learns it. The game offers a "New skill unlocked: athletics (strength)" card with Dismiss and Learn; until then the Trained Skills tab stays empty and checks of that skill earn nothing toward it. In a December 2026 test, ten turns of athletics at level 1 never brought the card, and at level 25 it came on the second athletics turn, so when it appears is not settled. Pressing Learn gave 200 character XP and started the skill at its level (6 there, with +5 from gloves) at 0 of 100 skill XP. Level 7 then needed 140 skill XP. The skill's own XP does not get this amount, and a skill raised by a `player-skill` trigger gave no character XP and no card.
- **Storylines.** Finishing a conclusive storyline gives the whole party an extra level-up reward ([Alpha, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1502078625938149466)).
- **Triggers.** `player-experience` and `player-level` effects, below.

## Abilities

### The Ability record

An [`Ability`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Ability.html) is a world definition, so it needs `"Template": {}` beside its component. The validator requires every field.

| Field | Shape | Notes |
| --- | --- | --- |
| `Name.name`, `Description.text` | strings | In their own components on the same entity since production's December 22 release ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)). |
| `requirements` | array, may be empty | Each entry is `{ "type": "resource" \| "attribute" \| "skill" \| "trait", "variable", "amount" }` or `{ "type": "characterLevel", "amount" }`. |
| `bonus` | number | The skill-check bonus. |
| `cooldown` | number | |

The starter world's ability is `abil0001`, "Steady Hands", with no requirements, `bonus` 1 and `cooldown` 3. In the field survey, 2,278 Ability records carry 5,048 requirements: 2,630 `trait`, 1,777 `skill` and 641 `characterLevel`.

What we saw in play (September 2026):

- Every requirement on an ability is enforced together: trait, character level and skill.
- The character panel listed eligible abilities under "Unlockable Abilities" even with 0 ability points.
- The bonus was added to checks (shown as "+8" on one check), and it was withheld while the ability was cooling down.
- Ability bonuses move the check tier but not the size of a heal. See [How damage and healing are calculated](combat-damage.md).

The patch notes add that cooldowns show on the character sheet and abilities can't be used until ready ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). On alpha, abilities on cooldown show how many actions remain ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).

Alpha also changed when an ability counts as used ([Alpha, December 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-30ff0cc5c118)). We have not tested these rules:

- An ability should activate only when the player uses it by its full name in the current action. Describing its effect, or saying it is saved for later, should not start its cooldown.
- With several ready abilities on one check, only the highest bonus counts. Each ready ability used starts its own cooldown.

### Learned abilities and ability tiers

Characters can also learn new abilities in play. The text that guides this is [`aiInstructions.generateLearnedAbilities`](ai-instructions.md#the-17-ai-tasks), which the blank world fills with two keys: `ability_tier` and an empty `custom`. The default `ability_tier` text tells the AI to pick a tier id from `abilityTiers.tiers`, to fall back to the default tier when unsure, and says that "the engine assigns that tier's fixed cooldown and bonus".

Ability tiers were announced in [Alpha, November 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570236222742208573) and [Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936): a default tier, how often abilities are learned, and a fixed skill-check bonus and cooldown per tier. The blank world has no tiers. The validator showed this shape on all three branches:

```json
{
  "combatSettings": {
    "abilityTiers": [
      { "id": "minor", "name": "Minor", "cooldown": 3, "bonus": 2, "guidance": "Small, everyday tricks." },
      { "id": "major", "name": "Major", "cooldown": 10, "bonus": 6 }
    ],
    "defaultTierId": "minor",
    "abilityLearningInterval": 5
  }
}
```

This validated at draft and publish on prod, beta and alpha when merged into the blank world's `combatSettings`. The validator's rules (code `ability-tier-settings`):

- `abilityTiers` is an array of `{ id, name, cooldown, bonus }` with optional `guidance`, and it holds 1 to 10 tiers.
- Each `name` must be unique, nonblank and at most 120 characters.
- `defaultTierId` must name an existing tier. Without it, or with an unknown id, validation fails.
- The flat `abilityBonus` (default `10`) and `abilityCooldown` (default `20`) stay required even when tiers exist. Alpha's notes say AI-created abilities follow these two world defaults ([Alpha, August 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539402429798293524)). That note came before tiers. For authored abilities a round 6 prod test answered it: with tiers set (bonus 4 and 12) and flat values 10 and 20, an ability added by a trigger used its own `bonus` (+2) and showed "2 turns remaining" right after use. Which value an AI-learned ability gets is still untested.
- `abilityLearningInterval` is optional. It must be a whole number, 0 or more: `-1` and `1.5` fail with `ability-tier-settings`, "Use a non-negative whole-turn learning interval." `5` and `0` validated at draft and publish, with tiers and without them.

The November notes describe a Studio setting for "how often abilities are learned", and `abilityLearningInterval` is the only `combatSettings` field we found for it. It is not in the blank world. When `combatSettings` is sent as a number, the validator prints its type, which lists `abilityTiers`, `defaultTierId` and then a field starting with `abilit` before the message is cut off. Of 54 names we tried on all three branches, only `abilityLearningInterval` gave a type error; the rest were `unknown-field` warnings. The validator's message calls it a "whole-turn learning interval", so the value counts turns. Alpha's notes say the default tier and the interval apply to newly learned abilities ([Alpha, November 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570236222742208573)). In a December 2026 prod test with the interval set to 3, seven ordinary turns at level 1 gave no learn chance: "Learn Abilities" stayed at "0 ready" with "0 Ability Points Available". It changed only when the character gained levels and with them ability points (one per level). So the interval does not hand out abilities by itself. A second test gave the character 24 ability points at once (level 1 to 25). "Learn Abilities" then showed "1 ready", not 24. The learn screen read "24 Ability Points Available" and "New discoveries are at least 3 turns apart", and it offered one eligible ability. After the player unlocked it, the row went to "0 ready" and stayed disabled for the next five turns, with no countdown shown. The test world had no other ability left to learn after that one, so we cannot tell whether the five turns of "0 ready" reflect the interval or an empty list. What is clear: points do not equal learn chances, and "ready" never went above 1.

The Ability record has no tier field: `tier` and `tierId` both draw an `unknown-field` warning.

Other notes on learned abilities:

- Studio can generate learned abilities without obsolete cost fields causing validation errors ([Prod, August 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1540103255705522328)).
- The "Learn Ability" button on a New Ability card appears only when the player has an ability point to spend ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).

## Resources

### The Resource record

A [`Resource`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Resource.html) is a world definition (the old list name was `resourceSettings`). Its id is what triggers, traits and requirements reference. Since Voyage 2.67 its name and player-facing description sit in the shared `Name` and `Description` components ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)); on December 15, 2026 the agent guides of all three branches list `Name` as required for `Resource` and `Description` as optional.

| Field | Required | Shape | Notes |
| --- | --- | --- | --- |
| `Name.name` | yes | string | In the `Name` component. A Resource with the old `name` field failed on all three branches on December 15, 2026 with "Resource requires Name." and unknown-field warnings. |
| `initialValue`, `maxValue` | yes | numbers | |
| `rechargeRate` | yes | integer | `0.5` fails with "Expecting Int". A negative value such as `-4` validated. |
| `restRechargeMultiplier` | yes | number | `0` validated. |
| `color` | yes | string | The blank world uses a hex color. |
| `gainPerLevel` | yes | number | |
| `isHealth` | no | boolean | Marks the health resource. |
| `usageInstructions` | no | string | Guidance for the AI. |
| `Description.text` | no | string | Help text for players, in the `Description` component (`description` in `Resource` before 2.67). |

The blank world has one resource, id `health`: `initialValue` and `maxValue` 80, `rechargeRate` 1, `restRechargeMultiplier` 1, color `#ef4444`, `gainPerLevel` 10, `isHealth` true, and about 800 characters of `usageInstructions` under "Health Changes" and "Don't Deduct Health When". In the field survey, all 7 Resource records carry `usageInstructions` and 5 carry `isHealth`.

### `description` and `usageInstructions`

The description (`Description.text` since 2.67) is what players read from an info icon in character stats, character details and the character creation review ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). Creator documentation clarified that `description` is player-facing help and `usageInstructions` is guidance for the AI ([Alpha, November 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1568712418807382127)).

In one test world we traced a "health keeps draining" report to the health resource's `usageInstructions`. The turn's resource update followed that text. When a resource moves in ways you don't expect, read its `usageInstructions` first.

### Ids, health bars and renames

- **Ids are case-sensitive in references.** A `player-resource` effect with `"resource": "Health"` validates but warns `invalid-reference` ("references missing resources"), while `"health"` is clean.
- **On alpha,** health-bar styling follows the resource's health setting rather than its name, and resources whose ids differ only by capitalization no longer mix up bonuses, values or recharging ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)). Neither change is in the stored production or beta notes yet. Until it is, keep one `isHealth` resource and avoid ids that differ only in case.
- **Renames.** Renamed skills, resources, locations and areas show their new names in play and keep their existing progress and mechanics ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)). On alpha, health bars are less likely to stop working when a world update renames a resource ([Alpha, December 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577474746293952684)).
- **Running games.** A world update no longer changes the resources in adventures already in progress, including the ones behind health bars ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). Test resource changes in a new game.
- **Rest.** The notes say rest respects resources configured not to recover ([Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219)) but do not name the field. Our round 6 test of `restRechargeMultiplier` 0 did not settle it: the narrator would not let the character sleep.
- **A second resource.** In round 6, a custom resource showed as a second bar with its own name. Its `rechargeRate` 3 added 3 each turn up to its maximum.

Narrator-applied resource changes land after state-phase triggers, so a clamp on a resource belongs in the planning phase of the next turn. See [Same-turn order and resource clamps](trigger-phases.md#same-turn-order-and-resource-clamps).

## Trigger effects and conditions

### Effects

Every effect below takes an optional `target` of `"allPlayers"` or `"satisfyingPlayers"`. No source says which players an effect reaches when `target` is left out. The choice only matters with more than one player, and we do not test multiplayer.

| Effect | Fields | Operators |
| --- | --- | --- |
| [`player-level`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-level) | `value` | `add`, `subtract`, `set` |
| [`player-experience`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-experience) | `value` | `add`, `subtract`, `set` |
| [`player-skill`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-skill) | `skill`, `value` | `add`, `subtract`, `set` |
| [`player-attribute`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-attribute) | `attribute`, `value` | `add`, `subtract`, `set` |
| [`player-abilities`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-abilities) | `value` (an ability id) | `add`, `remove` |
| [`player-resource`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-resource) | `resource`, `value` (number) | `add`, `subtract`, `multiply`, `divide`, `set` |

For level, experience, skill and attribute, the validator's type also lists a function (`<function1>`) as `value`. JSON has no function type, so a world file can only use a number. A `player-level` effect with a string `value` (`"1"`) or an object `value` failed with `game-state.schema.invalid-value` on all three branches.

What the patch notes say about them:

- Progression triggers can change player level, XP, existing skills or attributes, "including normal level-up rewards" ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)).
- A trigger can now grant a skill the character didn't already have ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)).
- Triggers can grant and remove abilities ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)), for all players or only players who meet the trigger's conditions ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).

Round 6 on prod (December 2026) tried each effect:

- **`player-experience`.** `add` 600 with 514 XP to go crossed a level, left the remainder in the bar and showed a Level Up card. `subtract` 800 from 514 stopped at 0, with no level lost. `set` 50 set the bar to 50 without a level change.
- **`player-level` `subtract` 1** lowered the level and kept the XP in the bar, but maximum health and the second resource's maximum stayed at their higher values. The `player-level` condition matched after each change.
- **`player-attribute`.** `add` 3 and `subtract` 2 changed the attributes at once, and the check modifier followed.
- **`player-skill`.** A trigger-raised skill counts as trained and shows under Trained Skills; `set` above `maxSkillLevel` gave the cap, and `subtract` lowered it.
- **`player-abilities`.** `add` showed the ability as unlocked with a Use button even though its `characterLevel` requirement (10) was above the character's level, with no tier label; `remove` took it off.
- **`player-resource`.** `add` stopped at the resource's `maxValue`; `multiply` 0.5 and `divide` 4 worked. A `player-resource` condition on a custom resource matched its id and also its name.

In a November 2026 test world, one `player-level` `set` at the opening of a game showed 19 Level Up cards on one story start. Granting the XP with `player-experience` at tick 0 instead showed a single card. We have not found out why. Mid-game it was different: in December 2026 on prod, `player-level` `add` 4 at level 1 and later `set` 25 at level 5 each showed one Level Up card that listed every level gained (+10 maximum health and 1 ability point per level, 1 attribute point every fifth level, and the titles earned). XP then started at 0 of the new level's requirement. At level 25 the bar read 0 / 10,600, which fits the curve (1,000 + 400 × 24). The same card noted that party NPCs had grown too.

### Conditions

| Condition | Fields | Operators |
| --- | --- | --- |
| [`player-level`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-player-level) | `value` (number) | `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual` |
| [`skill-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-skill-value) | `skill`, `value` (number) | the same six |
| [`player-resource`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-player-resource) | `resource`, `value` (number) | the same six |

The validator rejects `player-experience`, `player-skill`, `player-attribute` and `player-abilities` as condition types. See the full [conditions reference](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html).

### Examples

These records add a resource and a second ability to the starter world:

```json
{
  "res00001": { "id": "res00001", "components": { "Resource": {
    "initialValue": 20, "maxValue": 20, "rechargeRate": 1,
    "restRechargeMultiplier": 1, "color": "#3b82f6", "gainPerLevel": 5, "isHealth": false,
    "usageInstructions": "Casting a spell costs 2 to 8 Mana."
  }, "Name": { "name": "Mana" }, "Description": { "text": "Spent to cast spells." }, "Template": {} } },
  "abil0002": { "id": "abil0002", "components": { "Ability": {
    "requirements": [
      { "type": "characterLevel", "amount": 5 },
      { "type": "skill", "variable": "athletics", "amount": 3 }
    ],
    "bonus": 2, "cooldown": 5
  }, "Name": { "name": "Second Wind" }, "Description": { "text": "Catch your breath mid-fight." }, "Template": {} } }
}
```

One trigger per family. `athletics`, `survival` and `health` are ids from the blank world, and `strength` is one of its attributes.

```json
{
  "trig0101": { "id": "trig0101", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [ { "type": "game-tick", "operator": "equals", "value": 0 } ],
    "effects": [ { "type": "player-level", "operator": "set", "value": 5 } ]
  }, "Name": { "name": "Start at level 5" }, "Template": {} } },
  "trig0102": { "id": "trig0102", "components": { "TriggerDefinition": {
    "recurring": true,
    "conditions": [ { "type": "read-boolean", "key": "trainingDone", "operator": "equals", "value": true } ],
    "effects": [
      { "type": "player-experience", "operator": "add", "value": 300 },
      { "type": "write-boolean", "key": "trainingDone", "operator": "set", "value": false }
    ]
  }, "Name": { "name": "Training pays off" }, "Template": {} } },
  "trig0103": { "id": "trig0103", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [ { "type": "skill-value", "skill": "athletics", "operator": "greaterThanOrEqual", "value": 3 } ],
    "effects": [ { "type": "player-skill", "skill": "survival", "operator": "add", "value": 1, "target": "satisfyingPlayers" } ]
  }, "Name": { "name": "Climbing practice" }, "Template": {} } },
  "trig0104": { "id": "trig0104", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [ { "type": "read-boolean", "key": "laborDone", "operator": "equals", "value": true } ],
    "effects": [ { "type": "player-attribute", "attribute": "strength", "operator": "add", "value": 1 } ]
  }, "Name": { "name": "Hard labor" }, "Template": {} } },
  "trig0105": { "id": "trig0105", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [ { "type": "player-level", "operator": "greaterThanOrEqual", "value": 5 } ],
    "effects": [ { "type": "player-abilities", "operator": "add", "value": "abil0002", "target": "satisfyingPlayers" } ]
  }, "Name": { "name": "Teach Second Wind" }, "Template": {} } },
  "trig0106": { "id": "trig0106", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [ { "type": "player-resource", "resource": "res00001", "operator": "lessThan", "value": 5 } ],
    "effects": [ { "type": "player-resource", "resource": "res00001", "operator": "add", "value": 10 } ]
  }, "Name": { "name": "Mana surge" }, "Template": {} } },
  "trig0107": { "id": "trig0107", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [ { "type": "player-resource", "resource": "health", "operator": "lessThanOrEqual", "value": 20 } ],
    "effects": [ { "type": "player-resource", "resource": "health", "operator": "add", "value": 15 } ]
  }, "Name": { "name": "Field medic" }, "Template": {} } }
}
```

Both blocks together, added to the starter world, validated with no errors or warnings at draft and publish on prod, beta and alpha (last on December 15, 2026, with the resource's name and description in `Name` and `Description`). Validation shows the records are well formed. It does not prove how they play.

## Branch differences

- The settings defaults, the Ability and Resource probes, the effect and condition shapes and every validation result on this page are the same on prod, beta and alpha. On all three, a Resource keeps its name and description in `Name` and `Description` since 2.67 (validated December 15, 2026).
- Announced on alpha only so far: combat XP without the New Game+ multiplier, health bars following `isHealth`, and the fix for resource ids that differ only by capitalization.

## Summary

- `progressionSettings` sets the curve (default 1,000 XP for level 2, then 400 more per level) and the point, trait-pick and title rewards. In play, the bar counted XP within the level and rewards matched the settings exactly.
- `combatSettings.tierXPRewards` needs all seven tiers. `abilityTiers` (1 to 10, unique names) needs a valid `defaultTierId`, and `abilityBonus` and `abilityCooldown` stay required. The optional `abilityLearningInterval` (a whole number of turns, 0 or more) sets how often abilities are learned.
- An Ability needs `Name.name`, `Description.text`, `requirements`, `bonus` and `cooldown`. All requirements are enforced together, and the bonus is withheld during cooldown.
- A Resource needs `Name.name` plus six fields in `Resource`, with an integer `rechargeRate`. `Description.text` is for players and `usageInstructions` is for the AI. Reference ids in their exact case.
- Effects: `player-level`, `player-experience`, `player-skill`, `player-attribute`, `player-abilities` and `player-resource`. Conditions: `player-level`, `skill-value` and `player-resource`.
- A world update does not change resources in running games, so test resource changes in a new game.

**Read more:** [How damage and healing are calculated](combat-damage.md), [Trigger phases and same-turn order](trigger-phases.md), [Character creation](character-creation.md), [Effects reference](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html), [Limits](limits.md), [Engine formulas](engine-formulas.md).
