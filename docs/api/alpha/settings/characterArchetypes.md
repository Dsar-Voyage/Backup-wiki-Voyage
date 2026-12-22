# World setting `characterArchetypes` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## characterArchetypes

### What it is

A map of NPC personality archetypes (Survivor, Boss, Believer, Thrill-Seeker, and so on). Each text lists drives, traits, morality and relationships, and feeds generation of NPC details. [official]

### Where it lives

`initialGameState.characterArchetypes`, a top-level world setting. The default `generateNPCDetails` section `personality_archetype_information` says the AI may receive archetype information. [official]

### Fields

- <a id="f-setting-characterArchetypes-Survivor"></a>`Survivor` (string)
- <a id="f-setting-characterArchetypes-Boss"></a>`Boss` (string)
- <a id="f-setting-characterArchetypes-Believer"></a>`Believer` (string)
- <a id="f-setting-characterArchetypes-Thrill-Seeker"></a>`Thrill-Seeker` (string)
- <a id="f-setting-characterArchetypes-Watcher"></a>`Watcher` (string)
- <a id="f-setting-characterArchetypes-Networker"></a>`Networker` (string)
- <a id="f-setting-characterArchetypes-Expert"></a>`Expert` (string)
- <a id="f-setting-characterArchetypes-Protector"></a>`Protector` (string)
- <a id="f-setting-characterArchetypes-Crooked-Leader"></a>`Crooked Leader` (string)
- <a id="f-setting-characterArchetypes-Fanatic"></a>`Fanatic` (string)
- <a id="f-setting-characterArchetypes-Troublemaker"></a>`Troublemaker` (string)
- <a id="f-setting-characterArchetypes-Artist"></a>`Artist` (string)
- <a id="f-setting-characterArchetypes-Worker"></a>`Worker` (string)
- <a id="f-setting-characterArchetypes-Joker"></a>`Joker` (string)
- <a id="f-setting-characterArchetypes-Healer"></a>`Healer` (string)
- <a id="f-setting-characterArchetypes-Wanderer"></a>`Wanderer` (string)
- <a id="f-setting-characterArchetypes-Beast"></a>`Beast` (string)
- <a id="f-setting-characterArchetypes-Comfort-Seeker"></a>`Comfort-Seeker` (string)
- <a id="f-setting-characterArchetypes-Avenger"></a>`Avenger` (string)
- <a id="f-setting-characterArchetypes-Innocent"></a>`Innocent` (string)
- <a id="f-setting-characterArchetypes-Slacker"></a>`Slacker` (string)
- <a id="f-setting-characterArchetypes-Coward"></a>`Coward` (string)

Official default [official]:

```json
{
 "Survivor": "…",
 "Boss": "…",
 "Believer": "…",
 "Thrill-Seeker": "…",
 "Watcher": "…",
 "Networker": "…",
 "Expert": "…",
 "Protector": "…",
 "Crooked Leader": "…",
 "Fanatic": "…",
 "Troublemaker": "…",
 "Artist": "…",
 "Worker": "…",
 "Joker": "…",
 "Healer": "…",
 "Wanderer": "…",
 "Beast": "…",
 "Comfort-Seeker": "…",
 "Avenger": "…",
 "Innocent": "…",
 "Slacker": "…",
 "Coward": "…"
}
```
(Long values shortened to …; the full value is in this branch’s blank world, skeleton.json.)

### Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text. [validator 2026-12-22]

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found. [validator 2026-12-08]

Survey: 72 entries across the two surveyed worlds (a blank world has 44 for two worlds). [survey]

```json
"characterArchetypes": {
  "Survivor": "Drives:\n- staying alive\n\nTraits:\n- clever\n\nMorality: does what works"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Not tested yet. The patch notes link archetype sections to generating NPC details (Beta May 7); none of the sources shows the player's character creator reading them. Test: add an archetype with unmistakable traits, generate NPCs in a new game and read their personality text. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC (a faction member) showed no archetype field and no brass hand-lamp; new places were not checked for the archetype motif. [tested 2026-12-09] [retest due]

### Pitfalls

- **Using the name `archetypes`.** There is no such key; the three keys are `characterArchetypes`, `locationArchetypes`, `regionArchetypes`. [not yet tested]
- **Wrong value type** is an error; use strings. [validator 2026-12-22]
- **Removing the key** is an error; use `{}`. [validator 2026-12-22]
- **Expecting authored NPCs to use them.** Not shown anywhere; they are for generated NPCs. [validator 2026-12-22]

### Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5. [validator 2026-12-08]

Evidence:
- Blank-world `characterArchetypes`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/characterArchetypes.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
