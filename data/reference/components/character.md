---
id: component/Character
kind: component
title: "Character"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-27
published_because: [patch-note]
---
# Character

> Stub written by catalog.py. An agent fills every section below from evidence, then sets status.

## What it is

An empty marker component that the server puts on every NPC on beta and alpha. It says "this entity is a character". Creators do not need to write it.

## Where it lives

- `entities.<id>.components.Character`, next to `NPC`. All 1,034 surveyed NPCs have it when read through beta or alpha.
- It is not in the agent guide's list of components for any record, and the starter world does not send it.

## Shape

No known fields; the value is `{}`.

| Case | beta and alpha | prod |
|---|---|---|
| `"Character": {}` added to an NPC or a premade | valid | error: "Character requires Name.", "Character requires Description.", "Character requires MemoryEmbedding." |
| a field inside it | unknown-field warning | the same errors plus the warning |
| an entity with only `Character` | error: "Character requires Name." | the same errors |
| `Character`, `Name` and `Description`, with no `NPC` | valid | error: "Character requires MemoryEmbedding." |

Example (added to the starter NPC; valid at draft and publish on beta revision 30 and alpha revision 33, 2026-12-27): `"Character": {}`.

## How it works in play

Not tested yet. No source describes what the engine does with it.

## Pitfalls

- Do not add it by hand. A world read from beta or alpha carries it; prod refuses it.
- An entity with `Character` but no `NPC` validates on beta and alpha. It is not an NPC record, so do not use it as one.

## Branch notes

- beta and alpha: seen in the field survey since December 25, 2026. Rollout: npc-shared-components.
- prod v39.24: the validator knows the name but asks for `MemoryEmbedding`, a component the server writes.

## Related

[`NPC` record](npc.md), [`SimpleAbilities` record](simple-abilities.md), [`PremadeCharacter` record](premade-character.md), [`Name` record](name.md), [`Description` record](description.md)

## Evidence

- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- Field survey, beta and alpha, Dec 27, 2026.
