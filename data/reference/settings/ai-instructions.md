---
id: setting/aiInstructions
kind: setting
title: "aiInstructions"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# aiInstructions

## What it is

`aiInstructions` is the text each of the engine's 17 AI tasks reads: story narration, opening scene, action rating, NPC chat, NPC intents, NPC details, relationship updates, item generation, summaries and more. Each task is a set of named text sections, and every task has an empty `custom` section for your own rules.

## Where it lives

`initialGameState.aiInstructions`, a top-level world setting. Shape: task name, then section name, then string. A blank world has all 17 tasks. Related text lives elsewhere: `narratorStyle`, [`storySettings` setting](story-settings.md), game modes' `instructions`, trait narrative effects and the health Resource's `usageInstructions`.

## Shape

`{ [task]: { [section]: string } }`. Required (removing the whole setting is an error), but any task, section or default section may be removed.

The 17 tasks, default sections besides `custom`, and limits (publish; draft is 1.5 times):

| Task | Default sections | Task total limit |
| --- | --- | --- |
| `generateStory` | `items`, How to Use the Narrator, Turn Structure, Turn Boundaries and Endings, Player Agency, Combat Narration, Victory and Downtime, Character Behavior, Style Principles | 30,000 |
| `generateInitialStart` | Opening Structure, Style Principles | 20,000 |
| `generateActionInfo` | `impact` | 20,000 |
| `generateCharacterBackground` | `prompt` | 20,000 |
| `generateConversationStarters` | Conversation Starter Guidance | 20,000 |
| `generateDialogue` | Style, Tone, and Length | 20,000 |
| `generateNpcChatSummary` | Summary Guidance | 20,000 |
| `generateNPCIntents` | `core_principles`, `when_to_generate`, `what_is_not_action`, `description_economy`, `summary_established_beats`, `action_format`, `story_driver`, `combat_tactics` | 40,000 |
| `generateNewNPC` | none | 20,000 |
| `generateNPCDetails` | `character_creator_instructions`, `personality_archetype_information`, `style`, `cliche_avoidance`, `hidden_info`, `personality`, `faction_affiliation`, `abilities`, `basic_info` | 26,000 |
| `generateNPCUpdates` | `relationship_initialization`, `relationship_change_updates`, `party_management` | 24,000 |
| `generateLocationDetails` | none | 20,000 |
| `generateRegionDetails` | none | 20,000 |
| `generateEncounters` | none | 20,000 |
| `ItemGenerationAndUsage` | none | 20,000 |
| `summarization` | none | 20,000 |
| `generateLearnedAbilities` | `ability_tier` | 20,000 |

Limits (validator, all branches, 2026-12-08):
- One section: 5,000 characters at publish (7,500 draft); in `generateNPCIntents` 8,000 (12,000). Code `game-state.limit.ai-instruction`.
- One task total: table above; code `game-state.limit.ai-task-instructions`. Unknown tasks get 5,000 per section and 20,000 total.
- Counted as compact JSON: a line break or `"` counts as 2; a task total includes section names. A 4,998-character section passed at publish, 4,999 failed. Blank `generateStory` measures 12,119.
- Wrong types (a number, `null` or object as a section; a string as a task) are `game-state.schema.invalid-value`.
- Task and section names are not checked: typos and new sections validate silently. `aiInstructions: {}`, an empty task and a missing default section all validate.

```json
"aiInstructions": {
  "generateStory": {
    "Coast Rules": "Storms are common. When one is underway, travel along the coast road is slow and dangerous.",
    "custom": "Fishing folk are wary of strangers until they help with real work."
  },
  "generateEncounters": {
    "custom": "On the coast road, prefer weather, wildlife and stranded travelers over ambushes."
  }
}
```

Validated at draft and publish on prod, beta and alpha, merged into the blank world so every default section stayed (wiki ai-instructions example, 2026-12-08).

## How it works in play

Tested on private test worlds (Sept 2026 and prod v38 Dec 2026).
- **A new section added to `generateStory` is read**: a marker it asked for appeared in 5 of 13 replies (prod v38, 2026-12-09). **An unknown task is ignored**: a marker in `zqUnknownTask` never appeared in 13 replies.
- **`generateEncounters` `custom`** text reached the encounter writer: a marker at its top showed up in the story (Sept 2026). A region whose `basicInfo` called it dangerous got local trouble even when an encounter rule said otherwise.
- **`generateNPCUpdates`** output could only record a death, a relationship change or starting score, a rename, damage, healing, or a party join or leave; custom text could not make it change an NPC's text.
- **`generateCharacterBackground`**: the Generate button on the creator's Backstory step runs it; the stock prompt gave about two paragraphs; each creator draft allowed 10 generations.
- **`generateActionInfo`**: health deducted per turn followed the health resource's `usageInstructions`, not this task's wording.
- **Standing rules beat trigger notes** when they disagreed; put the exception into the standing rule.
- **Running games keep their original world text**; test changes in a new game.

Not tested yet: what the engine does when a default section is removed; each task's custom section in play except those above; `summarization`, `ItemGenerationAndUsage`, `generateLocationDetails` and `generateRegionDetails` effects.

- Probe (POST /validate, prod, round 6, Dec 9, 2026): removing `generateStory.items`, emptying it, removing the whole `summarization` or `generateStory` task, and adding a custom `summarization` section all validate with no diagnostic.

## Pitfalls

- **Counting characters as plain text.** Quotes and line breaks count twice; leave margin under 5,000 per section.
- **Draft passes, publish fails.** Draft limits are 1.5 times publish; write to publish limits.
- **Typos in task names** do nothing and give no warning.
- **Removing `aiInstructions`** is an error; emptying it is not.
- **Trait narrative text** is a separate limit (6,000 total with the trait description); the narrator reportedly reads only the first 1,000 characters of `traitNarrativeEffects` (platform guidance, not measured by the wiki).
- **Leaks.** Prod fixed instructions leaking into story text on Dec 5.

## Branch notes

Same 17 tasks, default text, limits and validator answers on prod, beta and alpha (2026-12-08). Alpha's blank world is document version 39. Notes reached alpha or beta first: custom story limit 30,000 (Beta Aug 3), NPC Details 26,000 (Prod Aug 20, after Alpha Jul 31's 25,000), leak fixes (Alpha Nov 9/Dec 1, Beta Dec 3, Prod Dec 5).

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [Narrator instructions and NPC intents](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-and-intents.html)
- [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html)
- [`storySettings` setting](story-settings.md), [`otherSettings` setting](other-settings.md), [`encounterElements` setting](encounter-elements.md)
- [`authorSeeds` setting](author-seeds.md), [`characterArchetypes` setting](character-archetypes.md), [`locationArchetypes` setting](location-archetypes.md), [`regionArchetypes` setting](region-archetypes.md)

## Evidence

- Blank-world `aiInstructions` (17 tasks), three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/aiInstructions.json`).
- `POST /validate`: oversized custom section in each task, size boundaries, escapes, unknown tasks and sections, wrong types, Dec 8, 2026.
- Field survey, 2 real worlds per branch (36 tasks, 265 section strings).
- Patch notes: Beta Aug 3, Alpha Jul 31, Prod Aug 20, Prod Dec 5, Alpha Nov 9 and Dec 1, Beta Dec 3.
- Live play: Sept 2026 test worlds; prod v38 test world Dec 9, 2026 round 3 (new section marker 5 of 13, unknown task 0 of 13).
