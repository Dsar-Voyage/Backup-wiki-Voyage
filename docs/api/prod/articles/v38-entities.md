---
title: "Working with the v38 entity format"
section: guides
branches: [prod, beta]
verified: 2026-12-05
evidence:
  - "Two copies of the same world compared after identical saves, Dec 2026"
  - "Live play logs of scripts checking traits on v38 worlds, Dec 2026"
  - "Production rollout of v38 observed on 2026-12-02"
  - "Official agent guide, full-document edits (valid keys are kept), fetched 2026-12-08"
summary: "In v38, every record is stored as an entity in `initialGameState.entities`, keyed by an id."
---
In v38, every record is stored as an entity in `initialGameState.entities`, keyed by an id. Ids the server generates are 8 characters; records converted from older worlds mostly kept their names as ids. Knowing how v38 structures entities and assigns ids matters when you edit worlds or write scripts, because generated ids differ per world and script text is not converted to match them.

## Entity structure

Every record in `initialGameState.entities` is keyed by its id and holds this shape:

```
{id, components: {<Type>: {...}, Order: {order}, Template: {}}}
```

World-wide settings (`storySettings`, `itemSettings`, and so on) stay as top-level sections.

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

All premade characters also got generated ids.

A record that a full-document save adds keeps its key if the key is already a valid id (eight ASCII letters, digits, underscores or hyphens); under any other key it gets a server-generated 8-character id. That id is different in each world, so a test copy and the main world get different ids for the same new record. The save response maps your key to the new id in `data.entityIds`.

## Scripts and typed references

Typed references, conditions, and effects handle generated ids differently from script text:

- When older worlds were converted, typed references were converted to the new ids, while text inside scripts was not.
- On save, typed conditions and effects that name a new record are converted to its id, while script strings are not.

Because script text is not converted, scripts see ids instead of names for these records:

- For converted records with generated ids, `check({type: 'party-location'})` returns the location's id, not its display name.
- A script that pushes `{type: 'player-traits', value: '<new trait name>'}` silently does nothing, and `check({type: 'player-traits'})` shows the id.

Follow one rule when you work with new records whose ids the server generated: add, remove, and check them only through typed triggers. Let your script set a storage flag or write-boolean, and let a typed trigger read it and do the add or remove. Never hard-code a generated id, because it differs per world. If a script must name a new record, add it under your own valid 8-character key, which the official guide says is kept. [Trigger recipe 10](../guides/trigger-recipes.md#10-add-new-v38-records-through-typed-triggers) walks through the script-plus-typed-trigger pattern.

## Upgrades and safe saves

When production moved to v38 on 2026-12-02 (unannounced), it upgraded older worlds when they were opened. For a short time, the production API returned v38 worlds with settings only and no records. Because of this, an old download-edit-save script could have saved a world with no records.

> **Warning**
> Always download first, check `heroesVersion`, and compare record counts after any save.

## Summary

- Every v38 record is an entity in `initialGameState.entities` holding `{id, components: {<Type>: {...}, Order: {order}, Template: {}}}`, while world-wide settings (`storySettings`, `itemSettings`, and so on) stay top-level.
- Converted older worlds mostly kept record names as ids, except premade characters and records whose name collided with another type, which got generated ids.
- A record added by a full-document save keeps a key that is already a valid id; any other key gets a server-generated 8-character id mapped in `data.entityIds`, and that id differs per world.
- Add, remove, and check new records through typed triggers using a storage flag or write-boolean from your script, or give them your own valid 8-character keys; never hard-code generated ids.
- Always download first, check `heroesVersion`, and compare record counts after any save.
