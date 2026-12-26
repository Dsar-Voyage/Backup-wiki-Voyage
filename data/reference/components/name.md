---
id: component/Name
kind: component
title: "Name"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-24
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Name

## What it is

`Name` holds the display name of an entity. All three branches use it. It replaced the `name` field inside each record. Creators set it on every place, faction and most world definitions; on beta and alpha also on NPCs and items.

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
An empty string (`""`) validated on a location on all branches (2026-12-24), so check names yourself.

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

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; revision 24 on 2026-12-24): required on every realm, region, location, area and faction. The survey through prod has 13,246 `Name` records, including traits, abilities, triggers, quests, lore, voices and narrative events.
- **Prod is stricter than beta and alpha here.** On prod a place or faction without `Name` fails (`game-state.entity.invariant`, "Location requires Name."). Beta (revision 30) and alpha (revision 32) accept it with no message, so a missing name can slip through there.
- beta (revision 30, seen 2026-12-24) and alpha (since revision 30, December 22): also on NPCs. Rollout: npc-shared-components.
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): separate `Name` component on places and factions, as on alpha. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: separate `Name` component (`name`).
- prod before 2026-12-15, and beta before 2026-12-09: the name is `name` inside each record's own component (`Region.name`, `Location.name`, `Area.name`, `Faction.name`, ...). There is no `Name` component.
- Still inside the record: on prod `NPC.name`, `ItemDefinition.name` and `PremadeCharacter.name`; on beta `PremadeCharacter.name`. Alpha moved premades too (revision 32, seen 2026-12-24; rollout premade-character-components).

## Related

[`Description` record](description.md), [`Place` record](place.md), [`Faction` record](faction.md), [`PlacePaths` record](place-paths.md), [`Transform` record](transform.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: names in header, map, cards and journal; "I walk to The Old Well." from two locations reached each location's own well (header, narration and `party-area` logger agreed).
- Alpha starter world, validator at draft and publish, Dec 8, 2026.
- Field survey of 2 worlds read through alpha: 3,251 records, one string field.
- Wiki articles region-maps and factions-and-lore ("On alpha (v39)").
- Field notes note: field notes, "Names and records" (area names unique across the world, v37, Oct 19, 2026).
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
