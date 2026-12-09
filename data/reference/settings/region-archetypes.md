---
id: setting/regionArchetypes
kind: setting
title: "regionArchetypes"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# regionArchetypes

## What it is

A map of region types (Disputed, Meeting, Secluded Haven, Frontier, Borderlands, and so on). Each text lists geography, dynamics and history, and feeds generation of region details.

## Where it lives

`initialGameState.regionArchetypes`, a top-level world setting. Used when the engine generates details for new regions (see the `generateRegionDetails` task and `locationSettings.newRegionGenerationEnabled`).

## Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text.

| Item | Value |
| --- | --- |
| Type | object, `{ "<name>": "<text>" }` |
| Required | yes (removing the key is an error; `{}` validates) |
| Blank-world default | 23 entries; each text is a short block with `Geography:` and `Dynamics:` lists and further headed sections |
| Limit | no per-entry limit found |

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found.

Survey: 63 entries across the two surveyed worlds (a blank world has 46 for two worlds).

```json
"regionArchetypes": {
  "Frontier": "Geography:\n- perilous terrain\n\nDynamics:\n- claim theft"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Not tested yet. The notes tie these sections to generating region details (Beta May 7). Test: add a distinctive archetype, enable new region generation, travel into a new region and read the generated region text.

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC (a faction member) showed no archetype field and no brass hand-lamp; new places were not checked for the archetype motif.

## Pitfalls

- **Wrong value type** is an error; use strings.
- **Removing the key** is an error; use `{}`.
- **Reusing a key** overwrites the entry; keys are unique names.

## Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`aiInstructions` setting](ai-instructions.md), [`locationArchetypes` setting](location-archetypes.md), [`locationSettings` setting](location-settings.md)
- [`Region` record](../components/region.md)

## Evidence

- Blank-world `regionArchetypes`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/regionArchetypes.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
