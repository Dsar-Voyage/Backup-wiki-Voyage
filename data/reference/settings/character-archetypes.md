---
id: setting/characterArchetypes
kind: setting
title: "characterArchetypes"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# characterArchetypes

## What it is

A map of NPC personality archetypes (Survivor, Boss, Believer, Thrill-Seeker, and so on). Each text lists drives, traits, morality and relationships, and feeds generation of NPC details.

## Where it lives

`initialGameState.characterArchetypes`, a top-level world setting. The default `generateNPCDetails` section `personality_archetype_information` says the AI may receive archetype information.

## Shape

An object (a map) from an entry name to one string. The key is a free name; the value is plain text.

| Item | Value |
| --- | --- |
| Type | object, `{ "<name>": "<text>" }` |
| Required | yes (removing the key is an error; `{}` validates) |
| Blank-world default | 22 entries; each text is a short block with `Drives:`, `Traits:`, `Morality:` and `Relationships:` lines |
| Limit | no per-entry limit found |

Rules shared by the seed, archetype and encounter maps (validator, all branches, 2026-12-08): every value must be a string (a number or object value, or a list instead of a map, is `game-state.schema.invalid-value`); `{}` validates; removing the key is an error; new entry names validate; a single 60,000-character entry validated at draft and publish, so no per-entry limit was found.

Survey: 72 entries across the two surveyed worlds (a blank world has 44 for two worlds).

```json
"characterArchetypes": {
  "Survivor": "Drives:\n- staying alive\n\nTraits:\n- clever\n\nMorality: does what works"
}
```

Shortened sample of the blank-world shape; not validated as written. The full blank-world value validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Not tested yet. The patch notes link archetype sections to generating NPC details (Beta May 7); none of the sources shows the player's character creator reading them. Test: add an archetype with unmistakable traits, generate NPCs in a new game and read their personality text.

- Round 6 (Dec 9, 2026) did not settle it: one generated NPC (a faction member) showed no archetype field and no brass hand-lamp; new places were not checked for the archetype motif.

## Pitfalls

- **Using the name `archetypes`.** There is no such key; the three keys are `characterArchetypes`, `locationArchetypes`, `regionArchetypes`.
- **Wrong value type** is an error; use strings.
- **Removing the key** is an error; use `{}`.
- **Expecting authored NPCs to use them.** Not shown anywhere; they are for generated NPCs.

## Branch notes

Same default entries and validator answers on prod, beta and alpha (wiki field diff and probes, 2026-12-08: no differences). The Studio JSON editor validation for this map was corrected on Prod Oct 5.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)
- [`aiInstructions` setting](ai-instructions.md), [`authorSeeds` setting](author-seeds.md)
- [`NPC` record](../components/npc.md)

## Evidence

- Blank-world `characterArchetypes`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/characterArchetypes.json`).
- `POST /validate` probes of the five seed, archetype and encounter maps, draft and publish, Dec 8, 2026 (wiki ai-instructions).
- Field survey, 2 real worlds per branch: entry counts only (survey reads at most 50 entries per map per world).
- Official OpenAPI and agent guide: no schema for this setting.
- Patch note: Prod Oct 5 (editor validation); Beta May 7 (empty seed or archetype sections no longer fail detail generation).
