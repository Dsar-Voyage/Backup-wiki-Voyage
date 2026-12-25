# World setting `regionArchetypes` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## regionArchetypes

### What it is

A map of region types (Disputed, Meeting, Secluded Haven, Frontier, Borderlands, and so on). Each text lists geography, dynamics and history, and feeds generation of region details. [official]

### Where it lives

`initialGameState.regionArchetypes`, a top-level world setting. Used when the engine generates details for new regions (see the `generateRegionDetails` task and `locationSettings.newRegionGenerationEnabled`). [official]

### Fields

- <a id="f-setting-regionArchetypes-Disputed"></a>`Disputed` (string)
- <a id="f-setting-regionArchetypes-Meeting"></a>`Meeting` (string)
- <a id="f-setting-regionArchetypes-Secluded-Haven"></a>`Secluded Haven` (string)
- <a id="f-setting-regionArchetypes-Healing-Scars"></a>`Healing Scars` (string)
- <a id="f-setting-regionArchetypes-Veiled-Wonder"></a>`Veiled Wonder` (string)
- <a id="f-setting-regionArchetypes-Seat-of-Power"></a>`Seat of Power` (string)
- <a id="f-setting-regionArchetypes-Forgotten-Realm"></a>`Forgotten Realm` (string)
- <a id="f-setting-regionArchetypes-Heartland"></a>`Heartland` (string)
- <a id="f-setting-regionArchetypes-Frontier"></a>`Frontier` (string)
- <a id="f-setting-regionArchetypes-Sacred-Territory"></a>`Sacred Territory` (string)
- <a id="f-setting-regionArchetypes-Borderlands"></a>`Borderlands` (string)
- <a id="f-setting-regionArchetypes-Exploited-Land"></a>`Exploited Land` (string)
- <a id="f-setting-regionArchetypes-Sanctuary"></a>`Sanctuary` (string)
- <a id="f-setting-regionArchetypes-Contested-Borders"></a>`Contested Borders` (string)
- <a id="f-setting-regionArchetypes-Rising-Center"></a>`Rising Center` (string)
- <a id="f-setting-regionArchetypes-Fading-Glory"></a>`Fading Glory` (string)
- <a id="f-setting-regionArchetypes-Forbidden-Territory"></a>`Forbidden Territory` (string)
- <a id="f-setting-regionArchetypes-Seasonal-Grounds"></a>`Seasonal Grounds` (string)
- <a id="f-setting-regionArchetypes-Hidden-Network"></a>`Hidden Network` (string)
- <a id="f-setting-regionArchetypes-Divided-Realm"></a>`Divided Realm` (string)
- <a id="f-setting-regionArchetypes-Shaped-Domain"></a>`Shaped Domain` (string)
- <a id="f-setting-regionArchetypes-Wanderer-Paths"></a>`Wanderer Paths` (string)
- <a id="f-setting-regionArchetypes-Threshold"></a>`Threshold` (string)

Official default [official]:

```json
{
 "Disputed": "…",
 "Meeting": "…",
 "Secluded Haven": "…",
 "Healing Scars": "…",
 "Veiled Wonder": "…",
 "Seat of Power": "…",
 "Forgotten Realm": "…",
 "Heartland": "…",
 "Frontier": "…",
 "Sacred Territory": "…",
 "Borderlands": "…",
 "Exploited Land": "…",
 "Sanctuary": "…",
 "Contested Borders": "…",
 "Rising Center": "…",
 "Fading Glory": "…",
 "Forbidden Territory": "…",
 "Seasonal Grounds": "…",
 "Hidden Network": "…",
 "Divided Realm": "…",
 "Shaped Domain": "…",
 "Wanderer Paths": "…",
 "Threshold": "…"
}
```
(Long values shortened to …; the full value is in this branch’s blank world, skeleton.json.)

### Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text. [validator 2026-12-23]

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found. [validator 2026-12-08]

Survey: 63 entries across the two surveyed worlds (a blank world has 46 for two worlds). [survey]

```json
"regionArchetypes": {
  "Frontier": "Geography:\n- perilous terrain\n\nDynamics:\n- claim theft"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Not tested yet. The notes tie these sections to generating region details (Beta May 7). Test: add a distinctive archetype, enable new region generation, travel into a new region and read the generated region text. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC (a faction member) showed no archetype field and no brass hand-lamp; new places were not checked for the archetype motif. [tested 2026-12-09] [retest due]

### Pitfalls

- **Wrong value type** is an error; use strings. [validator 2026-12-23]
- **Removing the key** is an error; use `{}`. [validator 2026-12-23]
- **Reusing a key** overwrites the entry; keys are unique names. [not yet tested]

### Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5. [validator 2026-12-08]

Evidence:
- Blank-world `regionArchetypes`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/regionArchetypes.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
