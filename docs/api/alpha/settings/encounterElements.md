# World setting `encounterElements` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## encounterElements

### What it is

A map of building blocks for travel encounters: places (Inhabited Places, Criminal & Hidden), people (Travelers, Outlaws) and kinds of encounter (Combat & Danger, Aid & Rescue). Each value is a short bullet list the encounter writer can draw on. [official]

### Where it lives

`initialGameState.encounterElements`, a top-level world setting. Works with `locationSettings.encountersEnabled` (default `false`) and the `generateEncounters` AI task. [official]

### Fields

- <a id="f-setting-encounterElements-Inhabited-Places"></a>`Inhabited Places` (string)
- <a id="f-setting-encounterElements-Military-Defense"></a>`Military & Defense` (string)
- <a id="f-setting-encounterElements-Criminal-Hidden"></a>`Criminal & Hidden` (string)
- <a id="f-setting-encounterElements-Historical-Ancient"></a>`Historical & Ancient` (string)
- <a id="f-setting-encounterElements-Commercial"></a>`Commercial` (string)
- <a id="f-setting-encounterElements-Religious-Mystical"></a>`Religious & Mystical` (string)
- <a id="f-setting-encounterElements-Natural-Features"></a>`Natural Features` (string)
- <a id="f-setting-encounterElements-Recent-Activity"></a>`Recent Activity` (string)
- <a id="f-setting-encounterElements-Merchants-Traders"></a>`Merchants & Traders` (string)
- <a id="f-setting-encounterElements-Travelers"></a>`Travelers` (string)
- <a id="f-setting-encounterElements-Military-Law"></a>`Military & Law` (string)
- <a id="f-setting-encounterElements-Outlaws"></a>`Outlaws` (string)
- <a id="f-setting-encounterElements-Religious-Mystical-Characters"></a>`Religious & Mystical Characters` (string)
- <a id="f-setting-encounterElements-Specialists"></a>`Specialists` (string)
- <a id="f-setting-encounterElements-Displaced"></a>`Displaced` (string)
- <a id="f-setting-encounterElements-Hostile"></a>`Hostile` (string)
- <a id="f-setting-encounterElements-Combat-Danger"></a>`Combat & Danger` (string)
- <a id="f-setting-encounterElements-Social-Diplomatic"></a>`Social & Diplomatic` (string)
- <a id="f-setting-encounterElements-Mystery-Investigation"></a>`Mystery & Investigation` (string)
- <a id="f-setting-encounterElements-Aid-Rescue"></a>`Aid & Rescue` (string)
- <a id="f-setting-encounterElements-Natural-Environmental"></a>`Natural & Environmental` (string)

Official default [official]:

```json
{
 "Inhabited Places": "- camps and outposts\n- villages and hamlets\n- seasonal settlements\n- gathering spots",
 "Military & Defense": "- forts and towers\n- guard stations\n- patrol posts\n- checkpoints",
 "Criminal & Hidden": "- bandit hideouts\n- smuggler coves\n- secret caches\n- rebel bases\n- fugitive camps",
 "Historical & Ancient": "- ruins and foundations\n- ancient battlefields\n- old shrines\n- burial grounds\n- monuments\n- abandoned mines",
 "Commercial": "- crossroads\n- trading posts\n- caravan stops\n- storehouses\n- marketplaces",
 "Religious & Mystical": "- temples\n- shrines\n- ritual sites\n- meditation spots\n- pilgrim camps",
 "Natural Features": "- caves and grottos\n- sheltered valleys\n- springs\n- rock formations\n- natural shelters\n- old growth trees",
 "Recent Activity": "- fresh graves\n- battle aftermath\n- festival grounds\n- expedition camps\n- temporary shelters\n- gathering spots",
 "Merchants & Traders": "- caravan leaders\n- peddlers\n- traveling craftspeople",
 "Travelers": "- pilgrims\n- messengers\n- performers\n- nomads\n- explorers",
 "Military & Law": "- soldiers\n- guards\n- bounty hunters\n- tax collectors",
 "Outlaws": "- bandits\n- smugglers\n- deserters\n- fugitives",
 "Religious & Mystical Characters": "- priests\n- missionaries\n- fortune tellers\n- cultists\n- mystics",
 "Specialists": "- healers\n- scholars\n- prospectors\n- guides\n- hunters",
 "Displaced": "- refugees\n- lost travelers\n- exiles\n- wanderers",
 "Hostile": "- kidnappers\n- slavers\n- raiders\n- fanatics",
 "Combat & Danger": "- Ambushes and raids\n- Territorial creatures\n- Desperate outlaws\n- Military patrols\n- Monster attacks",
 "Social & Diplomatic": "- Traveling merchants\n- Lost travelers\n- Religious pilgrims\n- Refugees\n- Local inhabitants",
 "Mystery & Investigation": "- Strange phenomena\n- Recent battle sites\n- Abandoned camps\n- Mysterious tracks\n- Unusual structures",
 "Aid & Rescue": "- Injured travelers\n- Stranded merchants\n- Lost children\n- Trapped animals\n- Desperate fugitives",
 "Natural & Environmental": "- Dangerous weather\n- Difficult terrain\n- Natural barriers\n- Wildlife behavior\n- Resource discoveries"
}
```

### Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text. [validator 2026-12-23]

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found. [validator 2026-12-08]

Survey: 40 entries across the two surveyed worlds (a blank world has 42 for two worlds). [survey]

```json
"encounterElements": {
  "Coast Hazards": "- storm surges\n- sinking mudflats\n- capsized boats"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

From Sept 2026 tests: the engine decides when travel is interrupted and the world's text only shapes what happens. `locationSettings.encountersEnabled` was the only setting that reliably stopped travel encounters. A marker line at the top of the `generateEncounters` custom section reached the story, so the encounter writer reads that task. No test isolated `encounterElements` entries themselves. [not yet tested]

Not tested yet: whether a custom entry shows up in encounters; test by setting `encountersEnabled` true, replacing the map with one distinctive entry, and traveling several legs in a new game. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: with `encountersEnabled` true, two travel encounters happened, but neither used the single custom entry. [tested 2026-12-09] [retest due]

### Pitfalls

- **There is no `encounters` key.** The keys are `encounterElements`, the `generateEncounters` task and `locationSettings.encountersEnabled`. [not yet tested]
- **Turning encounters off by editing this map.** Use `encountersEnabled`. [not yet tested]
- **Wrong value type** (list or object) is an error; use strings. [validator 2026-12-23]
- **A region described as dangerous** got local trouble even when an encounter rule said otherwise. [not yet tested]

### Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5. [validator 2026-12-08]

Evidence:
- Blank-world `encounterElements`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/encounterElements.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
