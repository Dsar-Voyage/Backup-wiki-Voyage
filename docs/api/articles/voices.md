---
title: "Voices and voice tags"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 11, 2026), voice names in components.Name.name"
  - "Official agent guide for each branch, world voices section, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production 2.64.0 (Dec 5, 2026), Beta 2.64.0 (Dec 4, 2026), Alpha (Dec 3 and Dec 7, 2026)"
  - "Starter world WorldVoice record and validator probes on production, 2026-12-08"
  - "Field survey of WorldVoice fields in 2 real worlds read through the production host, 2026-12-08"
  - "Creator report that Voyage voices are Inworld TTS 1.5 voices, matched against Inworld's public voice descriptions, Oct 2026"
  - "Live play in one large world: a character re-voiced after the first tag sounded too raspy, Oct 2026"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-08: a World Voice with tags, with tags as a string, with an exact: voiceTag, and with wrong-typed effects (the validator prints each effect's type); a semitones value of 999 and speed 50 on prod"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the two World Voices on this page with the name in Name.name validated at draft and publish with 0 errors and 0 warnings; a voice with the old label field failed on all three (\"WorldVoice requires Name.\", game-state.entity.invariant, plus an unknown-field warning for label), as did an empty WorldVoice; tags as a string, exact: in voiceTag, a missing worldVoiceId and speed 50 with semitones 999 gave the same answers as on 2026-12-08; Beta patch notes of December 14, 2026 (2.67.0)"
summary: "How Voyage picks a character's voice: World Voice records, the voiceTag that names a base voice, and the voice changes in the December 2026 patch notes."
---
Voyage speaks character dialogue with voices from Inworld's text-to-speech service. In a world, you define reusable voices as World Voice records and assign them to characters. Each World Voice's `voiceTag` names the base voice, and its other fields shape delivery and playback.

## What a World Voice holds

A World Voice is an entity with a `WorldVoice` component and a `Name` component. Since Voyage 2.67 the display name sits in `Name.name`, not in `WorldVoice` ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)); on December 15, 2026 the agent guides of all three branches list `Name` as required for `WorldVoice`. The official agent guide describes these fields:

| Field | What it does |
| --- | --- |
| `Name.name` | The display name of the voice, in the `Name` component. It was `WorldVoice.label` before 2.67. |
| `voiceTag` | Matches a base voice by description from Voyage's curated cast. |
| `instructions` | Optional. Customizes delivery. |
| `speed` | Optional. Customizes delivery. |
| `effects` | Optional. Customizes playback. |
| `exposeInCharacterCreation` | Set to `true` to offer the voice in the player voice picker. |

To give a character a voice, set the NPC's or premade character's `worldVoiceId` to the World Voice's entity id.

Here is the World Voice from our starter world, which validated at the draft and publish stages on prod, beta and alpha on December 15, 2026:

```json
"voic0001": {
  "id": "voic0001",
  "components": {
    "WorldVoice": {
      "voiceTag": "warm older woman, coastal accent"
    },
    "Name": { "name": "Innkeeper" },
    "Template": {}
  }
}
```

The validator needs the name. A voice that still has `label` instead of `Name` failed at draft on all three branches on December 15, 2026 with `game-state.entity.invariant` ("WorldVoice requires Name.") and the warning `game-state.schema.unknown-field` ("Unknown field 'label' is not defined by the current GameState schema and may have no effect."). An empty `WorldVoice` with no `Name` failed the same way; it had validated on December 8, before 2.67. The rest is lenient: a `worldVoiceId` that pointed at a missing id drew only a warning (`game-state.invariant.invalid-reference`), so the world still validated.

## Voice tags are Inworld voices

Voyage's voices are Inworld TTS voices (version 1.5, as reported in October 2026), and each `voiceTag` names one of them by a short description. Voyage has not published which tag maps to which Inworld voice. The matches below come from comparing the tag descriptions with Inworld's public voice descriptions; treat them as likely, not confirmed.

| Voice tag description | Likely Inworld voice |
| --- | --- |
| male goblin chaotic | Snik (a hoarse goblin voice) |
| male commanding gruff narrator | Hades |
| male gravelly elderly | Theodore |
| male deep gravelly british | Ronald |
| male commanding resonant british | Rupert |
| male sinister ominous | Victor |
| male sly manipulative | Malcolm |
| male commanding intense | Sebastian |
| male monster growly | Mortimer |
| male deep raspy | Damon |
| male young charismatic | Avery (youthful, performative) |
| female posh british | Wendy |
| female young friendly british | Olivia |
| female harsh commanding | Veronica |
| female sly smooth | Victoria or Miranda |
| female soft flirtatious | Selene |
| female deep controlled | Bianca |
| female melodic bright | Julia or Hana |

Pick tags by how they sound, not only by their words. In one large world, a human character on the "male goblin chaotic" voice sounded too raspy. Moving the character to "male young charismatic" with the pitch raised by 2 fixed it.

## Shaping delivery and playback

Inworld's TTS 1.5 offers a choice of voice, a speaking rate, and a fixed set of inline markups. It does not take free-text style directions. How Voyage uses a World Voice's `instructions` is not documented, so the dependable levers are the base `voiceTag`, `speed`, and the playback `effects`.

These `effects` fields appeared in the 2 real worlds of our field survey. The validator's type for each effect shows the same fields, as far as its message goes before it is cut off (only `eq` is cut short):

