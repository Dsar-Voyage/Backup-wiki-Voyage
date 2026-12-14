---
title: "AI task instructions and generation settings"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-14
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "Official blank world for each branch: initialGameState.aiInstructions (17 tasks), narratorStyle, storySettings, otherSettings, locationSettings, tipSettings, nameFilterSettings, randomNames, authorSeeds, characterArchetypes, locationArchetypes, regionArchetypes, encounterElements, fetched 2026-12-08"
  - "Official OpenAPI description and agent guide for each branch, fetched 2026-12-08: no schema for these settings; worldBackground appears only in image-generation requests"
  - "Our own POST /validate runs on the starter world, prod, beta and alpha, draft and publish, 2026-12-08: an oversized custom section in each of the 17 tasks, section and task size boundaries, escaped characters, unknown tasks and sections, wrong types, removed fields, a trait's description plus narrative effects, and the example on this page"
  - "Field survey of 2 real worlds per branch, 2026-12-08 (names, types and counts only)"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
  - "Live play in our test worlds, Sep-Dec 2026: character-creator Generate, encounter instructions, travel settings, NPC update output, resource updates, new games after a world change"
  - "Live play on a private production test world (engine v38), round 3, Dec 9, 2026: a new generateStory section's marker appeared in 5 of 13 replies; an unknown task's marker never appeared"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed; questGenerationGuidance shaped the titles of four generated quests"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
summary: "Every aiInstructions task in a blank world with its default size and save limits, plus the generation settings around it: narrator style, story settings, seeds, archetypes, encounters, names, tips, other and location settings."
---
A Voyage world carries the text its AI tasks read. Most of it sits in `initialGameState.aiInstructions`, one entry per task. The rest is a set of world settings that feed generation: the narrator style, the world background, seed and archetype lists, encounter elements, name lists and tips. This page lists each one with its blank-world default, the limits the validator enforces, and what the patch notes say it does.

