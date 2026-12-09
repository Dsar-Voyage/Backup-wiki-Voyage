---
title: "Voice tag list"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Official agent guide for each branch, Game modes and world voices section, fetched 2026-12-08 (voiceTag matches a base voice by description from Voyage's curated cast)"
  - "Official OpenAPI contract for each branch, fetched 2026-12-08: no list of voice tags"
  - "Field survey of 2 real worlds read through the production host, 2026-12-08: voiceTag values on NPC, PremadeCharacter and WorldVoice records (53 distinct values in the gender-plus-descriptors form, plus one free-text value); the same 53 values read through the beta and alpha hosts"
  - "POST /validate on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: voiceTag on an NPC, on a premade character, on an NPC that also has a worldVoiceId, and a World Voice offered in character creation; the starter World Voice's free-text tag (2026-12-08)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 25, Sep 28, Oct 5, Oct 27, Dec 5), Alpha (May 18, Nov 16, Dec 7), 2026"
  - "Live play in one large world, Oct 2026: a human character on male goblin chaotic sounded too raspy; male young charismatic with pitch raised by 2 fixed it"
summary: "The voiceTag values seen in real worlds, where a voiceTag goes, what the validator checks, and which tags we have heard in play."
---
A `voiceTag` picks the base voice a character speaks with. The official agent guide says it "matches a base voice by description from Voyage's curated cast". Voyage has not published that cast, and neither the agent guide nor the OpenAPI contract lists the tags. This page lists the values we found in real worlds, so you have a starting set. How World Voices shape a voice (speed, effects, the December 2026 `tags` and `exact:` features) is in [Voices and voice tags](voices.md).

## Where a voiceTag goes

| Record | Field | Notes |
| --- | --- | --- |
| [`WorldVoice`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/WorldVoice.html) | `voiceTag` | A reusable voice. Assign it with `worldVoiceId`. Set `exposeInCharacterCreation: true` to offer it in the player's voice picker (agent guide). |
| [`NPC`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NPC.html) | `voiceTag`, or `worldVoiceId` | 1,026 surveyed NPC records had a `voiceTag`; 410 had a `worldVoiceId`. |
| [`PremadeCharacter`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/PremadeCharacter.html) | `voiceTag`, or `worldVoiceId` | 98 of 103 surveyed premades had a `voiceTag`. |

Players making a custom character can choose a voice, or leave it on Automatic ([Alpha, May 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1506037171130335232)). New characters created after a world update get the updated voices ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)).

## What the validator checks

Nothing about the tag's words. A `voiceTag` is a plain string to the validator on all three branches:

- The starter world's World Voice uses a free-text tag, "warm older woman, coastal accent", and validates.
- An NPC with only a `voiceTag`, a premade with only a `voiceTag`, and an NPC with both a `voiceTag` and a `worldVoiceId` all validated at the draft and publish stages on 2026-12-09.

So a typo validates. Which of `voiceTag` and `worldVoiceId` wins when a record has both is not yet tested.

## The form of a tag

Every listed value follows one pattern: a gender word (`female`, `male` or `nonbinary`), then two or three descriptors. The patch notes point the same way:

- Voice descriptors such as "Voice Tag: Female warm" are recognized regardless of capitalization ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).
- Voice-tag parsing for nonbinary NPCs was fixed ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).
- On alpha, newly assigned adult voices avoid child voices and incompatible gender matches when suitable voices exist ([Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044)).
- On alpha, `exact: <description>` in a World Voice's `voiceTag` gives every character who uses it the same base voice ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)). Not yet tested by us.

Without `exact:`, the agent guide's word "matches" suggests the description is matched to the nearest base voice. How close a free-text tag has to be is not documented and not tested.

## Tags seen in real worlds

These 53 values appeared in the two real worlds of our field survey (production host, December 8, 2026). Reading the same worlds through the beta and alpha hosts gave the same values. One more record used a free-text phrase outside this pattern; it is left out. "Both" means both surveyed worlds used the tag.

