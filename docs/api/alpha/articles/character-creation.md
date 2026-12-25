---
title: "Character creation"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-25
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "Official blank world for each branch (characterCreationSettings, attributeSettings, characterArchetypes, the Random story start), fetched 2026-12-08"
  - "Validator probes of empty Trait, TraitCategory, PremadeCharacter and StoryStart components, and broken-link probes of the starter world, fetched 2026-12-08"
  - "POST /validate of the starter world with added premade, story start, trait and category fields, draft and publish stages, all three branches, 2026-12-08 (nothing saved)"
  - "POST /validate, draft and publish, prod, beta and alpha, 2026-12-08: Trait subcategory and subcategoryDescription (unknown-field warnings); PremadeCharacter replacesNpc with a valid and a missing NPC id (no diagnostic)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 12 to Dec 5), Beta (May 7 to Aug 3), Alpha (Jul 8 to Dec 7)"
  - "Live play of a test world's character creator, Oct 2026; a premade added through a full-document save, Dec 2026"
  - "Field survey of TraitCategory and Trait fields in 2 real worlds per branch, 2026-12-08 (subcategories on 10 of 32 categories; no trait-level subcategory)"
  - "Narrator read limit for trait narrative effects, as reported by the Voyage team (see Getting reliable behavior from the narrator)"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: a premade with replacesNpc left no NPC of that name in the game; a trait rule placed after character 1,040 of narrative effects was followed on 2 of 6 turns"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: with premadeCustomizationEnabled false the premade offered only Choose; startingPartyNPCs and startingItems of the start arrived"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the story start example in the prod shape (valid on prod and beta at draft and publish, invalid on alpha: \"StoryStart requires Name.\", \"StoryStart requires Description.\") and in the alpha shape with Name, Description and StartingItems (valid on alpha, invalid on prod and beta); trait categories with name and description in Name and Description; Beta patch notes of December 14, 2026 (2.67.0)"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, 2026-12-25 UTC, nothing saved, at draft (the main records also at publish), prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32): the starter trait with each field removed, without Name or Description, and in the old layout"
summary: "What a player goes through when starting a game, and the settings and records a world author uses to shape it."
---
Before the first turn, a player picks how the game starts and who they play. You shape both. Story starts set the opening, premade characters offer ready-made heroes, and traits in trait categories make up the custom character creator. A few world settings switch parts of this on or off and set the starting numbers.

## What the player sees

In a live test in October 2026, a new single-player game went through these steps in order: Game Settings, Story Start, Character, Review, then Start Game. At the Character step the player chose a premade character or Custom. Custom opened a step-by-step creator with a step for each trait category and an image step for the portrait.

The setup screens keep changing. [Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462) added a setup overview that opens Story Start and Settings and shows party members. Expect the exact screens to differ by branch.

Things the patch notes confirm about the creator:

- Trait categories appear in the order you set in Studio, and the player's setup follows it ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).
- A category with no available options is skipped ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).
- A category's description shows above its choices ([Beta, July 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1531368665671532575)).
- Players can keep up to 40 starting traits. The validator returns errors for custom or premade characters that can start with more ([Alpha, July 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1524561466286670036)).

## World settings

These settings sit at the top of `initialGameState`, outside `entities`. All three branches have the same blank-world defaults.