How to word instructions so the narrator follows them is a separate topic. See [Narrator instructions and NPC intents](narrator-and-intents.md) and [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

## How instruction text is shaped and measured

`aiInstructions` is a map of tasks. Each task is a map of named sections, and every section is a string. The validator describes it as `{ [K in string]: { [K in string]: string } }`. In a blank world every task has a `custom` section, empty by default, next to the default sections Voyage wrote. Per the [Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461) notes, you can edit those sections too, while "runtime-generated context and structured output mechanics remain engine-owned".

Our POST /validate runs on 2026-12-08 gave the same answers on prod, beta and alpha:

- **Each section** is limited to 5,000 characters at publish and 7,500 at draft. In `generateNPCIntents` the limit is 8,000 at publish and 12,000 at draft. The limit applies to default sections, `custom` and sections you add. Code: `game-state.limit.ai-instruction`.
- **Each task** has a total limit; see the table below. Code: `game-state.limit.ai-task-instructions`.
- **Draft is looser.** Every draft limit we hit was 1.5 times the publish limit, so a draft can save text that will not publish.
- **Text is counted as JSON.** A section counts its quotes and escapes: a 4,998-character section passed at publish and a 4,999-character one failed by 1. A line break counts as 2 characters and so does a `"`. A section of 4,900 characters with 2,450 line breaks failed by 2,352. A task's total is the length of the whole task written as compact JSON, section names included. In a blank world, `generateStory` measures 12,119 by this count.
- **Names are not checked.** A misspelled task (`generatestory`, `generateFoo`) or a new section name validates with no error or warning. An unknown task gets the default limits (5,000 per section, 20,000 total). In a December 2026 prod test, an instruction in an unknown task (`zqUnknownTask`) never showed up in 13 replies, so the engine ignores it.
- **Removing is allowed.** `aiInstructions: {}`, a task set to `{}`, a missing task and a missing default section all validate. What the engine does when a default section is missing is untested. A new section added to `generateStory` is read: a marker it asked for appeared in 5 of 13 replies. Removing `aiInstructions` itself is an error.
- **Wrong types** are `game-state.schema.invalid-value`: a section that is a number, `null` or an object, or a task that is a plain string.

The other text settings on this page count plain characters instead. A 4,896-character `worldBackground` with 204 line breaks passed its 5,000-character publish limit.

## The 17 AI tasks

All 17 tasks have a `custom` section. "Default size" is the task measured as compact JSON, the way the validator counts it.

| Task | What it steers | Default sections besides `custom` | Default size | Publish limit (draft) | Explained in |
| --- | --- | --- | --- | --- | --- |
| `generateStory` | The story each turn | `items`, How to Use the Narrator, Turn Structure, Turn Boundaries and Endings, Player Agency, Combat Narration, Victory and Downtime, Character Behavior, Style Principles | 12,119 | 30,000 (45,000) | [Narrator and intents](narrator-and-intents.md), [Items](items.md) |
| `generateInitialStart` | The opening scene of a new game | Opening Structure, Style Principles | 1,434 | 20,000 (30,000) | this page |
| `generateActionInfo` | How actions are rated, including attack impact | `impact` | 153 | 20,000 (30,000) | [Damage and healing](combat-damage.md) |
| `generateCharacterBackground` | Backstory and portrait prompt in the character creator | `prompt` | 1,815 | 20,000 (30,000) | this page |
| `generateConversationStarters` | Suggested openers in NPC chat | Conversation Starter Guidance | 322 | 20,000 (30,000) | this page |
| `generateDialogue` | NPC chat replies | Style, Tone, and Length | 1,734 | 20,000 (30,000) | [Narrator and intents](narrator-and-intents.md) |
| `generateNpcChatSummary` | The summary written when a chat ends | Summary Guidance | 192 | 20,000 (30,000) | this page |
| `generateNPCIntents` | NPC action plans, now mostly combat | `core_principles`, `when_to_generate`, `what_is_not_action`, `description_economy`, `summary_established_beats`, `action_format`, `story_driver`, `combat_tactics` | 5,201 | 40,000 (60,000) | [Narrator and intents](narrator-and-intents.md) |
| `generateNewNPC` | Not described by any source | none | 13 | 20,000 (30,000) | this page |
| `generateNPCDetails` | Text for NPCs the game details in play | `character_creator_instructions`, `personality_archetype_information`, `style`, `cliche_avoidance`, `hidden_info`, `personality`, `faction_affiliation`, `abilities`, `basic_info` | 8,177 | 26,000 (39,000) | [Narrator and intents](narrator-and-intents.md) |
| `generateNPCUpdates` | Relationship and party changes | `relationship_initialization`, `relationship_change_updates`, `party_management` | 2,281 | 24,000 (36,000) | [Narrator and intents](narrator-and-intents.md) |
| `generateLocationDetails` | Details for locations the game generates | none | 13 | 20,000 (30,000) | this page |
| `generateRegionDetails` | Details for regions the game generates | none | 13 | 20,000 (30,000) | this page |
| `generateEncounters` | Travel encounters | none | 13 | 20,000 (30,000) | this page |
| `ItemGenerationAndUsage` | How items are found and used | none | 13 | 20,000 (30,000) | [Items](items.md) |
| `summarization` | Story memory: summaries of recent and past story | none | 13 | 20,000 (30,000) | this page |
| `generateLearnedAbilities` | Abilities characters learn in play | `ability_tier` | 405 | 20,000 (30,000) | [Progression](progression.md) |

The published limits match what the notes announced: story instructions up to 30,000 serialized characters ([Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461)) and NPC Details up to 26,000 ([Prod, August 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1540103255705522328)), after a 25,000 cap on alpha ([Alpha, July 31](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1532843637799387328)). The notes did not announce the other task limits or the per-section limit; we found them with the validator.

### Notes per task

- **`generateInitialStart`.** Its default sections describe the first beat of a new game: set the scene, then start an active scene with dialogue.
- **`generateActionInfo`.** Alpha's notes call it Advanced AI > Action Info and say `impact` lets custom abilities deal up to 600 damage ([Alpha, September 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547748972137807934)). In our play tests, the health deducted each turn followed the health resource's own usage instructions, not wording in `generateActionInfo`.
- **`generateCharacterBackground`.** Its single default section, `prompt`, asks for two parts: a background and a portrait prompt. In our tests (October 2026), the Generate button on the creator's Backstory step ran this task, the stock prompt gave about two paragraphs of background, and each creator draft allowed 10 generations. The notes say free helpers such as backstory generation now show a wait or limit message when used up ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)).
- **Chat tasks.** Creators can customize Conversation Starters, NPC Chat Replies and NPC Chat Summary ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). Alpha's notes name the sections: Conversation Starter Guidance, Style, Tone, and Length, and Summary Guidance ([Alpha, September 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545911764300861591)). The default starter guidance asks for openers under about 38 characters. The default summary asks for 2 to 3 sentences in third person, past tense.
- **`generateNPCDetails`.** Its default `character_creator_instructions` tell the AI it will get author information and that the setting is in `worldBackground`. `personality_archetype_information` says it may get archetype information. Custom fields under this task stay visible in the legacy editor ([Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461)).
- **`generateNPCUpdates`.** The NPC Updates tab edits relationship and party-update instructions ([Alpha, July 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1526332385954893985)). `relationship_initialization` gives NPCs without a set relationship a starting score ([Alpha, September 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547012510589259796)). In our tests, this task's output could only record a death, a relationship change or starting score, a rename, damage, healing, or a party join or leave. Custom instructions could not make it change an NPC's text.
- **Detail tasks.** Notes from May say worlds with empty creative seed or archetype sections no longer fail when generating NPC, location or region details ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)).
- **`generateEncounters`.** In a September 2026 test, a marker line placed at the top of this task's `custom` showed up in the story, so the encounter writer reads it. In the same tests, a region whose `basicInfo` described it as dangerous got local trouble even when an encounter rule said otherwise. The default `generateStory` text tells the narrator to narrate payload blocks such as Journey & Interruption and Encounter.
- **`ItemGenerationAndUsage`.** Separate guidance for how items are found and how they are used arrived in [Beta, April 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1497374721711276092). See [Items](items.md) for what our tests showed about prices and purchases.
- **`summarization`.** This is "Story Memory" in Studio's Advanced AI Tasks. Its custom text guides how the AI summarizes recent and past story ([Beta, June 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512601707299733554)). Tab labels such as Story Memory, NPC Updates and DM Response were fixed in [Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525261016592683159).

