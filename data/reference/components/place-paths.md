---
id: component/PlacePaths
kind: component
title: "PlacePaths"
branches: [beta, alpha]
status: recheck
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# PlacePaths

## What it is

`PlacePaths` lists the places an alpha area connects to, so the party can walk from one area to the next. It is the alpha form of the prod `Area.paths` list.

## Where it lives

- `initialGameState.entities.<areaId>.components.PlacePaths`, on Area entities (not on locations).
- Survey: 1,976 records, one per area (prod has 1,977 `paths` lists; the counts are close, not identical).
- The starter world's two areas point at each other.
- In play the Party entity carries a `nearbyPaths` list built from the current area's paths (see How it works in play).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `placeIds` | array of strings | yes inside the component | Entity ids that carry `Place`, including areas of other locations. `[]` is accepted. An empty component (no field) failed with "Expecting Array<string>". An id that is not a place failed with `game-state.entity.invariant`: "Expected ... to reference an entity with Place." |

Example (a market square with paths to two areas of its own town and to the landing of another location; validated on alpha at draft and publish, 0 errors, 0 warnings, inside a revision-2 upload converted to revision 3, 2026-12-09):

```json
"PlacePaths": { "placeIds": ["zqare012", "zqare013", "zqare021"] }
```

A dead end, `"PlacePaths": { "placeIds": [] }`, validated in the same world.

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:

- Walking along a path inside one location ("I take the path from the square to Millrace Walk.") took one turn; header, narration and the `party-area` condition agreed.
- A path to an area of another location: from Millrace Walk, "I walk back through Glassmarket Square and follow the road to the Ferry Landing." reached Heron Ferry's Ferry Landing in one turn, passing through the square ("passes through Glassmarket Square ... and follows the cobbled road out of Brightwater"), with a Travel Update card "The party has arrived at Heron Ferry. Traveled East". Scripts in the planning phase already read the new location and area that turn. The landing was also Heron Ferry's entry area, so this does not show whether a path to a non-entry area takes the party past the entry area (alpha Dec 7 note).
- At Ferry Landing (paths: the square and the Toll Booth) the Party's `nearbyPaths` was the Toll Booth, an unknown 8-character id and the square. The extra id was not an authored place; the engine had added it.
- Travel that no path covers still worked: a trip to a cave whose area has `placeIds` `[]` took one turn, and a walk from Ferry Landing to a well two steps away (via the Toll Booth) took one turn. On the cave trip, scripts and state-phase conditions read the party place as "Wilderness" that turn; the next turn read the cave. On the path trip they read the destination at once.

Not tested yet: a path to a non-entry area of another location; whether the party ever refuses a trip because no path exists; starting elevation of the start Area (alpha Dec 7 note; no authorable `z` on revision 3).

## Pitfalls

- A wrong id is an error on alpha. On prod a bad area id in `paths` is not covered by the stored probes.
- Paths are not walls: the narrator traveled to places no path listed. Use `location-hidden` or story rules to block a place.
- Same-name areas: on alpha v39 "I walk to The Old Well." went to the well inside the party's current location (2 of 2). An older v37 note saw a trip land in another location's same-name area; keep area names distinct when they could be confused from elsewhere.

## Branch notes

- alpha: `PlacePaths.placeIds` on Area entities (revisions 2 and 3). prod and beta: `Area.paths` (array of area ids, required). `paths` is required by the prod validator ("Expecting Array<string> ... paths").

## Related

[`Area` record](area.md), [`Place` record](place.md), [`Name` record](name.md), [`Transform` record](transform.md), [`Location` record](location.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [`party-area` condition](../conditions/party-area.md)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: walk inside a location along a path; one-turn trip along a path to another location's landing; `nearbyPaths` read in the Party editor; trips with no path; "Wilderness" read on the no-path arrival turn.
- Validator, Dec 9, 2026: the test world's areas with cross-location ids and `[]`, valid at draft and publish.
- Alpha probes in the places article (empty `PlacePaths`, bad id), Dec 8, 2026; alpha link probes `links.json` (Area `placeIds` bad id -> error).
- Alpha starter world validated, Dec 8, 2026; field survey 1,976 records.
- Alpha patch notes Dec 7, 2026 (paths to an Area, starting elevation), via wiki region-maps.
- Field notes, "Names and records".
