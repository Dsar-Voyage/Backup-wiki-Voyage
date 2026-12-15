---
title: "Narrator instructions and NPC intents"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Dec 9 and Dec 11, 2026), NPC Intents in new and existing games"
  - "Official agent guide for each branch, game modes section, fetched 2026-12-08"
  - "Blank-world snapshot for each branch: aiInstructions sections and otherSettings.alwaysRunNPCIntents, 2026-12-08"
  - "Field survey of GameMode fields in 2 real worlds read through the production host, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Aug 3, Aug 10 and Dec 4, 2026), Alpha (Jul 29, Sep 5, Oct 14, Nov 16 and Dec 7, 2026), Production (Aug 12, Sep 14, Oct 19, Nov 17, Nov 19 and Dec 5, 2026)"
  - "Blank-world entities on each branch: nine recurring social triggers, each an action condition plus a story effect, 2026-12-08"
  - "Creator reports in community channels that NPC conversation improved when intents covered only combat, 2026"
  - "Live play in two large worlds after moving social behavior from NPC intents to the story and dialogue instructions, Dec 2026"
  - "Live play: frequency words and pet names in NPC records vs. a narrator rule against repetition, then pet names removed from about 165 records, Dec 2026"
  - "One run series comparing the same rule at the end and in the middle of the story instructions, Dec 2026"
  - "Story instructions reaching the 30,000-character save limit in testing, Dec 2026"
  - "Cross-checked 2026-12-08 against AI task instructions (section and task limits counted as JSON), Game modes (mode text overriding world rules) and Narrative events (Beta, July 7 notes: beats guide the storyteller and NPC intents)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), NPC Intents setting followed in existing games, long world instructions, starter social triggers fix"
summary: "Where Voyage's AI instructions live, what NPC intents handle since the late-2026 changes, and how to word rules and NPC records so the narrator follows them."
---
Voyage runs several AI tasks each turn, and each one has its own instructions. The narrator writes the story. NPC intents plan what NPCs try to do. Private chat writes an NPC's replies. Knowing which task reads which text tells you where a rule belongs.

## Where the instructions live

World-wide instructions sit in `initialGameState.aiInstructions`. Each task has default sections plus a `custom` field. These are the ones that shape NPC behavior, with their sections in the blank world (all 17 tasks and their size limits are in [AI task instructions and generation settings](ai-instructions.md)):