This is **not** a complete list of Voyage's voices, and a tag's words are not a promise of how it sounds.

**Female**

| Tag | Seen in |
| --- | --- |
| `female calm controlled` | both |
| `female calm relaxing` | one |
| `female child gentle` | both |
| `female cynical monotone` | both |
| `female deep controlled` | both |
| `female ethereal light` | one |
| `female gentle grounded` | both |
| `female harsh commanding` | both |
| `female melodic bright` | both |
| `female playful youthful` | both |
| `female posh british` | one |
| `female sly smooth` | one |
| `female soft flirtatious` | both |
| `female warm friendly` | both |
| `female warm soft` | both |

**Male**

| Tag | Seen in |
| --- | --- |
| `male ancient powerful` | one |
| `male australian young casual` | one |
| `male baritone warm` | both |
| `male british refined` | both |
| `male brute commanding` | both |
| `male calm steady` | both |
| `male child calm` | both |
| `male child expressive` | both |
| `male commanding blunt` | both |
| `male commanding gruff narrator` | both |
| `male commanding intense` | both |
| `male commanding resonant british` | one |
| `male confident casual` | both |
| `male confident energetic` | both |
| `male confident warm` | both |
| `male deep accent` | both |
| `male deep calculating` | both |
| `male deep controlled` | both |
| `male deep drywitted` | both |
| `male deep gravelly british` | one |
| `male deep raspy` | both |
| `male elderly british` | one |
| `male elderly refined` | one |
| `male gentle soothing` | both |
| `male goblin chaotic` | both |
| `male gravelly elderly` | both |
| `male grounded conversational` | both |
| `male laconic calm` | both |
| `male monster growly` | both |
| `male monster slow booming` | one |
| `male old wise` | one |
| `male sinister ominous` | both |
| `male sly manipulative` | both |
| `male southern gritty` | both |
| `male steady approachable` | both |
| `male young charismatic` | both |

**Nonbinary**

| Tag | Seen in |
| --- | --- |
| `nonbinary confident grounded` | one |
| `nonbinary melodic calm` | both |

## Confirmed in play

Only two tags have been heard and judged in our play:

| Tag | What we heard |
| --- | --- |
| `male goblin chaotic` | On a human character it sounded too raspy (October 2026). |
| `male young charismatic` | Replaced it for that character, with `pitch` raised by 2 semitones, and fixed the problem. |

Every other tag above is listed because a real world uses it, not because we have listened to it. Voyage's voices are Inworld TTS voices; the likely Inworld match for some tags is in [Voices and voice tags](voices.md#voice-tags-are-inworld-voices). Listen before you commit, and keep in mind that new players start with voices off and some players use Gemini voices, which ignore World Voice tuning ([What players control](player-settings.md#audio)).

## Choosing tags

- **Match the creature, not only the mood.** Creature tags (`goblin`, `monster`) carry that sound onto any character. A goblin voice for a human was also a known mix-up in worlds with many characters, fixed in [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037).
- **Reuse with a World Voice.** Put a tag you use often in a World Voice and assign it by `worldVoiceId`, so one edit changes every character using it.
- **Label lines don't leak.** The narrator no longer reads "voice:" tags aloud ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)).

## Not yet tested

- How a free-text or misspelled tag is matched.
- Which of `voiceTag` and `worldVoiceId` wins on one record.
- The alpha `exact:` form, and World Voice `tags` matching new characters.
- How every listed tag sounds, except the two above.

## Summary

- `voiceTag` is free text to the validator; it describes a base voice from Voyage's unpublished curated cast.
- Real worlds use tags of the form gender plus two or three descriptors; 53 such values are listed above, from two surveyed worlds.
- Tags go on World Voices, NPCs and premade characters. Prefer a World Voice for anything you reuse.
- Only `male goblin chaotic` and `male young charismatic` have been heard in our play. Listen before you commit.

**Read more:** [Voices and voice tags](voices.md), [Music and audio](music-and-audio.md), [What players control](player-settings.md), [Character creation](character-creation.md).
