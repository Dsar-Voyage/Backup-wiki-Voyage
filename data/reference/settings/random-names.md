---
id: setting/randomNames
kind: setting
title: "randomNames"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# randomNames

## What it is

`randomNames` holds two lists of names, `male` and `female`, that the engine can draw on for random names.

## Where it lives

`initialGameState.randomNames`, a top-level world setting. No source says which feature draws from it (character creator, NPC generation or both).

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `male` | array of strings | yes | 63 names (Alaric, Alistair, Atlas, Aurelius, Bastian, Blade, ...) |
| `female` | array of strings | yes | 63 names (Arabella, Aria, Astrid, Aurora, Aurelia, Belladonna, ...) |

- Empty lists validate; a list of 5,000 names validated.
- A third list (for example `neutral`) draws the warning `game-state.schema.unknown-field` ("may have no effect").
- Survey: both worlds per branch carry both lists.

```json
"randomNames": { "male": ["Alaric", "Atlas"], "female": ["Arabella", "Astrid"] }
```

Shortened blank-world shape; not validated as written. The full blank-world value validated at draft and publish on all three branches (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): the character creator's random-name button gave three names (Persimmon, Quillon, Wilhelmina), all from the world's lists. One generated NPC (Beryl Stone) was not from the lists.

Not tested yet: whether generated NPCs draw from the lists (one sample did not).

## Pitfalls

- **Adding a `neutral` or other list** only warns and has no known effect.
- **Removing a list** is a `game-state.schema.invalid-value` error; send `[]`.
- **Overlap with `nameFilterSettings`**: banned names are replaced by the filter, see [`nameFilterSettings` setting](name-filter-settings.md).

## Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences).

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`nameFilterSettings` setting](name-filter-settings.md)
- [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)

## Evidence

- Blank-world `randomNames`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/randomNames.json`).
- `POST /validate` probes Dec 8, 2026: empty lists, 5,000 names, third list (wiki ai-instructions).
- Field survey, 2 real worlds per branch.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 steps 0, 5.
