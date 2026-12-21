# World setting `aiInstructions` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## aiInstructions

### What it is

`aiInstructions` is the text each of the engine's 17 AI tasks reads: story narration, opening scene, action rating, NPC chat, NPC intents, NPC details, relationship updates, item generation, summaries and more. Each task is a set of named text sections, and every task has an empty `custom` section for your own rules. [official]

### Where it lives

`initialGameState.aiInstructions`, a top-level world setting. Shape: task name, then section name, then string. A blank world has all 17 tasks. Related text lives elsewhere: `narratorStyle`, `storySettings` setting, game modes' `instructions`, trait narrative effects and the health Resource's `usageInstructions`. [official]

### Fields

- <a id="f-setting-aiInstructions-generateStory"></a>`generateStory` (object): Default Sections: `items`, How to Use the Narrator, Turn Structure, Turn Boundaries and Endings, Player Agency, Combat Narration, Victory and Downtime, Character Behavior, Style Principles; Task Total Limit: 30,000
- <a id="f-setting-aiInstructions-generateInitialStart"></a>`generateInitialStart` (object): Default Sections: Opening Structure, Style Principles; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateActionInfo"></a>`generateActionInfo` (object): Default Sections: `impact`; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateCharacterBackground"></a>`generateCharacterBackground` (object): Default Sections: `prompt`; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateConversationStarters"></a>`generateConversationStarters` (object): Default Sections: Conversation Starter Guidance; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateDialogue"></a>`generateDialogue` (object): Default Sections: Style, Tone, and Length; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateNpcChatSummary"></a>`generateNpcChatSummary` (object): Default Sections: Summary Guidance; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateNPCIntents"></a>`generateNPCIntents` (object): Default Sections: `core_principles`, `when_to_generate`, `what_is_not_action`, `description_economy`, `summary_established_beats`, `action_format`, `story_driver`, `combat_tactics`; Task Total Limit: 40,000
- <a id="f-setting-aiInstructions-generateNewNPC"></a>`generateNewNPC` (object): Default Sections: none; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateNPCDetails"></a>`generateNPCDetails` (object): Default Sections: `character_creator_instructions`, `personality_archetype_information`, `style`, `cliche_avoidance`, `hidden_info`, `personality`, `faction_affiliation`, `abilities`, `basic_info`; Task Total Limit: 26,000
- <a id="f-setting-aiInstructions-generateNPCUpdates"></a>`generateNPCUpdates` (object): Default Sections: `relationship_initialization`, `relationship_change_updates`, `party_management`; Task Total Limit: 24,000
- <a id="f-setting-aiInstructions-generateLocationDetails"></a>`generateLocationDetails` (object): Default Sections: none; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateRegionDetails"></a>`generateRegionDetails` (object): Default Sections: none; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateEncounters"></a>`generateEncounters` (object): Default Sections: none; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-ItemGenerationAndUsage"></a>`ItemGenerationAndUsage` (object): Default Sections: none; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-summarization"></a>`summarization` (object): Default Sections: none; Task Total Limit: 20,000
- <a id="f-setting-aiInstructions-generateLearnedAbilities"></a>`generateLearnedAbilities` (object): Default Sections: `ability_tier`; Task Total Limit: 20,000

Official default [official]:

```json
{
 "generateStory": "…",
 "generateInitialStart": "…",
 "generateActionInfo": {
  "impact": "## Impact\nRate impact: 50-90 (low), 100 (normal), 120-150 (high), 150-200 (extreme) based on weapon power and action intensity.",
  "custom": ""
 },
 "generateCharacterBackground": "…",
 "generateConversationStarters": "…",
 "generateDialogue": "…",
 "generateNpcChatSummary": {
  "Summary Guidance": "Write 2-3 concise sentences in third person past tense, as if narrating what happened in a story. Focus on key information exchanged and any notable moments.",
  "custom": ""
 },
 "generateNPCIntents": "…",
 "generateNewNPC": {
  "custom": ""
 },
 "generateNPCDetails": "…",
 "generateNPCUpdates": "…",
 "generateLocationDetails": {
  "custom": ""
 },
 "generateRegionDetails": {
  "custom": ""
 },
 "generateEncounters": {
  "custom": ""
 },
 "ItemGenerationAndUsage": {
  "custom": ""
 },
 "summarization": {
  "custom": ""
 },
 "generateLearnedAbilities": "…"
}
```
(Long values shortened to …; the full value is in this branch’s blank world, skeleton.json.)

### Shape

`{ [task]: { [section]: string } }`. Required (removing the whole setting is an error), but any task, section or default section may be removed. [validator 2026-12-21]

Limits (validator, all branches, 2026-12-08): [validator 2026-12-08]

