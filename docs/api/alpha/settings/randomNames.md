# World setting `randomNames` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## randomNames

### What it is

`randomNames` holds two lists of names, `male` and `female`, that the engine can draw on for random names. [official]

### Where it lives

`initialGameState.randomNames`, a top-level world setting. No source says which feature draws from it (character creator, NPC generation or both). [official]

### Fields

- <a id="f-setting-randomNames-male"></a>`male` (array): Blank-World Default: 63 names (Alaric, Alistair, Atlas, Aurelius, Bastian, Blade, ...)
- <a id="f-setting-randomNames-female"></a>`female` (array): Blank-World Default: 63 names (Arabella, Aria, Astrid, Aurora, Aurelia, Belladonna, ...)

Official default [official]:

```json
{
 "male": [
  "Alaric",
  "Alistair",
  "Atlas",
  "Aurelius",
  "Bastian",
  "Blade",
  "Caelan",
  "Caelum",
  "Caspian",
  "Cassius",
  "Cyrus",
  "Dante",
  "Dorian",
  "Drake",
  "Draven",
  "Eamon",
  "Eldric",
  "Ember",
  "Evander",
  "Ezra",
  "Faelan",
  "Felix",
  "Finn",
  "Galahad",
  "Gareth",
  "Gawain",
  "Gideon",
  "Griffin",
  "Hadrian",
  "Hawk",
  "Jasper",
  "Kai",
  "Kestrel",
  "Leander",
  "Lucian",
  "Lysander",
  "Magnus",
  "Merlin",
  "Nero",
  "Nolan",
  "Orson",
  "Perseus",
  "Phoenix",
  "Quinn",
  "Ragnar",
  "Raven",
  "Rowan",
  "Rune",
  "Silas",
  "Storm",
  "Talon",
  "Thaddeus",
  "Thorn",
  "Thorne",
  "Torin",
  "Vale",
  "Varian",
  "Wesley",
  "Wolf",
  "Xander",
  "Zain",
  "Zenith",
  "Zephyr"
 ],
 "female": [
  "Arabella",
  "Aria",
  "Astrid",
  "Aurora",
  "Aurelia",
  "Belladonna",
  "Calypso",
  "Cassiopeia",
  "Celeste",
  "Cordelia",
  "Diana",
  "Dove",
  "Echo",
  "Eden",
  "Eira",
  "Elara",
  "Elowen",
  "Eowyn",
  "Fable",
  "Fiona",
  "Gemma",
  "Gwendolyn",
  "Haven",
  "Helena",
  "Indigo",
  "Iris",
  "Isolde",
  "Ivy",
  "Jade",
  "Juniper",
  "Kalypso",
  "Keira",
  "Lotus",
  "Luna",
  "Lyra",
  "Maeve",
  "Meridian",
  "Morgana",
  "Nebula",
  "Nova",
  "Nyx",
  "Octavia",
  "Ophelia",
  "Pandora",
  "Persephone",
  "Phoenix",
  "Raven",
  "Rhiannon",
  "Sage",
  "Selene",
  "Seraphina",
  "Seren",
  "Starling",
  "Sylvana",
  "Tempest",
  "Terra",
  "Tammy",
  "Vesper",
  "Violetta",
  "Willow",
  "Winter",
  "Zara",
  "Zinnia"
 ]
}
```

### Shape

- Empty lists validate; a list of 5,000 names validated. [validator 2026-12-22]
- A third list (for example `neutral`) draws the warning `game-state.schema.unknown-field` ("may have no effect"). [validator 2026-12-22]
- Survey: both worlds per branch carry both lists. [survey]

```json
"randomNames": { "male": ["Alaric", "Atlas"], "female": ["Arabella", "Astrid"] }
```

Shortened blank-world shape; not validated as written. The full blank-world value validated at draft and publish on all three branches (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): the character creator's random-name button gave three names (Persimmon, Quillon, Wilhelmina), all from the world's lists. One generated NPC (Beryl Stone) was not from the lists. [tested prod v38 2026-12-09] [retest due]

Not tested yet: whether generated NPCs draw from the lists (one sample did not). [not yet tested]

### Pitfalls

- **Adding a `neutral` or other list** only warns and has no known effect. [tested prod v38 2026-12-09] [retest due]
- **Removing a list** is a `game-state.schema.invalid-value` error; send `[]`. [validator 2026-12-22]
- **Overlap with `nameFilterSettings`**: banned names are replaced by the filter, see `nameFilterSettings` setting. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). [validator 2026-12-08]

Evidence:
- Blank-world `randomNames`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/randomNames.json`).
- `POST /validate` probes Dec 8, 2026: empty lists, 5,000 names, third list (wiki ai-instructions).
- Field survey, 2 real worlds per branch.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 steps 0, 5.
