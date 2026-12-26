---
id: component/StartingItems
kind: component
title: "StartingItems"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-23
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html
---
# StartingItems

## What it is

`StartingItems` lists the items a character gets from a trait, a story start or a skill.

## Where it lives

- `initialGameState.entities.<id>.components.StartingItems`, next to `Trait`, `StoryStart` or `Skill`.
- Points at `ItemDefinition` entities by id.
- Items for every new character are a world setting instead: `itemSettings.startingItems` (see [`itemSettings` setting](../settings/item-settings.md)).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `items` | array | no | `[]` and an empty component validate. |
| `items[].item` | string | yes | Item entity id. |
| `items[].quantity` | number | yes | No range check: 0, -1, 1.5 and 1000 validated. |

Example (validated on prod, beta and alpha at draft and publish on a trait, a story start and a skill, 0 errors, 0 warnings, 2026-12-23):

```json
"StartingItems": { "items": [{ "item": "item0001", "quantity": 1 }] }
```

## How it works in play

Not tested yet in this component form. In the old field, a story start's items arrived, and arrived equipped (prod v38, December 8-9, 2026). See [`StoryStart` record](story-start.md).

Not tested yet: items from a trait or a skill; the same item from two sources; a quantity of 0 or less.

## Pitfalls

- A missing id, or an item name instead of an id, is only a warning (`game-state.invariant.invalid-reference`, "Allowed IDs: Gutting Knife (item0001)."). The world publishes and the item never arrives by that id. Check ids yourself.
- `startingItems` left inside `Trait` or `StoryStart` (the old shape) is only a `game-state.schema.unknown-field` warning ("may have no effect").
- `quantity` is required and must be a number: "Expecting number at ... quantity but instead got: undefined".
- The validator accepts a negative or fractional quantity. Use whole numbers from 1.
- On an NPC, item or location it fails with `game-state.invariant.spatial-edit`: "StartingItems.items is managed by the game for this entity."

## Branch notes

- prod: on skills since 2.67.3 (December 15, 2026); on traits and story starts since revision 24 (December 22, 2.69.3).
- beta: revision 24, the same answers as prod.
- alpha: first here (skills December 11, story starts December 14, traits December 17). Revision 30 gives the same answers.
- Before that the list was `startingItems` inside each record.

## Related

[`Trait` record](trait.md), [`StoryStart` record](story-start.md), [`Skill` record](skill.md), [`ItemDefinition` record](item-definition.md), [Items: definitions, settings, shops and rewards](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)

## Evidence

- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, Dec 23, 2026: optional on `Skill`, `StoryStart` and `Trait`.
- Field survey, 2 worlds, the same on every branch: 281 records, 419 items, each with `item` and `quantity`.
- Link probes `sources/<branch>/examples/links.json`: a bad item id is a warning.
- Patch notes: Alpha December 11, 14 and 17, 2026; Production December 22, 2026, wiki changelog `prod/changelog.html#r-manual-c204e3a73bd5`.