### Behavior around instructions

- **Running games keep their world.** In our tests, games already in progress kept the world they started with. Test an instruction change in a new game.
- **Standing rules beat trigger notes.** When a `generateStory` rule and a trigger's story line disagreed, the standing rule won in our tests. Put the exception into the standing rule.
- **Leaks.** Prod fixed behind-the-scenes labels and instructions appearing in story text ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). On alpha, stray instructions detected in a response are kept out of the story ([Alpha, December 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577474746293952684)), and AI instructions stay out of lobby, preview and character-creation data ([Alpha, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1569502069923119328)).
- **Fallbacks.** Some malformed AI task responses now use the task's existing fallback ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)).
- **Missing files.** A missing AI instruction file produces an empty `aiInstructions` object ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).
- **Studio editor.** JSON-editor validation for AI instructions, author seeds, encounter elements and the three archetype maps was corrected in [Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626).

### Instruction text outside aiInstructions

- **Game modes** carry `instructions`, `npcIntentInstructions` (5,000 characters) and `askTheNarratorPrompt`. See [Narrator and intents](narrator-and-intents.md).
- **Trait narrative effects.** The Voyage team first reported that the narrator reads only the first 1,000 characters of a trait's `traitNarrativeEffects`, then reported on December 14, 2026 that this limit is gone. Our December 2026 tests had already seen rules after characters 1,040 and 1,500 followed. The validator only limits description plus narrative effects together: 6,000 characters at publish and 9,000 in a draft (`game-state.limit.trait-text-total`, our test on all three branches, 2026-12-08). See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).
- **Resources** have usage instructions. See the `generateActionInfo` note above.

## Generation settings

Two names asked about often do not exist as written. There is no `archetypes` key; the blank world has `characterArchetypes`, `locationArchetypes` and `regionArchetypes`. There is no `encounters` key; there is `encounterElements`, the `generateEncounters` task and `locationSettings.encountersEnabled`. None of these settings has a schema in the OpenAPI description. The only related field there is a `worldBackground` string in the area, location and [region map](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-region-map) image requests.

"Required" below means that removing the field is a `game-state.schema.invalid-value` error. An unknown field inside `storySettings`, `otherSettings`, `locationSettings`, `tipSettings`, `randomNames` or a name filter entry is a `game-state.schema.unknown-field` warning, which still validates.

