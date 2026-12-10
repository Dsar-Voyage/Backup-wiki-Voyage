---
id: component/Name
kind: component
title: "Name"
branches: [beta, alpha]
status: recheck
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Name

## What it is

`Name` holds the display name of an alpha entity. It carries the text that prod and beta store in each record's own `name` field. On alpha it is required on every place and every faction.

## Where it lives

- `initialGameState.entities.<id>.components.Name`, with one field, `name`.
- Required companion of `Place` roles ([`Place` record](place.md)) and of `Faction` ([`Faction` record](faction.md)).
- Other records refer to the entity by id, never by this name. The agent guide says to show creators `Name (ID)` and to rename by editing the name at the existing id.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes (field survey: set on all 3,251 records) | The display name. |

Survey of 2 real worlds read through alpha: 3,251 `Name` records = 3,117 places + 134 factions.

Example (the starter location's name, validated on alpha at draft and publish, 2026-12-08; unchanged on compatibility revision 3, 2026-12-09):

```json
"Name": { "name": "Gullhaven" }
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:

- The name is what players see: the story header ("Brightwater — Glassmarket Square"), map pins and the map title, Travel Update cards ("The party has arrived at Heron Ferry."), location cards and the journal's faction list ("Glasswright Guild").
- Two areas with the same name in different locations ("The Old Well" in Brightwater and in Heron Ferry, told apart by a red and a yellow bucket in their descriptions): "I walk to The Old Well." from Brightwater's square went to Brightwater's well, and the same words from Heron Ferry's landing went to Heron Ferry's well. Header, narration (bucket color) and the `party-area` condition all matched. Travel by name picked the area inside the party's current location.

Not tested yet: a same-name area typed from a third location (neither of the two), and two same-name locations.

## Pitfalls

- The empty component fails: a place role "requires Name" (`game-state.entity.invariant`).
- Do not use a place's name where an id is expected. Reference fields want ids; a name gives an invalid-reference warning or error.
- Same-name areas: on alpha v39 the area in the party's current location won (2 of 2 turns). The older field notes note (v37, prod) saw a trip by name land in another location's same-name area. Give areas distinct names when a player might name one from elsewhere.

## Branch notes

- alpha: separate `Name` component (`name`).
- prod and beta: the name is `name` inside each record's own component (`Region.name`, `Location.name`, `Area.name`, `Faction.name`, ...). There is no `Name` component.
- Other alpha record types that are not places or factions (NPC, Quest, Trait ...) still carry `name` inside their own component. Only places and factions moved to `Name`.

## Related

[`Description` record](description.md), [`Place` record](place.md), [`Faction` record](faction.md), [`PlacePaths` record](place-paths.md), [`Transform` record](transform.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: names in header, map, cards and journal; "I walk to The Old Well." from two locations reached each location's own well (header, narration and `party-area` logger agreed).
- Alpha starter world, validator at draft and publish, Dec 8, 2026.
- Field survey of 2 worlds read through alpha: 3,251 records, one string field.
- Wiki articles region-maps and factions-and-lore ("On alpha (v39)").
- Field notes note: field notes, "Names and records" (area names unique across the world, v37, Oct 19, 2026).
