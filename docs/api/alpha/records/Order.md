# Companion component `Order` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-24 UTC.

## What it is

`Order` sets an entity's position within its world list: NPCs, traits, triggers, game modes and so on. It is a number. List order matters: for triggers it is the run order, for game modes and trait categories it is the order players see. [official]

## Where it lives

- `initialGameState.entities.<id>.components.Order`, `{ "order": <number> }`. 12,712 surveyed records carry it, across record types. The blank world's skills, story start and social triggers have it. [survey]
- The order of keys inside `entities` has no meaning. Entities without `Order` follow the sorted ones. [official]
- Reordered with `PATCH /worlds/{shortId}/order`. [official]

## Shape

Example (from the blank world's skills, as downloaded): [official]

```json
"Order": { "order": 0 }
```

Validated as part of a record on prod, beta and alpha (for instance two game modes with `Order` 0 and 1, 0 errors, 0 warnings, 2026-12-08). A bare `Order` on its own is not separately probed. [validator 2026-12-08]

Reorder call (from the agent guide; not called by the wiki): `PATCH /worlds/{shortId}/order` with `If-Match` and `{"component": "NPC", "keys": ["npc00002", "npc00001"]}`. Listed entities come first; unlisted keep their relative order after them; only moved entities get a new `Order`. Send `component` or `path`, not both; a path naming a world list (`["npcs"]`) is rejected with 400. Areas: prod and beta use the path `["entities", "<locId>", "components", "Location", "areas"]`; alpha uses `{"component": "Area", "locationId": ..., "keys": [...]}`. [official]

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): three planning-phase triggers given `Order` 1, 2 and 3 (placed in the file in reverse) ran 1, 2, 3 on two turns. The full-document save renumbered `Order` and stored the records in that order. Player setup lists game modes and trait categories in the order set in Studio (Prod Sep 28 notes). [tested prod v38 2026-12-09] [retest due]

Not tested yet: the PATCH order endpoint and area ordering. [not yet tested]

## Pitfalls

- Omitting `Order` from an existing record keeps its position; omitting it from a new one puts it after the sorted records. [tested prod v38 2026-12-09] [retest due]
- Before v38, a trigger listed before the trigger that changed its source value lagged one tick; list sources first. [tested prod v38 2026-12-09] [retest due]
- Previously published worlds need a republish to use new game-mode ordering (Alpha Sep 23 note). [tested alpha]
- Arrays are not reorder targets; integer-key objects must stay ascending. [tested prod v38 2026-12-09] [retest due]

## Branch notes

- Same marker on all branches; area ordering differs (see Shape). [validator 2026-12-23]

Evidence:
- Official agent guide "JSON key order" and OpenAPI `PATCH /worlds/{shortId}/order`, all branches, fetched Dec 8, 2026.
- Field survey: 12,712 `Order` records (`order` number).
- Live play: Dec 8-9, 2026 prod v38 (trigger-phases and v38-entities articles).
