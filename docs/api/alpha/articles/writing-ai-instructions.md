---
title: "Writing the AI task instructions"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Official blank world for each branch: initialGameState.aiInstructions (17 tasks and their default text), fetched 2026-12-08"
  - "POST /validate on the starter world, draft and publish, prod, beta and alpha, 2026-12-08 (size limits, unknown tasks and sections; see AI task instructions and generation settings) and 2026-12-09 (the custom sections in the example on this page)"
  - "POST /validate on prod, 2026-12-09: removing a default section, emptying it, removing the whole summarization or generateStory task, and adding a custom section to summarization all validated with no diagnostic"
  - "Live play on a private production test world (engine v38), round 3, Dec 9, 2026: a marker asked for by a new generateStory section appeared in 5 of 13 replies; a marker asked for by an unknown task never appeared in 13"
  - "Live play in test worlds, Sep-Dec 2026: an encounter marker, the character-creator Generate button, NPC update output, standing rules versus trigger notes, running games keeping their world"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed"
summary: "What each AI task in aiInstructions steers, how to write and test your own sections, which tasks we have seen respond to custom text, and which are still untested."
---
Every Voyage world carries the instructions its AI tasks read: one task for the story, one for the opening, one for NPC chat, one for memory, and so on. You can add your own text to each. This page is about writing that text and checking that it works. The size limits, the default text and the other generation settings are listed in [AI task instructions and generation settings](ai-instructions.md).

## How the text is organized

`initialGameState.aiInstructions` holds 17 tasks. Each task is a map of named sections, and every section is a string. A blank world gives every task an empty `custom` section next to the sections Voyage wrote. You can edit those default sections too, while "runtime-generated context and structured output mechanics remain engine-owned" ([Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461)).

