# Record `WorldVoice` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## WorldVoice

### What it is

A World Voice is a reusable voice for character dialogue. Its `voiceTag` names a base voice (Voyage's voices are Inworld TTS 1.5 voices), and optional speed and effects shape delivery. NPCs and premade characters use it through `worldVoiceId`. [official]

### Where it lives

- Entity with a `WorldVoice` component plus `Template` (world definition). 294 surveyed. Same on all branches. [survey]
- Used by `NPC.worldVoiceId` and `PremadeCharacter.worldVoiceId` (a bad id is an `invalid-reference` warning). `worldVoiceId` overrides the record's `voiceTag` (field notes, v37). [tested v37] [retest due]
- `exposeInCharacterCreation: true` offers it in the player's voice picker. [official]
### Fields

- <a id="f-record-WorldVoice-effects"></a>`effects` (object; optional; seen in 199 surveyed records [survey]): Optional (199): `pitch` {enabled, semitones}; `reverb` {enabled, mix, space: room/hall/cavern}; `echo` {enabled, delayMs, feedback, mix}; `eq` (bands highPass, lowPass, lowShelf, highShelf, bell1, bell2); `distortion` {enabled, drive}; `output` {enabled, gainDb, compressor}.
- <a id="f-record-WorldVoice-exposeInCharacterCreation"></a>`exposeInCharacterCreation` (boolean; optional; seen in 293 surveyed records [survey]): Optional (293).
- <a id="f-record-WorldVoice-instructions"></a>`instructions` (string; optional; seen in 294 surveyed records [survey]): Optional (294). How Voyage uses it is undocumented; TTS 1.5 takes no free-text direction.
- <a id="f-record-WorldVoice-speed"></a>`speed` (number; optional; seen in 293 surveyed records [survey]): Optional (293). The validator accepted 50; field notes says 0.5-2 in practice.
- <a id="f-record-WorldVoice-voiceTag"></a>`voiceTag` (string; optional; seen in 294 surveyed records [survey]): Describes a base voice by words (e.g. "warm older woman, coastal accent"). `exact: <description>` is announced on alpha (Dec 7); validates everywhere as a plain string.
- <a id="f-record-WorldVoice-label"></a>`label` (string; optional): Display name (294).
- <a id="f-record-WorldVoice-tags"></a>`tags` (array of strings; optional): Optional; known to the validator (not in the survey fields). A string value fails `game-state.schema.invalid-value`. For matching newly generated characters (Prod Dec 5 / Alpha Dec 3 notes).
- Required companion components: WorldVoice requires Name. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "voic0001": {
  "id": "voic0001",
  "components": {
   "WorldVoice": {
    "voiceTag": "warm older woman, coastal accent"
   },
   "Template": {},
   "Name": {
    "name": "Innkeeper"
   }
  }
 }
}
```

### Shape

The validator checks types, not ranges (semitones 999 validated). Field notes note (v37): once `eq` is used, all six bands are required, though the wiki lists them optional; unused bands go in with `enabled: false`. An empty `WorldVoice` validated. [tested v37] [retest due]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

```json
"voic0002": {
  "id": "voic0002",
  "components": {
    "WorldVoice": {
      "label": "Dwarf",
      "voiceTag": "male deep raspy",
      "tags": ["dwarf", "female"]
    },
    "Template": {}
  }
}
```

### How it works in play

Live evidence is one large-world anecdote (Oct 2026): a human character on the "male goblin chaotic" voice sounded too raspy; moving to "male young charismatic" with pitch +2 fixed it. Field notes (v37): world voices are Inworld TTS 1.5; players who choose another TTS (Gemini) in their own settings are not affected by World Voice settings. [tested v37 2026-10] [retest due]

- Probe (POST /validate, prod, round 6, Dec 9, 2026): `speed` accepts any number at draft and publish (0, 0.25, 0.5, 2, 4, 50, -1); a string is an error. No range is enforced. [validator 2026-12-09]

Not tested yet: `tags` matching of generated characters, `exact:` voice tags, the `speed` range players hear, effect ranges, `exposeInCharacterCreation` picker. [not yet tested]

### Pitfalls

- Do not forbid brackets in the narrator's Character lines: the narrator writes the voice tag and a delivery cue in its own format (field notes, v37). [tested v37] [retest due]
- Prod and beta notes describe tags without naming the field; the wiki found `tags` in the validator on all branches. [validator 2026-12-15]
- A voice mix-up (goblin voice for a human) in large worlds was fixed in Prod Dec 5. [not yet tested]

### Branch notes

- Same record shape on all branches; `exact:` is announced on alpha only (Dec 7) and tags on prod/beta 2.64.0 (Dec 5/4) and alpha (Dec 3). [patch note, untested]

Evidence:
- Official agent guide "Game modes and world voices"; validator probes (tags, exact:, wrong-typed effects), Dec 8, 2026; survey 294 records.
- Live play: one large world, Oct 2026 (voices article). Field notes.
- Patch notes: Prod 2.64.0 Dec 5, Beta Dec 4, Alpha Dec 3 and Dec 7, 2026.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-15). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
