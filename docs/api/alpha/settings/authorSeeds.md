# World setting `authorSeeds` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## authorSeeds

### What it is

A map of author-style entries (for example a named fantasy author mapped to five lines about how that author shows characters). The text is meant to flavor generated NPC details. [official]

### Where it lives

`initialGameState.authorSeeds`, a top-level world setting. The default `generateNPCDetails` text tells the AI it "will be provided with author information", but no source says how an entry is picked. [official]

### Fields

- <a id="f-setting-authorSeeds-George-R-R-Martin"></a>`George R.R. Martin` (string)
- <a id="f-setting-authorSeeds-Joe-Abercrombie"></a>`Joe Abercrombie` (string)
- <a id="f-setting-authorSeeds-Brandon-Sanderson"></a>`Brandon Sanderson` (string)
- <a id="f-setting-authorSeeds-N-K-Jemisin"></a>`N.K. Jemisin` (string)
- <a id="f-setting-authorSeeds-Mark-Lawrence"></a>`Mark Lawrence` (string)
- <a id="f-setting-authorSeeds-Robin-Hobb"></a>`Robin Hobb` (string)
- <a id="f-setting-authorSeeds-Steven-Erikson"></a>`Steven Erikson` (string)
- <a id="f-setting-authorSeeds-Guy-Gavriel-Kay"></a>`Guy Gavriel Kay` (string)
- <a id="f-setting-authorSeeds-Scott-Lynch"></a>`Scott Lynch` (string)
- <a id="f-setting-authorSeeds-Adrian-Tchaikovsky"></a>`Adrian Tchaikovsky` (string)
- <a id="f-setting-authorSeeds-Terry-Pratchett"></a>`Terry Pratchett` (string)
- <a id="f-setting-authorSeeds-Lois-McMaster-Bujold"></a>`Lois McMaster Bujold` (string)
- <a id="f-setting-authorSeeds-China-Mi-ville"></a>`China Miéville` (string)
- <a id="f-setting-authorSeeds-Katherine-Addison"></a>`Katherine Addison` (string)
- <a id="f-setting-authorSeeds-Leigh-Bardugo"></a>`Leigh Bardugo` (string)
- <a id="f-setting-authorSeeds-Ada-Palmer"></a>`Ada Palmer` (string)
- <a id="f-setting-authorSeeds-Ursula-K-Le-Guin"></a>`Ursula K. Le Guin` (string)
- <a id="f-setting-authorSeeds-Becky-Chambers"></a>`Becky Chambers` (string)
- <a id="f-setting-authorSeeds-Richard-K-Morgan"></a>`Richard K. Morgan` (string)

Official default [official]:

```json
{
 "George R.R. Martin": "…",
 "Joe Abercrombie": "…",
 "Brandon Sanderson": "…",
 "N.K. Jemisin": "…",
 "Mark Lawrence": "…",
 "Robin Hobb": "…",
 "Steven Erikson": "…",
 "Guy Gavriel Kay": "…",
 "Scott Lynch": "…",
 "Adrian Tchaikovsky": "…",
 "Terry Pratchett": "…",
 "Lois McMaster Bujold": "…",
 "China Miéville": "…",
 "Katherine Addison": "…",
 "Leigh Bardugo": "…",
 "Ada Palmer": "…",
 "Ursula K. Le Guin": "…",
 "Becky Chambers": "…",
 "Richard K. Morgan": "…"
}
```
(Long values shortened to …; the full value is in this branch’s blank world, skeleton.json.)

### Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text. [validator 2026-12-17]

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found. [validator 2026-12-08]

Survey: 21 entries across the two surveyed worlds (a blank world has 19 per world). [survey]

```json
"authorSeeds": {
  "Example Author": "You show characters through how they handle money\nYou focus on small debts"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Not tested yet. No source shows how an entry is chosen or whether it reaches the narrator. Test: replace the map with one entry whose lines force a visible habit (a catchphrase), generate several NPCs in a new game, and check for the habit. The patch notes tie seed and archetype sections to generating NPC, location and region details (Beta May 7). [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC had no bird-name nickname; the left-hand detail was not seen. [tested 2026-12-09] [retest due]

### Pitfalls

- **Assuming a seed is picked by name.** No source says so. Treat the whole map as optional flavor. [not yet tested]
- **Wrong value type** (list or number) is an error. Keep strings. [validator 2026-12-17]
- **Removing the key** is an error; use `{}` to empty it. [validator 2026-12-17]

### Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5. [validator 2026-12-08]

Evidence:
- Blank-world `authorSeeds`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/authorSeeds.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
