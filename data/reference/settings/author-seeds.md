---
id: setting/authorSeeds
kind: setting
title: "authorSeeds"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# authorSeeds

## What it is

A map of author-style entries (for example a named fantasy author mapped to five lines about how that author shows characters). The text is meant to flavor generated NPC details.

## Where it lives

`initialGameState.authorSeeds`, a top-level world setting. The default `generateNPCDetails` text tells the AI it "will be provided with author information", but no source says how an entry is picked.

## Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text.

| Item | Value |
| --- | --- |
| Type | object, `{ "<name>": "<text>" }` |
| Required | yes (removing the key is an error; `{}` validates) |
| Blank-world default | 19 entries; each text is five lines starting "You show characters through ...", "You focus on ...", and so on |
| Limit | no per-entry limit found |

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found.

Survey: 21 entries across the two surveyed worlds (a blank world has 19 per world).

```json
"authorSeeds": {
  "Example Author": "You show characters through how they handle money\nYou focus on small debts"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Not tested yet. No source shows how an entry is chosen or whether it reaches the narrator. Test: replace the map with one entry whose lines force a visible habit (a catchphrase), generate several NPCs in a new game, and check for the habit. The patch notes tie seed and archetype sections to generating NPC, location and region details (Beta May 7).

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC had no bird-name nickname; the left-hand detail was not seen.

## Pitfalls

- **Assuming a seed is picked by name.** No source says so. Treat the whole map as optional flavor.
- **Wrong value type** (list or number) is an error. Keep strings.
- **Removing the key** is an error; use `{}` to empty it.

## Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`aiInstructions` setting](ai-instructions.md)
- [`characterArchetypes` setting](character-archetypes.md), [`locationArchetypes` setting](location-archetypes.md), [`regionArchetypes` setting](region-archetypes.md)
- [`NPC` record](../components/npc.md)

## Evidence

- Blank-world `authorSeeds`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/authorSeeds.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
