# World setting `nameFilterSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## nameFilterSettings

### What it is

`nameFilterSettings` is a map of names the engine should avoid (overused generated names such as Marcus, Elara or Pip), each with a list of replacement names. The alpha notes call them banned names. [official]

### Where it lives

`initialGameState.nameFilterSettings`, a top-level world setting. In Studio it moved to Content, Characters (Prod Nov 13). [official]

### Fields

- <a id="f-setting-nameFilterSettings-Marcus"></a>`Marcus` (object)
- <a id="f-setting-nameFilterSettings-Chen"></a>`Chen` (object)
- <a id="f-setting-nameFilterSettings-Wei"></a>`Wei` (object)
- <a id="f-setting-nameFilterSettings-Lin"></a>`Lin` (object)
- <a id="f-setting-nameFilterSettings-Mira"></a>`Mira` (object)
- <a id="f-setting-nameFilterSettings-Elara"></a>`Elara` (object)
- <a id="f-setting-nameFilterSettings-Pip"></a>`Pip` (object)
- <a id="f-setting-nameFilterSettings-Kira"></a>`Kira` (object)
- <a id="f-setting-nameFilterSettings-Malik"></a>`Malik` (object)
- <a id="f-setting-nameFilterSettings-Serra"></a>`Serra` (object)

Official default [official]:

```json
{
 "Marcus": {
  "replacements": [
   "Alex",
   "Ethan",
   "Jason",
   "Ryan",
   "Owen",
   "Nathaniel",
   "Adrian",
   "Colin",
   "Scott",
   "Blake"
  ]
 },
 "Chen": {
  "replacements": [
   "Chang",
   "Cheng",
   "Chin",
   "Chow",
   "Chu",
   "Chan",
   "Chai",
   "Chou"
  ]
 },
 "Wei": {
  "replacements": [
   "Wang",
   "Zhang",
   "Huang",
   "Guo",
   "Shen",
   "Tang",
   "Song",
   "Han"
  ]
 },
 "Lin": {
  "replacements": [
   "Liu",
   "Yang",
   "Chen",
   "Zhao",
   "Wu",
   "Xu",
   "Sun",
   "Ma"
  ]
 },
 "Mira": {
  "replacements": [
   "Maya",
   "Maria",
   "Myra",
   "Mina",
   "Mara",
   "Mila",
   "Maia",
   "Mena"
  ]
 },
 "Elara": {
  "replacements": [
   "Thea",
   "Cora",
   "Nova",
   "Vega",
   "Astra",
   "Selene",
   "Orion",
   "Cassie"
  ]
 },
 "Pip": {
  "replacements": [
   "Bramble",
   "Flicker",
   "Nim",
   "Sprout",
   "Wren",
   "Lark",
   "Remy",
   "Trinket"
  ]
 },
 "Kira": {
  "replacements": [
   "Lena",
   "Anya",
   "Nyla",
   "Isla",
   "Freya",
   "Ruby",
   "Sasha",
   "Zara"
  ]
 },
 "Malik": {
  "replacements": [
   "Amir",
   "Zahir",
   "Khalid",
   "Rashid",
   "Tariq",
   "Jamal",
   "Samir",
   "Karim"
  ]
 },
 "Serra": {
  "replacements": [
   "Silvana",
   "Thalia",
   "Rowan",
   "Linnea",
   "Briar",
   "Celeste",
   "Faela",
   "Sorina"
  ]
 }
}
```

### Shape

`{ "<banned name>": { "replacements": [string, ...] } }` [validator 2026-12-21]

- An entry that is a plain string, or a non-string replacement, is `game-state.schema.invalid-value`. [validator 2026-12-21]
- A `replacements` value that is a string also makes the limit check fail with `game-state.limit.validation-failed`. [validator 2026-12-21]
- `{}` and new entries validated. An unknown field inside an entry is a `game-state.schema.unknown-field` warning. [validator 2026-12-21]
- Survey: 75 entries across the two surveyed worlds. [survey]

```json
"nameFilterSettings": {
  "Elara": { "replacements": ["Thea", "Cora"] }
}
```

Validated at draft and publish on prod, beta and alpha, merged into the blank world (wiki ai-instructions example, 2026-12-08). [validator 2026-12-08]

### How it works in play

Not tested yet. Patch note only: banned names in NPC-generated structured data are cleaned before they can get past the world's name filter (Alpha Jul 8). Test: add a common generated name (one you see often in a test world) with an obvious replacement, generate NPCs in a new game and check that the original never appears. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: the filtered name never came up in the creator or in generation. [tested 2026-12-09] [retest due]

### Pitfalls

- **A string where an object belongs** (`"Marcus": "Mark"`) is an error; use `{ "replacements": ["Mark"] }`. [validator 2026-12-21]
- **String `replacements`** crashes the limit check with `game-state.limit.validation-failed`. [validator 2026-12-21]
- **Authored NPCs**: nothing says the filter changes names you wrote. [not yet tested]

### Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). Alpha Jul 8 note is the only description; Prod Nov 13 only moved the Studio page. [validator 2026-12-08]

Evidence:
- Blank-world `nameFilterSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/nameFilterSettings.json`).
- `POST /validate` probes Dec 8, 2026: new entries, multi-word key, empty list, wrong types (wiki ai-instructions).
- Field survey, 2 real worlds per branch (75 entries).
- Patch notes: Alpha Jul 8, Prod Nov 13.