### narratorStyle

[`narratorStyle`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/narratorStyle.html) is a string, empty in a blank world. The validator accepts a string or no field at all. The limit is 2,000 characters at publish and 3,000 at draft (`game-state.limit.narrator-style`). A 2,000-character style published and 2,001 failed. No patch note describes it.

### storySettings

| Field | Default | Required | Limit, publish (draft) |
| --- | --- | --- | --- |
| `worldBackground` | `""` | yes | 5,000 (7,500), `game-state.limit.story-world-background` |
| `questGenerationGuidance` | `""` | no | 5,000 (7,500), `game-state.limit.story-quest-generation-guidance` |

Studio gave clearer guidance for world backgrounds and quest generation in [Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986). In a round 6 prod test (December 2026), a `questGenerationGuidance` asking for quest titles that begin with one word was followed by all four generated quests we saw, across three games. A `worldBackground` detail did not come up in one short daytime visit, which settles nothing. The default NPC details text points the AI to `worldBackground` for the setting. See [storySettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/storySettings.html).

### authorSeeds

[`authorSeeds`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/authorSeeds.html) maps a name to a string. The blank world has 19 entries named after fantasy authors. Each is five lines about how to show characters, such as what they focus on and how they reveal themselves. The default NPC details text says the AI "will be provided with author information", but no source says how an entry is picked.

### characterArchetypes, locationArchetypes, regionArchetypes

Each maps a name to a string.

| Key | Blank-world entries | Text pattern |
| --- | --- | --- |
| [`characterArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/characterArchetypes.html) | 22, such as Survivor, Boss, Healer | Drives, Traits, Morality, Relationships |
| [`locationArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/locationArchetypes.html) | 11, such as Exchange Hub, Sanctuary | Atmosphere, Tensions, and more |
| [`regionArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/regionArchetypes.html) | 23, such as Frontier, Borderlands | Geography, Dynamics, and more |

The notes tie the seed and archetype sections to generating NPC, location and region details ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)). [Character creation](character-creation.md) notes that no source shows the player's creator reading them.

### encounterElements

[`encounterElements`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/encounterElements.html) maps a name to a string. The blank world has 21 entries, each a short bullet list: places (Inhabited Places, Criminal & Hidden), people (Travelers, Outlaws) and kinds of encounter (Combat & Danger, Aid & Rescue).

Encounters also depend on `locationSettings.encountersEnabled`, which is `false` in a blank world, and on `generateEncounters`. In our September 2026 tests, the engine decided when travel was interrupted and the world's text only shaped what happened. `encountersEnabled` was the only setting that reliably stopped travel encounters. Alpha says interrupted journeys now explain when an encounter stopped travel ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)).

### Rules shared by the seed, archetype and encounter maps

The validator gave the same answers for all five maps:

- Every value must be a string. A number or object value, or a list instead of a map, is `game-state.schema.invalid-value`.
- An empty map `{}` validates. Removing the key is an error.
- New entry names validate.
- A single 60,000-character entry validated at draft and publish. We found no per-entry limit.

### otherSettings

| Field | Default | Required | Validator |
| --- | --- | --- | --- |
| `npcHealthPerLevel` | `12` | yes | any number; 0, -5 and 1.5 passed |
| `npcMinHealth` | `66` | yes | any number; 0 and 1,000,000 passed |
| `visualNovelModeByDefault` | `true` | no | boolean |
| `alwaysRunNPCIntents` | `false` | no | boolean |

The notes announced tuning NPC health and damage scaling in [Beta, May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221) but do not name these fields. For `visualNovelModeByDefault` see [What players control](player-settings.md). For `alwaysRunNPCIntents` see [Narrator and intents](narrator-and-intents.md): it is off in new worlds and remixes and on in existing worlds ([Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044)), and it can't be changed during a live game ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). See [otherSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/otherSettings.html).

### locationSettings

| Field | Default | Required | Notes |
| --- | --- | --- | --- |
| `regionSize` | `100` | yes | Location coordinates are checked against it (below) |
| `simpleRadius` | `2` | yes | Not described by any source |
| `complexRadius` | `5` | yes | Not described by any source |
| `regionLocationCount` | `8` | yes | Not described by any source |
| `avgTravelDistance` | `20` | yes | See travel tests below |
| `minTravelDistance` | `5` | yes | Not described by any source |
| `newRegionGenerationEnabled` | `true` | yes | Not described by any source |
| `regionMapBorderFeatheringEnabled` | `false` | no | See [Region maps](region-maps.md) |
| `encountersEnabled` | `false` | yes | See encounterElements above |

The numbers must be numbers and the flags booleans; the validator checks no ranges. Zero and negative values validate, and so does a `minTravelDistance` above `avgTravelDistance`. With `regionSize` set to 0, the starter location at x 10 got a `game-state.invariant.invalid-map` warning that it is outside the local region bounds. At -1 the message gave the bound as -0.5, half of `regionSize`.

What we saw in play (September 2026): a higher `avgTravelDistance` made a turn of map travel cover more ground, but did not cap one turn. A journey leg ran until the engine interrupted it or arrived. With `regionSize` 500, nearby places were far enough apart that short errands turned into journeys with travel encounters. See [locationSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/locationSettings.html).

### randomNames

[`randomNames`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/randomNames.html) needs two lists of strings, `male` and `female`, with 63 names each in a blank world. Empty lists validate, and so did a list of 5,000 names. A third list, such as `neutral`, gets an `unknown-field` warning, which says the field "may have no effect". No source says when the engine draws from these lists.

### nameFilterSettings

[`nameFilterSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/nameFilterSettings.html) maps a name to `{ "replacements": [ ... ] }`. The blank world has 10 entries (Marcus, Chen, Wei, Lin, Mira, Elara, Pip, Kira, Malik, Serra) with 82 replacements in all. Alpha's notes call the filtered names banned names: banned names in NPC-generated structured data are cleaned before they can get past the world's name filter ([Alpha, July 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1524561466286670036)). In Studio the settings moved to Content → Characters ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).

