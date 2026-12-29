# Companion component `Character` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-29 UTC.

## What it is

An empty marker component that the server puts on every NPC on beta and alpha. It says "this entity is a character". Creators do not need to write it. [official]

## Where it lives

- `entities.<id>.components.Character`, next to `NPC`. All 1,034 surveyed NPCs have it when read through beta or alpha. [survey]
- It is not in the agent guide's list of components for any record, and the starter world does not send it. [validator 2026-12-27]

## Shape

No known fields; the value is `{}`. [validator 2026-12-27]

Example (added to the starter NPC; valid at draft and publish on beta revision 30 and alpha revision 33, 2026-12-27): `"Character": {}`. [validator 2026-12-27]

## How it works in play

Not tested yet. No source describes what the engine does with it. [not yet tested]

## Pitfalls

- Do not add it by hand. A world read from beta or alpha carries it; prod refuses it. [not yet tested]
- An entity with `Character` but no `NPC` validates on beta and alpha. It is not an NPC record, so do not use it as one. [validator 2026-12-27]

## Branch notes

- beta and alpha: seen in the field survey since December 25, 2026. Rollout: npc-shared-components. [survey]
- prod v39.24: the validator knows the name but asks for `MemoryEmbedding`, a component the server writes. [validator 2026-12-27]

Evidence:
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- Field survey, beta and alpha, Dec 27, 2026.
