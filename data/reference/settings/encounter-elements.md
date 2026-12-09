---
id: setting/encounterElements
kind: setting
title: "encounterElements"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# encounterElements

## What it is

A map of building blocks for travel encounters: places (Inhabited Places, Criminal & Hidden), people (Travelers, Outlaws) and kinds of encounter (Combat & Danger, Aid & Rescue). Each value is a short bullet list the encounter writer can draw on.

## Where it lives

`initialGameState.encounterElements`, a top-level world setting. Works with `locationSettings.encountersEnabled` (default `false`) and the `generateEncounters` AI task.

## Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text.

| Item | Value |
| --- | --- |
| Type | object, `{ "<name>": "<text>" }` |
| Required | yes (removing the key is an error; `{}` validates) |
| Blank-world default | 21 entries; each text is a short bullet list, for example `- camps and outposts\n- villages and hamlets` |
| Limit | no per-entry limit found |

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found.

Survey: 40 entries across the two surveyed worlds (a blank world has 42 for two worlds).

```json
"encounterElements": {
  "Coast Hazards": "- storm surges\n- sinking mudflats\n- capsized boats"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

From Sept 2026 tests: the engine decides when travel is interrupted and the world's text only shapes what happens. `locationSettings.encountersEnabled` was the only setting that reliably stopped travel encounters. A marker line at the top of the `generateEncounters` custom section reached the story, so the encounter writer reads that task. No test isolated `encounterElements` entries themselves.

Not tested yet: whether a custom entry shows up in encounters; test by setting `encountersEnabled` true, replacing the map with one distinctive entry, and traveling several legs in a new game.

- Round 6 (Dec 9, 2026) did not settle it: with `encountersEnabled` true, two travel encounters happened, but neither used the single custom entry.

## Pitfalls

- **There is no `encounters` key.** The keys are `encounterElements`, the `generateEncounters` task and `locationSettings.encountersEnabled`.
- **Turning encounters off by editing this map.** Use `encountersEnabled`.
- **Wrong value type** (list or object) is an error; use strings.
- **A region described as dangerous** got local trouble even when an encounter rule said otherwise.

## Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`locationSettings` setting](location-settings.md), [`aiInstructions` setting](ai-instructions.md)
- [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Blank-world `encounterElements`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/encounterElements.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
