---
title: "Working with the v38 entity format"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Two copies of the same world compared after identical saves, Dec 2026"
  - "Live play logs of scripts checking traits on v38 worlds, Dec 2026"
  - "Production rollout of v38 observed on 2026-12-02"
  - "Official agent guide, full-document edits (valid keys are kept), fetched 2026-12-08"
  - "Official agent guide for each branch, sections World content shape and JSON key order (Template, Archived, Order, PATCH /worlds/{shortId}/order), fetched 2026-12-08"
  - "OpenAPI contract diff, production to alpha: PATCH /worlds/{shortId}/order request body (Area ordering by locationId), 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 2, 2026), Alpha (Dec 9, 2026)"
  - "Official alpha agent guide after compatibility revision 3 (Area.parentLocation; reordering a Location's Areas changes Location.entryAreaId), fetched 2026-12-09"
  - "POST /validate of an NPC whose type names the NPC type by name instead of id: warning invalid-reference, 2026-12-08, recorded in Factions, NPC types, lore and relationships"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: new records with 8-character keys kept them and 9-character keys got generated ids; the save renumbered Order and stored records in Order order"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "Daily refresh and POST /validate, 2026-12-15: production's blank world is v39 revision 9 and its agent guide and OpenAPI contract match beta's; the starter world validated at draft and publish on prod, beta and alpha only with lore, voice and trait-category names and text in Name and Description (otherwise \"WorldLore requires Description.\", \"WorldVoice requires Name.\", \"TraitCategory requires Name.\", game-state.entity.invariant, plus game-state.schema.unknown-field warnings for the old fields); alpha (revision 11) also required Name and Description on NPCType and StoryStart, with DamageAffinities and StartingItems components; Beta patch notes of December 14, 2026 (2.67.0)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), world files use the version 39 layout"
summary: "In v38, every record is stored as an entity in `initialGameState.entities`, keyed by an id."
---
In v38, every record is stored as an entity in `initialGameState.entities`, keyed by an id. Ids the server generates are 8 characters; records converted from older worlds mostly kept their names as ids. Knowing how v38 structures entities and assigns ids matters when you edit worlds or write scripts, because generated ids differ per world and script text is not converted to match them.

## Entity structure

Every record in `initialGameState.entities` is keyed by its id and holds this shape:

```
{id, components: {<Type>: {...}, Order: {order}, Template: {}}}
```

World-wide settings (`storySettings`, `itemSettings`, and so on) stay as top-level sections.

The official guide says the server manages two marker components: `Template` on world definitions (quests, traits, triggers and the other definition types) and `Archived` on hidden entities. That does not mean you can leave `Template` out of a document you send: {{template-rule}} `Archived` is not the place flag that keeps a location off the map; for that, see [Places: hidden, discovered and moving](places.md#known-and-hidden-are-two-flags). A parent component holds the ids and order of its own children, as a Location's `areas` does on production and beta. The official agent guide ("World content shape") lists which component replaced which old list and which ones you can edit.

## How record ids are assigned

How a record gets its id depends on whether it came from a converted older world or was added by a full-document save:

| Record | Assigned id |
| --- | --- |
| Converted record with no name collision | Mostly kept its name as its id |
| Converted record whose name collided with another type | Got a generated id |
| Converted premade character | Got a generated id |
| Record added by a full-document save under a key that is not a valid id | Server-generated 8-character id |

When older worlds were converted, records mostly kept their names as ids. Records whose name collided with a record of another type got generated ids instead, such as:

- A region and a location with the same name
- A location and a faction
- A trait and an item type
- A skill and an ability
- An NPC and an NPC type

All premade characters also got generated ids. Links between records use these ids, not names: `NPC.type` and the `npc-type` condition take the NPC type's id, for example ([Factions, NPC types, lore and relationships](factions-and-lore.md#linking-an-npc-to-its-type)).

A record that a full-document save adds keeps its key if the key is already a valid id (eight ASCII letters, digits, underscores or hyphens); under any other key it gets a server-generated 8-character id. That id is different in each world, so a test copy and the main world get different ids for the same new record. The save response maps your key to the new id in `data.entityIds`. A December 2026 save on prod matched this: new records under 8-character keys kept them, and records under 9-character keys got generated ids.

The same save renumbered `Order`. Records sent with `Order` 1, 2 and 3 came first, in that order, and the rest followed; the stored list and the `Order` values then agreed.

## Scripts and typed references

Typed references, conditions, and effects handle generated ids differently from script text:

- When older worlds were converted, typed references were converted to the new ids, while text inside scripts was not.
- On save, typed conditions and effects that name a new record are converted to its id, while script strings are not.

Because script text is not converted, scripts see ids instead of names for these records:

- For converted records with generated ids, `check({type: 'party-location'})` returns the location's id, not its display name.
- A script that pushes `{type: 'player-traits', value: '<new trait name>'}` silently does nothing, and `check({type: 'player-traits'})` shows the id.

Follow one rule when you work with new records whose ids the server generated: add, remove, and check them only through typed triggers. Let your script set a storage flag or write-boolean, and let a typed trigger read it and do the add or remove. Never hard-code a generated id, because it differs per world. If a script must name a new record, add it under your own valid 8-character key, which the official guide says is kept. [Trigger recipe 10](trigger-recipes.md#10-add-new-v38-records-through-typed-triggers) walks through the script-plus-typed-trigger pattern.

## Ordering records

World lists are sorted by the `Order` component (`{"order": number}`). The order of keys inside `entities` has no meaning. Entities with no `Order` come after the sorted ones, and leaving `Order` out of an existing record keeps its position (agent guide, "JSON key order").

To reorder a list without sending the whole world, call [`PATCH /worlds/{shortId}/order`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-patch-worlds-shortid-order) with `If-Match` and a body like this:

```json
{"component": "NPC", "keys": ["npc00002", "npc00001"]}
```

Listed entities come first, and unlisted entities keep their relative order after them. Only entities that moved get a new `Order`. Send `component` or `path`, not both. A path that names a world list, such as `{"path": ["npcs"]}`, is rejected with 400. To reorder keys inside an object, send `path` and `keys`; the path starts inside `initialGameState`. Arrays are not reorder targets. A concurrent change returns 412, so download the latest draft before you retry.

Areas are ordered by their location, and here the v38 and v39 layouts differ. Since December 15, 2026 all three branches are on v39, and production's agent guide shows only the v39 body:

| Layout | How to reorder the areas of one location |
| --- | --- |
| v38 (production before December 15, 2026) | `{"path": ["entities", "loc00001", "components", "Location", "areas"], "keys": ["area0002", "area0001"]}` |
| v39 (all three branches since December 15, 2026) | `{"component": "Area", "locationId": "loc00001", "keys": ["area0002", "area0001"]}` |

In v38 a Location lists its areas as `"areas": {"<areaId>": true}`. In v39 (alpha and beta since [December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456), production since December 15, 2026) an Area points to its Location through `Area.parentLocation` (since compatibility revision 3; on revision 2 it was `Transform.parentId`), so the order call names the location instead. In v39, the first Area after reordering becomes the Location's `entryAreaId` (agent guide; [Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)). We have not called this endpoint ourselves; the bodies above come from the agent guide and the OpenAPI contract.

## Upgrades and safe saves

Production moved to v38 on 2026-12-02, and the December 2 patch notes announced it: every record gets its own stable id, renames no longer break references, two records can share a name, and Studio shows a copyable id next to each record's title ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). Older worlds were upgraded when they were opened. For a short time, the production API returned v38 worlds with settings only and no records. Because of this, an old download-edit-save script could have saved a world with no records.

Production moved again, to v39 revision 9, on December 15, 2026: places became split place entities, and lore, voices, trait categories, narrative events, skills and resources keep their names and text in `Name` and `Description` ([Building and saving a world](save-a-world.md#record-names-live-in-name-and-description)). The production release post of that day names the change: realms, regions, locations, areas and factions group their settings under `components`, the other record types use the same format, existing worlds, saves and Character Passports convert automatically, and scripts and tools written for the old layout need updating ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). During that switch one of our tests got a sparse download without the place components; see [Check that a download is complete](save-a-world.md#check-that-a-download-is-complete).

> **Warning**
> Always download first, check `heroesVersion`, and compare record counts after any save.

## Summary

- Every v38 record is an entity in `initialGameState.entities` holding `{id, components: {<Type>: {...}, Order: {order}, Template: {}}}`, while world-wide settings (`storySettings`, `itemSettings`, and so on) stay top-level.
- Converted older worlds mostly kept record names as ids, except premade characters and records whose name collided with another type, which got generated ids.
- A record added by a full-document save keeps a key that is already a valid id; any other key gets a server-generated 8-character id mapped in `data.entityIds`, and that id differs per world.
- Add, remove, and check new records through typed triggers using a storage flag or write-boolean from your script, or give them your own valid 8-character keys; never hard-code generated ids.
- Reorder lists with `PATCH /worlds/{shortId}/order` and `{"component", "keys"}`. Areas reorder per location: by the Location's `areas` path in v38, by `component: "Area"` with `locationId` in v39 (all three branches since December 15, 2026).
- Always download first, check `heroesVersion`, and compare record counts after any save.

**Read more:** [Building and saving a world through the Creator API](save-a-world.md), [Saving and publishing safely through the API](safe-saves.md), [Trigger recipes](trigger-recipes.md), [Region maps and world maps](region-maps.md), [Places: hidden, discovered and moving](places.md), [Factions, NPC types, lore and relationships](factions-and-lore.md).
