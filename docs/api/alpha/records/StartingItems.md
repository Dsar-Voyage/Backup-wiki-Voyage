# Companion component `StartingItems` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC.

## What it is

`StartingItems` lists the items a character gets from a trait, a story start or a skill. [official]

## Where it lives

- `initialGameState.entities.<id>.components.StartingItems`, next to `Trait`, `StoryStart` or `Skill`. [official]
- Points at `ItemDefinition` entities by id. [official]
- Items for every new character are a world setting instead: `itemSettings.startingItems` (see `itemSettings` setting). [official]

## Shape

Example (validated on prod, beta and alpha at draft and publish on a trait, a story start and a skill, 0 errors, 0 warnings, 2026-12-23): [validator 2026-12-23]

```json
"StartingItems": { "items": [{ "item": "item0001", "quantity": 1 }] }
```

## How it works in play

Not tested yet in this component form. In the old field, a story start's items arrived, and arrived equipped (prod v38, December 8-9, 2026). See `StoryStart` record. [not yet tested]

Not tested yet: items from a trait or a skill; the same item from two sources; a quantity of 0 or less. [not yet tested]

## Pitfalls

- A missing id, or an item name instead of an id, is only a warning (`game-state.invariant.invalid-reference`, "Allowed IDs: Gutting Knife (item0001)."). The world publishes and the item never arrives by that id. Check ids yourself. [validator 2026-12-26]
- `startingItems` left inside `Trait` or `StoryStart` (the old shape) is only a `game-state.schema.unknown-field` warning ("may have no effect"). [validator 2026-12-26]
- `quantity` is required and must be a number: "Expecting number at ... quantity but instead got: undefined". [validator 2026-12-26]
- The validator accepts a negative or fractional quantity. Use whole numbers from 1. [validator 2026-12-26]
- On an NPC, item or location it fails with `game-state.invariant.spatial-edit`: "StartingItems.items is managed by the game for this entity." [validator 2026-12-26]

## Branch notes

- prod: on skills since 2.67.3 (December 15, 2026); on traits and story starts since revision 24 (December 22, 2.69.3). [validator 2026-12-15]
- beta: revision 24, the same answers as prod. [validator 2026-12-26]
- alpha: first here (skills December 11, story starts December 14, traits December 17). Revision 30 gives the same answers. [validator 2026-12-26]
- Before that the list was `startingItems` inside each record. [validator 2026-12-26]

Evidence:
- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, Dec 23, 2026: optional on `Skill`, `StoryStart` and `Trait`.
- Field survey, 2 worlds, the same on every branch: 281 records, 419 items, each with `item` and `quantity`.
- Link probes `sources/<branch>/examples/links.json`: a bad item id is a warning.
- Patch notes: Alpha December 11, 14 and 17, 2026; Production December 22, 2026, wiki changelog `prod/changelog.html#r-manual-c204e3a73bd5`.