What the validator enforces, the same on all three branches (details in the [reference](ai-instructions.md#how-instruction-text-is-shaped-and-measured)):

- A section may hold 5,000 characters at publish (8,000 in `generateNPCIntents`). Drafts allow 1.5 times as much, so a draft can save text that will not publish.
- Each task has a total: 30,000 for `generateStory`, 40,000 for `generateNPCIntents`, 26,000 for `generateNPCDetails`, 24,000 for `generateNPCUpdates` and 20,000 for the rest, at publish.
- Text is counted as JSON. A line break or a `"` counts as 2 characters, and section names count toward the task total.
- Task and section names are not checked. A misspelled task validates, and in play it did nothing (below).
- Removing is allowed. Removing a default section, emptying it, or removing all of `summarization` or `generateStory` validated with no diagnostic on prod. What the engine does without a default section is not yet tested, so prefer adding to `custom` over deleting Voyage's text.

## What we have seen work

Our tests use markers: an instruction asks for a harmless, distinctive detail, and a tester counts how often it shows up. This is what the markers showed:

| Where the instruction was | What happened | When |
| --- | --- | --- |
| A new section added to `generateStory` | The marker appeared in 5 of 13 replies, usually as part of the scene | Prod, v38, December 2026 |
| A task name the engine doesn't know (`zqUnknownTask`) | The marker never appeared in 13 replies | Same test |
| The top of `generateEncounters` → `custom` | The marker showed up in the story | September 2026 |

Two lessons came out of this. A section you add is read, but "mention X" is treated as a detail, not as a rule for every turn; if something must happen every time, write it as a rule and test it. And a misspelled task name is silently ignored, so copy task names exactly from the table below.

Other findings from our test worlds:

- **Running games keep their world.** Games already in progress kept the instructions they started with. Test every change in a new game.
- **Standing rules beat trigger notes.** When a `generateStory` rule and a trigger's story note disagreed, the standing rule won. Put the exception into the standing rule.
- **Region text can beat an encounter rule.** A region whose `basicInfo` called it dangerous got local trouble even when an encounter rule said otherwise.
- **Some tasks can only do certain things.** `generateNPCUpdates` output could record a death, a relationship change, a rename, damage, healing or a party change. Custom text could not make it rewrite an NPC's description.
- **Players pick the model.** Your instructions run on whichever story and character models the player chooses ([What players control](player-settings.md#ai-models-and-images)). Test key moments on more than one model.

## How to test one of your sections

1. Add one instruction to one section, asking for something harmless and easy to spot (an object, a color, a phrase) that nothing else in the world mentions.
2. Add the same request, with a different marker, somewhere you expect it to be ignored, such as a task name that doesn't exist. This is your control.
3. Validate at both stages, save, and start a new game.
4. Play ordinary turns that should reach that task (chat with an NPC for chat tasks, travel to a new place for detail tasks). Count the replies that show each marker.
5. Remove the markers when you are done.

A count beats a single sighting. 5 of 13 tells you the section is read but not obeyed every turn; 0 of 13 next to a working control tells you the section is not reached.

## The tasks one by one

"What it steers" comes from the default text and the patch notes. "Tested" means a marker or another play test showed the task reading custom text; "untested" means no play evidence yet.

| Task | What it steers | Tested? |
| --- | --- | --- |
| `generateStory` | The story each turn | Yes (marker, December 2026) |
| `generateInitialStart` | The opening scene of a new game | Untested |
| `generateDialogue` | NPC chat replies | Untested by marker |
| `generateConversationStarters` | Suggested openers in NPC chat | Untested |
| `generateNpcChatSummary` | The summary written when a chat ends | Untested |
| `generateNPCIntents` | NPC action plans, mostly combat | See [Narrator and intents](narrator-and-intents.md) |
| `generateNPCDetails` | Text for NPCs the game fills in | Untested by marker |
| `generateNPCUpdates` | Relationship and party changes | Limits tested (above) |
| `generateNewNPC` | No source describes it | Untested |
| `generateLocationDetails` | Details for locations the game generates | Untested |
| `generateRegionDetails` | Details for regions the game generates | Untested |
| `generateEncounters` | Travel encounters | Yes (marker, September 2026) |
| `ItemGenerationAndUsage` | How items are found and used | See [Items](items.md) |
| `summarization` | Story memory | Untested |
| `generateCharacterBackground` | Backstory and portrait prompt in the creator | The Generate button runs it (October 2026) |
| `generateActionInfo` | How actions are rated, including attack impact | See [Damage and healing](combat-damage.md) |
| `generateLearnedAbilities` | Abilities learned in play | See [Progression](progression.md) |

### generateInitialStart

The default sections, Opening Structure and Style Principles, ask for a short scene-setting beat, then an active, dialogue-driven scene, and say to stop and let the player act once the scene is set. A story start's own `storyStart` text describes the specific opening; this task describes how every opening is written. A fixed opening (`authoredOpening`) skips generation altogether ([Story starts and openings](story-starts.md#fixed-openings)). Use `custom` for rules that hold for every start in your world, such as how the first scene should end.

### generateConversationStarters and generateNpcChatSummary

Creators can customize Conversation Starters, NPC Chat Replies and NPC Chat Summary ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). The default starter guidance asks for very short openers, "ideally under 38 characters", grounded in the current scene. The default summary asks for 2 to 3 sentences in third person, past tense. A custom line for starters works best as a topic rule ("one opener about the harbor"); a custom line for summaries as a "keep this" rule (promises, debts, names). Neither is tested yet.

### generateLocationDetails, generateRegionDetails and generateNewNPC

These three have only an empty `custom` section by default. The patch notes connect the detail tasks to generating NPC, location and region details, and say empty creative seed or archetype sections no longer make them fail ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)). No source describes what triggers `generateNewNPC`. Write short, concrete rules about what generated places and people in your world are like, and check them with a marker on a place or NPC the game creates.

### summarization

This is "Story Memory" in Studio's Advanced AI Tasks. Its custom text guides how the AI summarizes recent and past story ([Beta, June 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512601707299733554)). It has no default sections. Ask it to keep what your world depends on: debts, promises, names, dates. Whether that keeps those details alive longer in play is not yet tested; see [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html) for what did work for dates.

## Example

These custom sections, merged into the blank world's tasks with the starter world's records, validated at the draft and publish stages on prod, beta and alpha on 2026-12-09. They show the shape and a style of instruction. They have not been tested in play.

```json
{
  "aiInstructions": {
    "generateInitialStart": {
      "custom": "Open on a concrete task the player can act on in the first reply."
    },
    "generateConversationStarters": {
      "custom": "Offer one opener about the harbor and one about the NPC's own work."
    },
    "generateNpcChatSummary": {
      "custom": "Note any promise made in the chat, with who made it."
    },
    "generateLocationDetails": {
      "custom": "New places on the coast are built on stilts above the marsh."
    },
    "generateRegionDetails": {
      "custom": "New regions name one danger and one thing worth trading."
    },
    "generateNewNPC": {
      "custom": "New NPCs on the coast work with boats, nets or salt."
    },
    "summarization": {
      "custom": "Keep every debt and promise in the summary, with names."
    }
  }
}
```

In a full-document save, a task you send with only `custom` replaces the whole task and drops Voyage's default sections, and the validator does not warn. Merge your sections into the downloaded task instead.

## Instruction text outside aiInstructions

- **The narrator style and world background** sit in `narratorStyle` and `storySettings`, counted as plain characters ([reference](ai-instructions.md#generation-settings)).
- **Game modes** carry `instructions`, `npcIntentInstructions` and `askTheNarratorPrompt` ([Game modes and difficulty](game-modes.md)).
- **Trait narrative effects** reach the narrator for characters who hold the trait; keep rules early ([Designing traits](designing-traits.md#narrative-effects-and-the-1-000-character-read)).
- **Story notes from triggers** add one-turn instructions ([Trigger recipes](trigger-recipes.md)).

## Not yet tested in play

- Custom text in `generateInitialStart`, `generateConversationStarters`, `generateNpcChatSummary`, `generateLocationDetails`, `generateRegionDetails`, `generateNewNPC` and `summarization`.
- What the engine does when a default section is removed.
- Marker tests for `generateDialogue` and `generateNPCDetails`.

## Summary

- `aiInstructions` has 17 tasks of named string sections. Add your text to `custom` or to a new section, and keep Voyage's defaults.
- 5,000 characters per section at publish (8,000 for NPC intents), counted as JSON; drafts allow more than publish.
- A misspelled task is accepted by the validator and ignored in play. A new `generateStory` section is read, but a "mention X" request appeared in only 5 of 13 replies.
- Test with markers and a control, in a new game, counting replies.
- Only `generateStory` and `generateEncounters` have marker evidence so far; the other tasks are untested.

**Read more:** [AI task instructions and generation settings](ai-instructions.md), [Narrator instructions and NPC intents](narrator-and-intents.md), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html), [Story starts and openings](story-starts.md), [Limits](limits.md), [Advanced narrator techniques](advanced-narrator-techniques.md).