- One section: 5,000 characters at publish (7,500 draft); in `generateNPCIntents` 8,000 (12,000). Code `game-state.limit.ai-instruction`. [validator 2026-12-21]
- One task total: table above; code `game-state.limit.ai-task-instructions`. Unknown tasks get 5,000 per section and 20,000 total. [validator 2026-12-21]
- Counted as compact JSON: a line break or `"` counts as 2; a task total includes section names. A 4,998-character section passed at publish, 4,999 failed. Blank `generateStory` measures 12,119. [validator 2026-12-21]
- Wrong types (a number, `null` or object as a section; a string as a task) are `game-state.schema.invalid-value`. [validator 2026-12-21]
- Task and section names are not checked: typos and new sections validate silently. `aiInstructions: {}`, an empty task and a missing default section all validate. [validator 2026-12-21]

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

Validated at draft and publish on prod, beta and alpha, merged into the blank world so every default section stayed (wiki ai-instructions example, 2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on private test worlds (Sept 2026 and prod v38 Dec 2026). [tested prod v38 2026-12] [retest due]

- **A new section added to `generateStory` is read**: a marker it asked for appeared in 5 of 13 replies (prod v38, 2026-12-09). **An unknown task is ignored**: a marker in `zqUnknownTask` never appeared in 13 replies. [tested prod v38 2026-12-09] [retest due]
- **`generateEncounters` `custom`** text reached the encounter writer: a marker at its top showed up in the story (Sept 2026). A region whose `basicInfo` called it dangerous got local trouble even when an encounter rule said otherwise. [tested 2026-09] [retest due]
- **`generateNPCUpdates`** output could only record a death, a relationship change or starting score, a rename, damage, healing, or a party join or leave; custom text could not make it change an NPC's text. [tested prod v38 2026-12-09] [retest due]
- **`generateCharacterBackground`**: the Generate button on the creator's Backstory step runs it; the stock prompt gave about two paragraphs; each creator draft allowed 10 generations. [tested prod v38 2026-12-09] [retest due]
- **`generateActionInfo`**: health deducted per turn followed the health resource's `usageInstructions`, not this task's wording. [tested prod v38 2026-12-09] [retest due]
- **Standing rules beat trigger notes** when they disagreed; put the exception into the standing rule. [tested prod v38 2026-12-09] [retest due]
- **Running games keep their original world text**; test changes in a new game. [tested prod v38 2026-12-09] [retest due]

Not tested yet: what the engine does when a default section is removed; each task's custom section in play except those above; `summarization`, `ItemGenerationAndUsage`, `generateLocationDetails` and `generateRegionDetails` effects. [not yet tested]

- Probe (POST /validate, prod, round 6, Dec 9, 2026): removing `generateStory.items`, emptying it, removing the whole `summarization` or `generateStory` task, and adding a custom `summarization` section all validate with no diagnostic. [validator 2026-12-09]

### Pitfalls

- **Counting characters as plain text.** Quotes and line breaks count twice; leave margin under 5,000 per section. [tested prod v38 2026-12-09] [retest due]
- **Draft passes, publish fails.** Draft limits are 1.5 times publish; write to publish limits. [validator 2026-12-21]
- **Typos in task names** do nothing and give no warning. [validator 2026-12-21]
- **Removing `aiInstructions`** is an error; emptying it is not. [validator 2026-12-21]
- **Trait narrative text** is a separate limit (6,000 total with the trait description); the narrator reportedly reads only the first 1,000 characters of `traitNarrativeEffects` (platform guidance, not measured by the wiki). [tested prod v38 2026-12-09] [retest due]
- **Leaks.** Prod fixed instructions leaking into story text on Dec 5. [tested prod]

### Branch notes

Same 17 tasks, default text, limits and validator answers on prod, beta and alpha (2026-12-08). Alpha's blank world is document version 39. Notes reached alpha or beta first: custom story limit 30,000 (Beta Aug 3), NPC Details 26,000 (Prod Aug 20, after Alpha Jul 31's 25,000), leak fixes (Alpha Nov 9/Dec 1, Beta Dec 3, Prod Dec 5). [validator 2026-12-08]

Evidence:
- Blank-world `aiInstructions` (17 tasks), three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/aiInstructions.json`).
- `POST /validate`: oversized custom section in each task, size boundaries, escapes, unknown tasks and sections, wrong types, Dec 8, 2026.
- Field survey, 2 real worlds per branch (36 tasks, 265 section strings).
- Patch notes: Beta Aug 3, Alpha Jul 31, Prod Aug 20, Prod Dec 5, Alpha Nov 9 and Dec 1, Beta Dec 3.
- Live play: Sept 2026 test worlds; prod v38 test world Dec 9, 2026 round 3 (new section marker 5 of 13, unknown task 0 of 13).
