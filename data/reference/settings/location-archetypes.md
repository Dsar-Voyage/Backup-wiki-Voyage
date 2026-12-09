---
id: setting/locationArchetypes
kind: setting
title: "locationArchetypes"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# locationArchetypes

## What it is

A map of location moods (Web of Corruption, Power Struggle, Exchange Hub, Sanctuary, and so on). Each text lists atmosphere, tensions and patterns, and feeds generation of location details.

## Where it lives

`initialGameState.locationArchetypes`, a top-level world setting. Used when the engine generates details for new locations (see the `generateLocationDetails` task).

## Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text.

| Item | Value |
| --- | --- |
| Type | object, `{ "<name>": "<text>" }` |
| Required | yes (removing the key is an error; `{}` validates) |
| Blank-world default | 11 entries; each text is a short block with `Atmosphere:`, `Tensions:` and `Patterns:` lists |
| Limit | no per-entry limit found |

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found.

Survey: 38 entries across the two surveyed worlds (a blank world has 22 for two worlds).

```json
"locationArchetypes": {
  "Exchange Hub": "Atmosphere:\n- bustling activity\n\nTensions:\n- competition vs cooperation"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Not tested yet. The notes tie these sections to generating location details (Beta May 7). Test: add one archetype with a strong visual motif, travel to a generated location in a new game, and read its description.

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC (a faction member) showed no archetype field and no brass hand-lamp; new places were not checked for the archetype motif.

## Pitfalls

- **Wrong value type** is an error; use strings.
- **Removing the key** is an error; use `{}`.
- **Expecting authored locations to change.** They are for generated places.

## Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`aiInstructions` setting](ai-instructions.md), [`regionArchetypes` setting](region-archetypes.md), [`locationSettings` setting](location-settings.md)
- [`Location` record](../components/location.md)

## Evidence

- Blank-world `locationArchetypes`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/locationArchetypes.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