| Setting | Blank-world default | What the evidence says |
| --- | --- | --- |
| [`characterCreationSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/characterCreationSettings.html)`.customizationEnabled` | `true` | `false` turns off custom characters, so players can only pick your premade characters ([Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941)). |
| `characterCreationSettings.premadeCustomizationEnabled` | `true` | `false` stops players from changing premade characters. In those worlds, a custom character can't reuse a premade's name ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). In a round 6 prod test, the premade's details then offered only "Choose", with no way to customize. |
| [`attributeSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/attributeSettings.html) | six attributes, `strength` to `charisma` | `maxStartingAttribute` (16) is the Max Starting Attribute that premade characters must stay within (see the gotchas below). Other fields: `startingAttributeValue` (8), `startingAttributePoints` (16), `lowAttributeThreshold`, `lowAttributeTraits`, `attributeBonusModifier`, and the stat, damage and damage-reduction modifier maps. How attributes work in checks: [Skill checks](skill-checks.md#attribute-settings). |
| [`characterArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/characterArchetypes.html) | 22 named entries, each listing drives, traits, morality and relationships | The patch notes link the archetype sections to generating NPC, location and region details ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)). None of our sources shows the player's creator reading them. See [AI task instructions and generation settings](ai-instructions.md#characterarchetypes-locationarchetypes-regionarchetypes). |
| [`characterCreationMusic`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/characterCreationMusic.html) | `"fantasy"` | The track that plays during character creation and the loading slideshow ([Beta, May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221)). See [Music and audio](music-and-audio.md). |
| [`progressionSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/progressionSettings.html) | `traitPickEveryLevels` 10, `levelUpTraitPool` empty | Trait picks after creation, at level-up ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525247313079959623)). The level curve and other rewards are in [Levels, XP, abilities and resources](progression.md#level-curve-and-level-up-rewards). |

A World Voice with `exposeInCharacterCreation: true` is offered in the player's voice picker, according to the official agent guide. See [Voices and voice tags](voices.md).

## The records

All four are world definitions. Each needs `"Template": {}` next to its component, like every other world definition. See [Building and saving a world](save-a-world.md).

### Trait

A [`Trait`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Trait.html) is one choice in the creator. The validator requires every field below unless it is marked optional, and the lists may be empty.

| Field | Shape |
| --- | --- |
| `Name.name`, `Description.text` (their own components), `traitNarrativeEffects` | strings |
| `skills` | `[{ "skill": id, "modifier": number }]`; see [Skill records](skill-checks.md#skill-records) |
| `attributes` | `[{ "attribute": name, "modifier": number }]` |
| `resources` | `[{ "resource": id, "modifier": number }]`; see [Resources](progression.md#resources) |
| `StartingItems.items` (its own component, optional) | `[{ "item": id, "quantity": number }]`; see [How items reach a character](items.md#how-items-reach-a-character) |
| `abilities` | ability ids; see [Abilities](progression.md#abilities) |
| `requirements` (optional) | `{ "type": "resource" \| "attribute" \| "skill" \| "trait", "variable", "amount" }` or `{ "type": "characterLevel", "amount" }` |
| `unlockedBy`, `excludedBy` | trait ids or story start ids |

An optional `DamageAffinities` component takes `vulnerabilities`, `resistances` and `immunities` (lists of damage types). Production has used this layout since December 22, 2026 (compatibility revision 24, [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) and beta since December 21. Alpha moved first. The old fields inside `Trait` now draw an unknown-field warning, and a trait without `Name` and `Description` fails on prod. On beta (revision 30) and alpha (revision 32) the same record validated on December 25, 2026 with only unknown-field warnings, and with no name or description at all it validated without a message, so check names yourself there.

`unlockedBy` and `excludedBy` make one trait depend on earlier choices. The creator shows options based on those choices and uses the same rules when it randomizes ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). You can also unlock or exclude traits by the chosen story start ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)). The validator lists both trait and story start ids as allowed values. We saw the creator enforce `unlockedBy` in October 2026: picking one trait hid every trait whose `unlockedBy` did not include it.

### TraitCategory

A [`TraitCategory`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/TraitCategory.html) is one step of the creator. It requires `maxSelections` (a number) and `traits` (trait ids), plus a `Name` component with the category's name. The optional description, shown to players, goes in a `Description` component. Before Voyage 2.67 the name and description were fields of `TraitCategory`; on December 15, 2026 that shape failed on all three branches with "TraitCategory requires Name." See [Designing traits](designing-traits.md#categories-are-the-creator-s-steps) for an example. A `subcategories` list of `{ name, description, traits }` inside `TraitCategory` still validates without warnings.

Collapsible trait groups arrived in [Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461). That note names two fields on each trait, `subcategory` and an optional `subcategoryDescription`, and says traits without a `subcategory` appear under Other. The surveyed worlds do it the other way: 10 of 32 trait categories carry `TraitCategory.subcategories`, and no surveyed trait has a `subcategory` field. Today's validator agrees: on a `Trait`, both `subcategory` and `subcategoryDescription` draw `game-state.schema.unknown-field` ("may have no effect") at draft and publish on prod, beta and alpha. Group traits with `TraitCategory.subcategories` instead.

### PremadeCharacter

A [`PremadeCharacter`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/PremadeCharacter.html) is a ready-made hero. It requires `name`, `gender` and `description`. The validator also accepts these fields:

| Field | Notes |
| --- | --- |
| `traits` | Trait ids. A broken id here draws no diagnostic at all. |
| `attributes` | `{ "<attribute>": number }`. Each value must be at or below `maxStartingAttribute`. |
| `backstory` | A string. |
| `portraitUrl` | The premade's portrait. |
| `worldVoiceId`, `voiceTag` | Voice. `worldVoiceId` points at a `WorldVoice` entity. |
| `replacesNpc` | The NPC this premade replaces. In a December 2026 prod test, playing a premade with `replacesNpc` left no NPC record of that name in the game, so the player was the only one with that name. A missing NPC id here drew no diagnostic at either stage on any branch, so check it by hand. |

`level` is not a premade field. The validator warns that it is unknown and may have no effect.

### StoryStart

A [`StoryStart`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/StoryStart.html) is an opening the player picks. It requires `Name.name`, `Description.text`, and in `StoryStart` `storyStart`, `locations` (location ids) and `locationAreas` (area ids). It also accepts these fields:

- `startingQuests`: quest ids.
- `startingPartyNPCs`: NPC ids.
- `StartingItems.items` (its own component): `{ item, quantity }` entries.
- `isDefault`: a boolean.
- `questGenerationGuidance`: a string.
- `authoredOpening`: a fixed opening (described below).

`storyStart` is guidance for the opening the AI writes. The blank world's own `Random` start uses it that way. A story start holds up to 8,000 characters at publish ([Beta, June 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1517269517967823010)); the validator counts the whole StoryStart record as JSON, so the text itself gets a little less (see [Limits](limits.md#text-fields)), and a world can have up to 101 starts ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).

To skip generation, add `authoredOpening`. It requires `text` and `sceneNPCs`, and `locationOpenings` adds a separate text for each starting location ([Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044)). Players read that prose as written, and everyone in the party sees the same opening ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). This start validated at draft and publish on prod, beta and alpha on December 23, 2026:

```json
"strt0001": {
  "id": "strt0001",
  "components": {
    "StoryStart": {
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"],
      "startingQuests": ["ques0001"],
      "isDefault": true,
      "authoredOpening": {
        "text": "The ferry bumps the dock.",
        "sceneNPCs": ["npc00001"],
        "locationOpenings": [{ "location": "loc00001", "text": "Gulls scream overhead." }]
      }
    },
    "Name": { "name": "Arrival" },
    "Description": { "text": "You arrive in Gullhaven by boat." },
    "Template": {}
  }
}
```

The name and description sit in the `Name` and `Description` components, and starting items in `StartingItems` (`{ "items": [...] }`). Production has used this layout since December 22, 2026 (compatibility revision 24, [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) and beta since December 21. Alpha moved first. See [Story starts](story-starts.md#name-description-and-startingitems).

A start named `Write Your Own` is reserved. It lets the host type their own opening instructions of up to 8,000 characters and pick a starting location from its `locations` ([Alpha, August 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539402429798293524); [Prod, August 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541504917217484951)). Games show it only when the world defines it ([Alpha, August 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539765243918684195)).

## How the pieces link

- A category lists traits. A trait points at skills, resources, items and abilities.
- A premade lists traits.
- A story start points at locations, areas, quests, NPCs and items.
- Triggers can read the outcome. The [`story-start` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html) checks which start a game began from ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). The `player-traits` condition and effect check, add or remove traits.

In v38, records you add can get server-generated ids that differ per world, and script text is not converted to match. Use typed triggers for new traits. See [Working with the v38 entity format](v38-entities.md).

## Gotchas

- **Broken links still validate.** A missing id in a trait, category or story start draws only a warning, and the world stays valid at both stages. A missing id in `PremadeCharacter.traits` draws nothing at all, so check it by hand.
- **Add the premade's traits first.** In December 2026, a full-document save added new traits and a premade that listed them under their temporary keys. The server rewrote other references to the new ids, but not the premade's `traits`, and the save failed with 400 "Create the entity first". Saving the traits first, reading back their ids, then adding the premade worked. The official guide says keys that are already valid 8-character ids are kept. We have not tested whether that avoids this case.
- **Premade attributes are capped.** A premade attribute above `maxStartingAttribute` is a validation error (`game-state.invariant.premade-attribute-cap`) at draft and publish on all three branches. Lower the value or raise the cap. Studio has pointed this out since [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037). Published worlds and running games are not changed.
- **Put the rules early in narrative effects.** The Voyage team reported on December 14, 2026 that the narrator no longer reads only the first 1,000 characters of `traitNarrativeEffects`; our December tests had already seen rules after character 1,040 (2 of 6 turns) and 1,500 (4 of 8 turns) followed. The validator still allows 6,000 for description plus narrative effects, so traits can now carry real mechanics. Put the rules first anyway. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html#ordering-trait-narrative-effects).
- **An empty `locations` list leaves the start to chance.** The blank world's `Random` start has empty `locations`. In a test world, a start like it opened in an arbitrary region. Give it a curated list if that matters.
- **Customizing premades had bugs.** Customizing a premade lost its original traits until [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964). Changing a premade's traits blocked the start until [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037). If a player reports either, ask which branch they play on.

To test a trait or start, run [Studio AI Playtests](ai-playtests.md) with `traitNames` and `storyStartName`.

## Branch differences

Traits and premades have the same required fields on prod, beta and alpha. Trait categories keep their name and description in `Name` and `Description` on all three since 2.67. Traits and story starts keep their name, description and starting items in `Name`, `Description` and `StartingItems` on all three since production's December 22 release. The blank-world settings above are identical on all three. All three run Voyage version 39 (alpha and beta since December 9, [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); production since December 15). Alpha shows creator changes first, such as the December 7 setup overview.

## Summary

- `customizationEnabled` and `premadeCustomizationEnabled` decide whether players build their own character and whether they can change your premades.
- Traits live in trait categories, and the creator shows them in your order. `unlockedBy` and `excludedBy` accept trait ids and story start ids.
- A premade needs `name`, `gender` and `description`. Its `attributes` must stay within `maxStartingAttribute`, and its `traits` and `replacesNpc` links are not checked.
- A story start needs `Name.name`, `Description.text`, `storyStart`, `locations` and `locationAreas`. A trait category's name goes in `Name` on every branch. `authoredOpening` replaces the generated opening with fixed text.
- Save new traits before a premade that lists them, and keep the key rules early in narrative effects.

**Read more:** [Story starts and openings](story-starts.md), [Designing traits](designing-traits.md), [Building and saving a world](save-a-world.md), [Working with the v38 entity format](v38-entities.md), [Skill checks, success tiers and skills](skill-checks.md), [Levels, XP, abilities and resources](progression.md), [Items](items.md), [Game modes and difficulty](game-modes.md), [Limits](limits.md), [Troubleshooting](troubleshooting.md).
