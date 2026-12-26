# World setting `locationArchetypes` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## locationArchetypes

### What it is

A map of location moods (Web of Corruption, Power Struggle, Exchange Hub, Sanctuary, and so on). Each text lists atmosphere, tensions and patterns, and feeds generation of location details. [official]

### Where it lives

`initialGameState.locationArchetypes`, a top-level world setting. Used when the engine generates details for new locations (see the `generateLocationDetails` task). [official]

### Fields

- <a id="f-setting-locationArchetypes-Web-of-Corruption"></a>`Web of Corruption` (string)
- <a id="f-setting-locationArchetypes-Power-Struggle"></a>`Power Struggle` (string)
- <a id="f-setting-locationArchetypes-True-Believers"></a>`True Believers` (string)
- <a id="f-setting-locationArchetypes-Living-History"></a>`Living History` (string)
- <a id="f-setting-locationArchetypes-Exchange-Hub"></a>`Exchange Hub` (string)
- <a id="f-setting-locationArchetypes-Knowledge-Cache"></a>`Knowledge Cache` (string)
- <a id="f-setting-locationArchetypes-Sanctuary"></a>`Sanctuary` (string)
- <a id="f-setting-locationArchetypes-Crossroads"></a>`Crossroads` (string)
- <a id="f-setting-locationArchetypes-Time-Anchor"></a>`Time Anchor` (string)
- <a id="f-setting-locationArchetypes-Gathering-Thread"></a>`Gathering Thread` (string)
- <a id="f-setting-locationArchetypes-Quiet-Craft"></a>`Quiet Craft` (string)

Official default [official]:

```json
{
 "Web of Corruption": "Atmosphere:\n- subtle unease\n- calculated normalcy\n- veiled exchanges\n\nTensions:\n- appearance vs reality\n- profit vs principle\n- loyalty vs gain\n\nPatterns:\n- private conversations\n- unexplained prosperity\n- selective access\n\nSecrets:\n- hidden connections\n- unofficial arrangements\n- compromised figures",
 "Power Struggle": "Atmosphere:\n- underlying tension\n- careful politeness\n- measured words\n\nTensions:\n- established vs emerging\n- stability vs change\n- influence vs resistance\n\nPatterns:\n- group territories\n- social signals\n- status displays\n\nSecrets:\n- quiet agreements\n- shifting loyalties\n- pressure points",
 "True Believers": "Atmosphere:\n- earnest conviction\n- shared customs\n- group identity\n\nTensions:\n- tradition vs practicality\n- belief vs doubt\n- unity vs individuality\n\nPatterns:\n- regular rituals\n- shared spaces\n- ranked positions\n\nSecrets:\n- private doubts\n- adapted practices\n- hidden costs",
 "Living History": "Atmosphere:\n- layered time\n- preserved memories\n- continued use\n\nTensions:\n- old ways vs new needs\n- memory vs progress\n- preservation vs adaptation\n\nPatterns:\n- repurposed spaces\n- maintained traditions\n- generational knowledge\n\nSecrets:\n- forgotten purposes\n- abandoned sections\n- old stories",
 "Exchange Hub": "Atmosphere:\n- bustling activity\n- mixed influences\n- practical energy\n\nTensions:\n- competition vs cooperation\n- local vs foreign\n- tradition vs opportunity\n\nPatterns:\n- meeting points\n- specialized spaces\n- social mixing\n\nSecrets:\n- insider arrangements\n- unofficial trades\n- valuable information",
 "Knowledge Cache": "Atmosphere:\n- accumulated wisdom\n- selective access\n- preserved learning\n\nTensions:\n- sharing vs hoarding\n- theory vs practice\n- old knowledge vs new\n\nPatterns:\n- organized collections\n- study spaces\n- information flow\n\nSecrets:\n- restricted materials\n- lost techniques\n- hidden archives",
 "Sanctuary": "Atmosphere:\n- guarded peace\n- maintained boundaries\n- careful welcome\n\nTensions:\n- protection vs isolation\n- safety vs growth\n- trust vs caution\n\nPatterns:\n- defensive arrangements\n- communal spaces\n- escape routes\n\nSecrets:\n- emergency provisions\n- hidden defenders\n- concealed exits",
 "Crossroads": "Atmosphere:\n- constant movement\n- cultural blending\n- temporary bonds\n\nTensions:\n- transient vs permanent\n- exchange vs security\n- opportunity vs risk\n\nPatterns:\n- marked pathways\n- temporary shelters\n- information exchange\n\nSecrets:\n- smuggled goods\n- underground networks\n- traveler's lore",
 "Time Anchor": "Atmosphere:\n- stubborn permanence\n- daily rhythms\n- reliable presence\n\nTensions:\n- routine vs change\n- efficiency vs tradition\n- service vs survival\n\nPatterns:\n- repeated activities\n- worn paths\n- familiar faces\n\nSecrets:\n- small adaptations\n- quiet innovations\n- personal stories",
 "Gathering Thread": "Atmosphere:\n- casual comfort\n- shared moments\n- informal bonds\n\nTensions:\n- privacy vs community\n- personal vs shared\n- old ties vs new\n\nPatterns:\n- natural meeting points\n- exchanged news\n- overlapping lives\n\nSecrets:\n- unspoken understandings\n- community arrangements\n- mutual support",
 "Quiet Craft": "Atmosphere:\n- focused dedication\n- practiced skill\n- absorbed attention\n\nTensions:\n- mastery vs practicality\n- quality vs demand\n- technique vs innovation\n\nPatterns:\n- specialized tools\n- work rhythms\n- material storage\n\nSecrets:\n- trade secrets\n- personal techniques\n- material sources"
}
```

### Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text. [validator 2026-12-23]

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found. [validator 2026-12-08]

Survey: 38 entries across the two surveyed worlds (a blank world has 22 for two worlds). [survey]

```json
"locationArchetypes": {
  "Exchange Hub": "Atmosphere:\n- bustling activity\n\nTensions:\n- competition vs cooperation"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Not tested yet. The notes tie these sections to generating location details (Beta May 7). Test: add one archetype with a strong visual motif, travel to a generated location in a new game, and read its description. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC (a faction member) showed no archetype field and no brass hand-lamp; new places were not checked for the archetype motif. [tested 2026-12-09] [retest due]

### Pitfalls

- **Wrong value type** is an error; use strings. [validator 2026-12-23]
- **Removing the key** is an error; use `{}`. [validator 2026-12-23]
- **Expecting authored locations to change.** They are for generated places. [validator 2026-12-23]

### Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5. [validator 2026-12-08]

Evidence:
- Blank-world `locationArchetypes`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/locationArchetypes.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