| Task | What it writes | Default sections |
| --- | --- | --- |
| `generateStory` | The story each turn | How to Use the Narrator, Turn Structure, Turn Boundaries and Endings, Player Agency, Combat Narration, Victory and Downtime, Character Behavior, Style Principles |
| `generateDialogue` | Private chat replies; its default text treats the exchange as a text chat | Style, Tone, and Length |
| `generateConversationStarters` | The short openers offered when a player starts a chat | Conversation Starter Guidance |
| `generateNpcChatSummary` | The summary written when a chat ends | Summary Guidance |
| `generateNPCIntents` | NPC action plans | `core_principles`, `when_to_generate`, `what_is_not_action`, `description_economy`, `summary_established_beats`, `action_format`, `story_driver`, `combat_tactics` |
| `generateNPCUpdates` | Relationship and party changes ([how scores move](factions-and-lore.md#how-scores-move-in-play)) | `relationship_initialization`, `relationship_change_updates`, `party_management` |
| `generateNPCDetails` | Text for NPCs created in play | Includes `basic_info`, `personality`, `style`, `hidden_info` |

Per the August 2026 beta notes, you can edit these sections. The runtime context and the structured output stay engine-owned. Conversation starters, chat replies and the end-of-chat summary became editable in [Alpha, September 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545911764300861591) and [Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568). The blank world's starter guidance asks for very short openers, ideally under 38 characters, grounded in the last few turns; the summary guidance asks for 2-3 sentences in third person past tense.

Game modes add per-mode text. The agent guide says a GameMode's `instructions` guide story generation while the mode is active, `npcIntentInstructions` guides NPC behavior planning, and `askTheNarratorPrompt` guides the narrator's answers. Patch notes from August 2026 cap `npcIntentInstructions` at 5,000 characters. Mode text can override your world-wide rules, so check it first when NPCs ignore a rule; see [Game modes and difficulty](game-modes.md#mode-text-overrides-your-world-wide-rules).

## What NPC intents handle now

Through late 2026, Voyage moved ordinary NPC behavior from intents to the narrator:

- **October 14, 2026 (alpha):** intents focus on real combat, not conversations, travel, healing, buffs, threats, or consensual sparring. Combat tactics are editable in `aiInstructions.generateNPCIntents.combat_tactics`.
- **October 19, 2026 (production):** ordinary interactions outside combat are handled through the story. NPCs can still start fights.
- **November 17, 2026 (production):** in newly created worlds, the narrator guides NPCs outside combat instead of a separate intents pass each turn, which makes turns faster. An "Always Run NPC Intents" setting in Studio's Other Settings changes this.
- **December 9, 2026 (beta):** new and existing games follow the world's NPC Intents setting for whether NPCs plan their actions every turn or only in combat ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)).
- **December 11, 2026 (beta):** in existing games, NPCs outside combat no longer get their own planned actions each turn. The narrator decides what they do, as in new games ([Beta, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1581102741907050588)).
- **December 15, 2026 (production):** both beta changes reached production in one release. Games follow the world's NPC Intents setting, and in existing games NPCs outside combat stop planning their own actions each turn; the narrator handles them, as in new games ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).

That setting is `otherSettings.alwaysRunNPCIntents`, and it is `false` in the blank world. Alpha's notes say it starts off in new worlds and [remixes](mods-and-remixes.md#remixes) but on in existing worlds. You can change it before a game starts, not during play. If your world is older, check it.

The default `when_to_generate` text matches this. When no fight is underway and no NPC attacks now, the intents task returns an empty list. A fight that ended does not carry on just because there was combat last turn. So after a fight, empty intents are expected, not a bug. The beats of an active [narrative event](narrative-events.md) also guide NPC intents, according to the notes.

NPCs that took no action during a turn were also a bug in some cases. [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037) reduced cases where NPCs took no action during a turn, along with characters who appeared in the story but not in the scene; beta lists the same fix ([Beta, December 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578587222721175732)). If players report idle NPCs, ask which branch they play on. Missing scene characters are covered in [When a party member or companion is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html).

## Put social behavior in the story instructions

Creators reported in community channels that NPC conversation improved when intents covered only combat. Our own testing agreed. In December 2026, two large worlds moved every social and relationship rule out of their intents instructions and into the story instructions, with chat-specific rules in the dialogue instructions. Intents kept only combat and immediate danger. NPC talk became livelier and more consistent in both worlds.

Put how NPCs talk, flirt, hold grudges, or warm up to the player in `generateStory` (and `generateDialogue` for private chat). Keep `generateNPCIntents` and `npcIntentInstructions` for fighting.

### The starter social triggers

New Studio worlds come with ready-made triggers for social moments such as celebrations, banter, apologies, greetings and heartfelt conversations ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). The blank world on prod, beta and alpha has nine of them, with ids such as `social_npc_greeting_or_introduction` and `social_npc_apology_and_repair`. Each is recurring, has one `action` condition that describes the player's social move, and one `story` effect that tells the narrator how friendly NPCs respond. Existing worlds keep their own triggers ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)).

They are ordinary triggers, so you can edit or remove them. In new blank worlds they used to lose their names and effects after a save and reopen, which could block saving or Check Rating. That is fixed on all three branches ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Because they use an `action` condition, they run in the planning phase; see [Trigger phases](trigger-phases.md).

## Record wording beats narrator rules

The story model reads an NPC's record closely, and it applies frequency words literally. In December 2026 testing, a record that said a character "says sorry more often than yes" produced "sorry" on almost every line. A general narrator rule against repetition lost to that wording.

Named words and catchphrases did the same. One pet name in a record showed up on 12 of 14 turns. After we removed pet names and catchphrases from the Speaking Style text of about 165 NPC records, that pet name dropped to 0 of 14 turns.

Speaking Style is a labeled line the default NPC instructions write into `basicInfo`, so many records have one. If a record names a word, expect the model to repeat it. Describe the habit, and leave the token out:

```text
Avoid:  Speaking Style: Says "sorry" more often than "yes" and calls everyone "little star".
Better: Speaking Style: Soft-spoken and quick to apologize; she hedges before agreeing and warms to people slowly.
```

The same rule holds the other way. Fixed record text beats a contradicting per-turn note, and private chat reads the record but not storage or trigger story notes. See [NPC records](npc-records.md).

## Length and placement

- **Size caps.** Patch notes from July and August 2026 allow story instructions up to 30,000 serialized characters. Our story instructions hit that cap in testing, so budget for it. `npcIntentInstructions` is capped at 5,000 characters. Each section is also capped, and text is counted as JSON (line breaks and quotes count twice); see [AI task instructions](ai-instructions.md#how-instruction-text-is-shaped-and-measured).
- **Long text.** Long world instructions could lose sections from the middle before they reached the AI. The fix is listed for alpha ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)), beta ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)) and production ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)), but all three notes add that very long instructions can still be shortened. Keep critical rules short and easy to find.
- **Position.** In one run series in December 2026, a rule placed at the end of the story instructions held better than the same rule in the middle. That is one observation, not a law, but it costs nothing to try.

Rules can also leak into the story. Phrase them as background facts, and never put example values in them. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

## Summary

- Instructions live in `initialGameState.aiInstructions`: `generateStory` for the narrator, `generateDialogue` for private chat, `generateNPCIntents` for NPC action plans. Game modes add `instructions` and `npcIntentInstructions`.
- Since late 2026, intents handle combat. `otherSettings.alwaysRunNPCIntents` is off in new worlds and may be on in older ones; since December 15, 2026, existing games on every branch follow it too. Empty intents after a fight are expected.
- In our December 2026 tests, social and relationship rules worked better in the story and dialogue instructions than in intents.
- The model repeats words a record names. Describe speaking habits in Speaking Style; do not quote catchphrases, pet names, or frequency words.
- Story instructions save up to 30,000 characters. Keep key rules short, and try placing them at the end.
- Chat openers and end-of-chat summaries have their own editable sections, `generateConversationStarters` and `generateNpcChatSummary`.
- New worlds start with nine recurring social triggers (an `action` condition plus a `story` note each) that you can edit or remove.

**Read more:** [AI task instructions and generation settings](ai-instructions.md), [Game modes and difficulty](game-modes.md), [Factions, NPC types, lore and relationships](factions-and-lore.md), [Narrative events](narrative-events.md), [NPC records](npc-records.md), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html), [Trigger phases](trigger-phases.md), [Combat damage](combat-damage.md), [Advanced narrator techniques](advanced-narrator-techniques.md).