What the validator accepted: new entries, a multi-word key, an empty replacement list and `{}`. An entry that is a plain string, or a non-string replacement, is `game-state.schema.invalid-value`. A `replacements` value that is a string also makes the limit check fail with `game-state.limit.validation-failed`.

### tipSettings

| Field | Default | Required |
| --- | --- | --- |
| `tips` | 59 strings, the longest 140 characters | yes |
| `tipDisplayEnabled` | `false` | yes |
| `tipTurnInterval` | `5` | yes |
| `tipMinimumTurns` | `1` | yes |
| `tipMaximumTurns` | `50` | yes |

Tips stay off unless you enable them ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). Alpha says turn tips follow these settings for whether tips show, when they appear and how often they repeat, and skipped turns do not use up a tip ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)). Players who turn off Show New Player Tips also hide tips during turn loading ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).

The validator checks types only. An empty list, 500 tips, a single 60,000-character tip, an interval of 0 or -1, and a minimum above the maximum all validated. See [tipSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/tipSettings.html).

## Example

These values validated at draft and publish on prod, beta and alpha on 2026-12-08. Each object was merged into the blank world's values, so every default section and entry stayed in place, and the starter world records were included. Validation shows the shape is accepted; it does not show how the AI uses the text in play.

```json
{
  "narratorStyle": "Third person, past tense. Plain, concrete sentences. One short paragraph per beat.",
  "storySettings": {
    "worldBackground": "A windy salt-marsh coast of fishing villages. Storms close the roads for days at a time.",
    "questGenerationGuidance": "Start quests from local trouble: missing boats, flooded roads, debts owed to the harbor guild."
  },
  "aiInstructions": {
    "generateStory": {
      "Coast Rules": "Storms are common. When one is underway, travel along the coast road is slow and dangerous.",
      "custom": "Fishing folk are wary of strangers until they help with real work."
    },
    "generateEncounters": {
      "custom": "On the coast road, prefer weather, wildlife and stranded travelers over ambushes."
    }
  },
  "encounterElements": {
    "Coast Hazards": "- storm surges\n- sinking mudflats\n- capsized boats"
  },
  "nameFilterSettings": {
    "Elara": { "replacements": ["Thea", "Cora"] }
  }
}
```

## Validator messages on this page

