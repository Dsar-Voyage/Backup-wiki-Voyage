---
id: component/Order
kind: component
title: "Order"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html
---
# Order

## What it is

`Order` sets an entity's position within its world list: NPCs, traits, triggers, game modes and so on. It is a number. List order matters: for triggers it is the run order, for game modes and trait categories it is the order players see.

## Where it lives

- `initialGameState.entities.<id>.components.Order`, `{ "order": <number> }`. 12,712 surveyed records carry it, across record types. The blank world's skills, story start and social triggers have it.
- The order of keys inside `entities` has no meaning. Entities without `Order` follow the sorted ones.
- Reordered with `PATCH /worlds/{shortId}/order`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `order` | number | yes inside the component | |

Example (from the blank world's skills, as downloaded):

```json
"Order": { "order": 0 }
```

Validated as part of a record on prod, beta and alpha (for instance two game modes with `Order` 0 and 1, 0 errors, 0 warnings, 2026-12-08). A bare `Order` on its own is not separately probed.

Reorder call (from the agent guide; not called by the wiki): `PATCH /worlds/{shortId}/order` with `If-Match` and `{"component": "NPC", "keys": ["npc00002", "npc00001"]}`. Listed entities come first; unlisted keep their relative order after them; only moved entities get a new `Order`. Send `component` or `path`, not both; a path naming a world list (`["npcs"]`) is rejected with 400. Areas: prod and beta use the path `["entities", "<locId>", "components", "Location", "areas"]`; alpha uses `{"component": "Area", "locationId": ..., "keys": [...]}`.

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): three planning-phase triggers given `Order` 1, 2 and 3 (placed in the file in reverse) ran 1, 2, 3 on two turns. The full-document save renumbered `Order` and stored the records in that order. Player setup lists game modes and trait categories in the order set in Studio (Prod Sep 28 notes).

Not tested yet: the PATCH order endpoint and area ordering.

## Pitfalls

- Omitting `Order` from an existing record keeps its position; omitting it from a new one puts it after the sorted records.
- Before v38, a trigger listed before the trigger that changed its source value lagged one tick; list sources first.
- Previously published worlds need a republish to use new game-mode ordering (Alpha Sep 23 note).
- Arrays are not reorder targets; integer-key objects must stay ascending.

## Branch notes

- Same marker on all branches; area ordering differs (see Shape).

## Related

[`TriggerDefinition` record](trigger-definition.md), [`GameMode` record](game-mode.md), [`TraitCategory` record](trait-category.md), [`Template` record](template.md), [Working with the v38 entity format](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html), [Trigger phases and same-turn order](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html), [Game modes and difficulty](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/game-modes.html)

## Evidence

- Official agent guide "JSON key order" and OpenAPI `PATCH /worlds/{shortId}/order`, all branches, fetched Dec 8, 2026.
- Field survey: 12,712 `Order` records (`order` number).
- Live play: Dec 8-9, 2026 prod v38 (trigger-phases and v38-entities articles).
