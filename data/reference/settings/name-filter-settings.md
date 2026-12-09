---
id: setting/nameFilterSettings
kind: setting
title: "nameFilterSettings"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# nameFilterSettings

## What it is

`nameFilterSettings` is a map of names the engine should avoid (overused generated names such as Marcus, Elara or Pip), each with a list of replacement names. The alpha notes call them banned names.

## Where it lives

`initialGameState.nameFilterSettings`, a top-level world setting. In Studio it moved to Content, Characters (Prod Nov 13).

## Shape

`{ "<banned name>": { "replacements": [string, ...] } }`

| Item | Value |
| --- | --- |
| Key | the name to filter (a multi-word key validated) |
| `replacements` | array of strings (required in each entry); an empty list validated |
| Blank-world default | 10 entries (Marcus, Chen, Wei, Lin, Mira, Elara, Pip, Kira, Malik, Serra), 82 replacements in all |

- An entry that is a plain string, or a non-string replacement, is `game-state.schema.invalid-value`.
- A `replacements` value that is a string also makes the limit check fail with `game-state.limit.validation-failed`.
- `{}` and new entries validated. An unknown field inside an entry is a `game-state.schema.unknown-field` warning.
- Survey: 75 entries across the two surveyed worlds.

```json
"nameFilterSettings": {
  "Elara": { "replacements": ["Thea", "Cora"] }
}
```

Validated at draft and publish on prod, beta and alpha, merged into the blank world (wiki ai-instructions example, 2026-12-08).

## How it works in play

Not tested yet. Patch note only: banned names in NPC-generated structured data are cleaned before they can get past the world's name filter (Alpha Jul 8). Test: add a common generated name (one you see often in a test world) with an obvious replacement, generate NPCs in a new game and check that the original never appears.

- Round 6 (Dec 9, 2026) did not settle it: the filtered name never came up in the creator or in generation.

## Pitfalls

- **A string where an object belongs** (`"Marcus": "Mark"`) is an error; use `{ "replacements": ["Mark"] }`.
- **String `replacements`** crashes the limit check with `game-state.limit.validation-failed`.
- **Authored NPCs**: nothing says the filter changes names you wrote.

## Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). Alpha Jul 8 note is the only description; Prod Nov 13 only moved the Studio page.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`randomNames` setting](random-names.md)
- [`NPC` record](../components/npc.md)

## Evidence

- Blank-world `nameFilterSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/nameFilterSettings.json`).
- `POST /validate` probes Dec 8, 2026: new entries, multi-word key, empty list, wrong types (wiki ai-instructions).
- Field survey, 2 real worlds per branch (75 entries).
- Patch notes: Alpha Jul 8, Prod Nov 13.