| Code | Severity | When |
| --- | --- | --- |
| `game-state.limit.ai-instruction` | error | A section is over 5,000 (8,000 in `generateNPCIntents`) at publish, or 1.5 times that at draft |
| `game-state.limit.ai-task-instructions` | error | A task total is over its limit |
| `game-state.limit.narrator-style` | error | `narratorStyle` is over 2,000 at publish or 3,000 at draft |
| `game-state.limit.story-world-background` | error | `worldBackground` is over 5,000 at publish or 7,500 at draft |
| `game-state.limit.story-quest-generation-guidance` | error | `questGenerationGuidance` is over 5,000 at publish or 7,500 at draft |
| [`game-state.schema.invalid-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-schema-invalid-value) | error | Wrong type, or a required field or setting removed |
| `game-state.schema.unknown-field` | warning | An unknown field in a fixed-shape setting |
| `game-state.limit.validation-failed` | error | The limit check crashed, as with a string `replacements` |
| `game-state.invariant.invalid-map` | warning | A location lies outside the bounds set by `regionSize` |

## What real worlds change

The field survey reads two real worlds per branch and records names, types and counts, not text, so it can't show whether a section differs from its default. The survey also reads at most 50 entries of any one map per world, so a large count may be a floor. The counts still show where these two worlds differ from a blank one:

| Setting | Two blank worlds would have | The two surveyed worlds have |
| --- | --- | --- |
| `aiInstructions` tasks | 34 | 36 |
| `aiInstructions` section strings | 108 | 265 |
| `nameFilterSettings` entries | 20 | 75 |
| `characterArchetypes` entries | 44 | 72 |
| `locationArchetypes` entries | 22 | 38 |
| `regionArchetypes` entries | 46 | 63 |
| `encounterElements` entries | 42 | 40 |
| `authorSeeds` entries | 38 | 21 |

Both worlds have every `storySettings`, `tipSettings`, `randomNames` and `locationSettings` field. One of the two stores `visualNovelModeByDefault`, and neither stores `alwaysRunNPCIntents`.

## Branch differences

| What | Prod | Beta | Alpha |
| --- | --- | --- | --- |
| Blank-world document version | 38 | 39 since December 9 (38 before) | 39 |
| `aiInstructions` tasks, sections and default text | same | same | same |
| Defaults of every other setting on this page | same | same | same |
| Section, task and setting limits, draft and publish | same | same | same |
| Validator answers to every probe on this page | same | same | same, except the `regionSize` map warning points at `Transform.position` and says "outside the containing region's bounds" (alpha on compatibility revision 2; not rerun on revision 3) |
| `alwaysRunNPCIntents` in the notes | announced [November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256) | first named in a fix, [November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1572725830927392818) | announced [November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044) |
| Instruction leak handling | fixed [December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037) | fixed [December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578170987114004714) | [December 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577474746293952684) and [November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1569502069923119328) |

Most instruction features reached alpha or beta first and prod later, as the dates above show.

## Summary

- `initialGameState.aiInstructions` holds 17 tasks. Each is a map of string sections, and each has an empty `custom` section in a blank world.
- At publish, a section may hold 5,000 characters (8,000 in `generateNPCIntents`). A task may total 30,000 (`generateStory`), 40,000 (`generateNPCIntents`), 26,000 (`generateNPCDetails`), 24,000 (`generateNPCUpdates`) or 20,000 (all others). Drafts allow 1.5 times as much.
- Instruction text is counted as JSON: line breaks and quotes count twice, and section names count toward the task total.
- Task and section names are not checked, so a typo validates silently.
- `narratorStyle` is limited to 2,000 characters, and `worldBackground` and `questGenerationGuidance` to 5,000 each, all counted as plain characters.
- Seed, archetype and encounter maps take any names and string values with no size limit we could find. Settings with fixed fields warn on unknown fields and check types, not ranges.
- In our tests, running games kept their old world text, `encountersEnabled` was the only sure way to stop travel encounters, and `generateEncounters` text reached the encounter writer.

**Read more:** [Writing the AI task instructions](writing-ai-instructions.md), [Narrator instructions and NPC intents](narrator-and-intents.md), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html), [Limits](limits.md), [Character creation](character-creation.md), [Items](items.md), [Progression](progression.md), [Region maps](region-maps.md), [aiInstructions](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/aiInstructions.html), [Generation settings](generation-settings.md), [Image model and image prompt settings](image-settings.md).