| Effect | Fields seen |
| --- | --- |
| `pitch` | `enabled`, `semitones` |
| `reverb` | `enabled`, `mix`, `space` (values seen: `room`, `hall`, `cavern`) |
| `echo` | `enabled`, `delayMs`, `feedback`, `mix` |
| `eq` | `enabled`; bands `highPass` and `lowPass` (`enabled`, `frequency`), `lowShelf` and `highShelf` (`enabled`, `frequency`, `gainDb`), `bell1` and `bell2` (`enabled`, `frequency`, `gainDb`, `q`) |
| `distortion` | `enabled`, `drive` |
| `output` | `enabled`, `gainDb`, `compressor` (a boolean) |

The validator checks types, not ranges. Every field it shows is a boolean or a number, except `reverb.space`, which must be `room`, `hall` or `cavern`. A `pitch.semitones` of 999 and a `speed` of 50 both validated at publish on prod, so the validator will not tell you a value is too large. What ranges the player's audio honors is untested.

Players can switch to Gemini TTS in their own settings. World Voice settings do not adjust Gemini voices.

## Changes in December 2026

Two releases changed how voices are picked. The notes below are quoted verbatim from Voyage's patch notes.

**Production and Beta 2.64.0** ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037), [Beta, December 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578587222721175732)):

> "Creators can now add tags to a World Voice (for example, "dwarf" or "dwarf" and "female"), and characters generated during play who match those tags will automatically speak with that voice."

The same release fixed a voice mix-up:

> "Fixed an issue where characters could be given a mismatched voice, such as a goblin voice for a human, in worlds with many characters."

**Alpha, December 3, 2026** ([Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915)):

> "Add `tags` to your `worldVoices` entries to help new characters get a matching voice from their first line. Existing characters keep their voices."

**Alpha, December 7, 2026** ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)):

> "Creators can use `exact: <description>` in a World Voice's `voiceTag` to give every character who uses it the same base voice."

**Alpha, December 11, 2026** ([Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369)): custom voice names go in `components.Name.name` in Studio JSON and the Creator API, and renaming a voice carries over when saves sync with the world.

**Beta 2.67.0, December 14, 2026** ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)): voices, with world lore, narrative events, trait categories, skills and resources, "now use the same file format as places and factions," and existing worlds and saves convert automatically. On December 15 the production validator wanted the same shape; see [Record names live in Name and Description](save-a-world.md#record-names-live-in-name-and-description).

The alpha note names the field: `tags` on a World Voice (`worldVoices` is the older section name; in the entity layout that is the `WorldVoice` component). The production and beta notes describe the same feature without naming the field. The agent guide snapshots from 2026-12-08 do not describe `tags` or the `exact:` form yet.

The validator already knows the field on all three branches. Its type for `WorldVoice` includes an optional `tags: Array<string>`. This World Voice, with an NPC that uses it, validated at draft and publish on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings:

```json
"voic0002": {
  "id": "voic0002",
  "components": {
    "WorldVoice": {
      "voiceTag": "male deep raspy",
      "tags": ["dwarf", "female"]
    },
    "Name": { "name": "Dwarf" },
    "Template": {}
  }
},
"npc00002": {
  "id": "npc00002",
  "components": {
    "NPC": {
      "name": "Brokk",
      "basicInfo": "A dwarf smith.",
      "currentLocation": "loc00001",
      "currentArea": "area0001",
      "worldVoiceId": "voic0002",
      "type": "ntyp0001"
    }
  }
}
```

On alpha since December 22, 2026, and on beta since December 24 (revision 30), an NPC's `voiceTag` and `worldVoiceId` sit in a `Voice` component on the same entity ([NPC fields on alpha](npc-records.md#on-alpha-npc-fields-are-components)).

`"tags": "dwarf"` (a string, not a list) fails with `game-state.schema.invalid-value`. A `voiceTag` of `"exact: male deep raspy"` validated on all three branches too, but it is an ordinary string to the validator, so that shows nothing about the `exact:` behavior. The notes announce `exact:` on alpha only, as of December 7, 2026. We have not tested either feature in play, so we can't say how tags are matched to new characters.

## Summary

- A World Voice has a name in `Name.name` (`label` before 2.67 now fails validation) and a `voiceTag`, plus optional `instructions`, `speed`, and `effects`; assign it with an NPC's or premade character's `worldVoiceId`, and set `exposeInCharacterCreation: true` to offer it to players.
- Voice tags name Inworld TTS voices by description. The tag-to-voice matches above are likely, not confirmed, so listen before you commit to a tag.
- Inworld's TTS 1.5 takes no free-text style directions, so rely on `voiceTag`, `speed`, and the playback `effects` (`pitch`, `reverb`, `echo`, `eq`, `distortion`, `output`).
- Since 2.64.0 on production and beta, World Voice tags give matching characters generated in play that voice, and a mismatched-voice bug in worlds with many characters was fixed. The field is `tags`, a list of strings; the validator accepts it on all three branches. How tags match characters in play is untested.
- On alpha since December 7, 2026, `exact: <description>` in a `voiceTag` gives every character who uses the voice the same base voice.
- The validator checks the playback `effects` for types only; `reverb.space` must be `room`, `hall` or `cavern`.

**Read more:** [Voice tag list](voice-tags.md), [Music and audio](music-and-audio.md), [Character creation](character-creation.md), [What players control](player-settings.md), [WorldVoice](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/WorldVoice.html).
