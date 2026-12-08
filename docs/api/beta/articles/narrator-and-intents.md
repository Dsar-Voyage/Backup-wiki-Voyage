---
title: "Narrator instructions and NPC intents"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Official agent guide for each branch, game modes section, fetched 2026-12-08"
  - "Blank-world snapshot for each branch: aiInstructions sections and otherSettings.alwaysRunNPCIntents, 2026-12-08"
  - "Field survey of GameMode fields in 2 real worlds read through the production host, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Aug 3 and Aug 10, 2026), Alpha (Jul 29, Oct 14, Nov 17 and Dec 8, 2026), Production (Aug 12, Oct 19, Nov 17 and Nov 19, 2026)"
  - "Creator reports in community channels that NPC conversation improved when intents covered only combat, 2026"
  - "Live play in two large worlds after moving social behavior from NPC intents to the story and dialogue instructions, Dec 2026"
  - "Live play: frequency words and pet names in NPC records vs. a narrator rule against repetition, then pet names removed from about 165 records, Dec 2026"
  - "One run series comparing the same rule at the end and in the middle of the story instructions, Dec 2026"
  - "Story instructions reaching the 30,000-character save limit in testing, Dec 2026"
summary: "Where Voyage's AI instructions live, what NPC intents handle since the late-2026 changes, and how to word rules and NPC records so the narrator follows them."
---
Voyage runs several AI tasks each turn, and each one has its own instructions. The narrator writes the story. NPC intents plan what NPCs try to do. Private chat writes an NPC's replies. Knowing which task reads which text tells you where a rule belongs.

## Where the instructions live

World-wide instructions sit in `initialGameState.aiInstructions`. Each task has default sections plus a `custom` field. These are the ones that shape NPC behavior, with their sections in the blank world:

| Task | What it writes | Default sections |
| --- | --- | --- |
| `generateStory` | The story each turn | How to Use the Narrator, Turn Structure, Turn Boundaries and Endings, Player Agency, Combat Narration, Victory and Downtime, Character Behavior, Style Principles |
| `generateDialogue` | Private chat replies; its default text treats the exchange as a text chat | Style, Tone, and Length |
| `generateNPCIntents` | NPC action plans | `core_principles`, `when_to_generate`, `what_is_not_action`, `description_economy`, `summary_established_beats`, `action_format`, `story_driver`, `combat_tactics` |
| `generateNPCUpdates` | Relationship and party changes | `relationship_initialization`, `relationship_change_updates`, `party_management` |
| `generateNPCDetails` | Text for NPCs created in play | Includes `basic_info`, `personality`, `style`, `hidden_info` |

Per the August 2026 beta notes, you can edit these sections. The runtime context and the structured output stay engine-owned.

Game modes add per-mode text. The agent guide says a GameMode's `instructions` guide story generation while the mode is active, `npcIntentInstructions` guides NPC behavior planning, and `askTheNarratorPrompt` guides the narrator's answers. Patch notes from August 2026 cap `npcIntentInstructions` at 5,000 characters.

## What NPC intents handle now

Through late 2026, Voyage moved ordinary NPC behavior from intents to the narrator:

- **October 14, 2026 (alpha):** intents focus on real combat, not conversations, travel, healing, buffs, threats, or consensual sparring. Combat tactics are editable in `aiInstructions.generateNPCIntents.combat_tactics`.
- **October 19, 2026 (production):** ordinary interactions outside combat are handled through the story. NPCs can still start fights.
- **November 17, 2026 (production):** in newly created worlds, the narrator guides NPCs outside combat instead of a separate intents pass each turn, which makes turns faster. An "Always Run NPC Intents" setting in Studio's Other Settings changes this.

That setting is `otherSettings.alwaysRunNPCIntents`, and it is `false` in the blank world. Alpha's notes say it starts off in new worlds and remixes but on in existing worlds. You can change it before a game starts, not during play. If your world is older, check it.

The default `when_to_generate` text matches this. When no fight is underway and no NPC attacks now, the intents task returns an empty list. A fight that ended does not carry on just because there was combat last turn. So after a fight, empty intents are expected, not a bug.

## Put social behavior in the story instructions

Creators reported in community channels that NPC conversation improved when intents covered only combat. Our own testing agreed. In December 2026, two large worlds moved every social and relationship rule out of their intents instructions and into the story instructions, with chat-specific rules in the dialogue instructions. Intents kept only combat and immediate danger. NPC talk became livelier and more consistent in both worlds.

Put how NPCs talk, flirt, hold grudges, or warm up to the player in `generateStory` (and `generateDialogue` for private chat). Keep `generateNPCIntents` and `npcIntentInstructions` for fighting.

## Record wording beats narrator rules

The story model reads an NPC's record closely, and it applies frequency words literally. In December 2026 testing, a record that said a character "says sorry more often than yes" produced "sorry" on almost every line. A general narrator rule against repetition lost to that wording.

Named words and catchphrases did the same. One pet name in a record showed up on 12 of 14 turns. After we removed pet names and catchphrases from the Speaking Style text of about 165 NPC records, that pet name dropped to 0 of 14 turns.

Speaking Style is a labeled line the default NPC instructions write into `basicInfo`, so many records have one. If a record names a word, expect the model to repeat it. Describe the habit, and leave the token out:

```text
Avoid:  Speaking Style: Says "sorry" more often than "yes" and calls everyone "little star".
Better: Speaking Style: Soft-spoken and quick to apologize; she hedges before agreeing and warms to people slowly.
```

The same rule holds the other way. Fixed record text beats a contradicting per-turn note, and private chat reads the record but not storage or trigger story notes. See [NPC records](../engine/npc-records.md).

## Length and placement

- **Size caps.** Patch notes from July and August 2026 allow story instructions up to 30,000 serialized characters. Our story instructions hit that cap in testing, so budget for it. `npcIntentInstructions` is capped at 5,000 characters.
- **Long text.** Alpha's December 8, 2026 notes say longer world instructions now reach the AI without losing middle sections as often, but very long instructions can still be shortened. Keep critical rules short and easy to find.
- **Position.** In one run series in December 2026, a rule placed at the end of the story instructions held better than the same rule in the middle. That is one observation, not a law, but it costs nothing to try.

Rules can also leak into the story. Phrase them as background facts, and never put example values in them. See [Getting reliable behavior from the narrator](../engine/narrator-reliability.md).

## Summary

- Instructions live in `initialGameState.aiInstructions`: `generateStory` for the narrator, `generateDialogue` for private chat, `generateNPCIntents` for NPC action plans. Game modes add `instructions` and `npcIntentInstructions`.
- Since late 2026, intents handle combat. `otherSettings.alwaysRunNPCIntents` is off in new worlds and may be on in older ones. Empty intents after a fight are expected.
- In our December 2026 tests, social and relationship rules worked better in the story and dialogue instructions than in intents.
- The model repeats words a record names. Describe speaking habits in Speaking Style; do not quote catchphrases, pet names, or frequency words.
- Story instructions save up to 30,000 characters. Keep key rules short, and try placing them at the end.

**Read more:** [NPC records](../engine/npc-records.md), [Getting reliable behavior from the narrator](../engine/narrator-reliability.md).
