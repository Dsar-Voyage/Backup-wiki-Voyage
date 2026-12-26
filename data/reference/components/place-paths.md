---
id: component/PlacePaths
kind: component
title: "PlacePaths"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-23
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

- An id that does not exist is only a warning on every branch (prod checked 2026-12-23 at draft and publish): ""nope0001" does not exist. Choose an existing Place or remove this reference." Check path ids yourself.
- Paths are not walls: the narrator traveled to places no path listed. Use `location-hidden` or story rules to block a place.
- Same-name areas: on alpha v39 "I walk to The Old Well." went to the well inside the party's current location (2 of 2). An older v37 note saw a trip land in another location's same-name area; keep area names distinct when they could be confused from elsewhere.

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; compatibility revision 24 on 2026-12-23): on Area entities, the same answers as beta and alpha: a one-way path, a path to itself and a path to a Location validate, and on a Location it fails with `spatial-edit`. A missing id was an error at revision 14 (2026-12-21) and is only a warning at revision 24. Live play on prod in this shape: not tested yet.
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): `PlacePaths.placeIds` on Area entities, as on alpha; the beta starter world's two areas link each other this way and validate. The beta note also says paths to a specific area take the party straight there (alpha Dec 7 note; untested on beta). beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: `PlacePaths.placeIds` on Area entities (revisions 2 and 3). prod, and beta before 2026-12-09: `Area.paths` (array of area ids, required). `paths` is required by the prod validator ("Expecting Array<string> ... paths").

## Related

[`Area` record](area.md), [`Place` record](place.md), [`Name` record](name.md), [`Transform` record](transform.md), [`Location` record](location.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [`party-area` condition](../conditions/party-area.md)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: walk inside a location along a path; one-turn trip along a path to another location's landing; `nearbyPaths` read in the Party editor; trips with no path; "Wilderness" read on the no-path arrival turn.
- Validator, Dec 9, 2026: the test world's areas with cross-location ids and `[]`, valid at draft and publish.
- Alpha probes in the places article (empty `PlacePaths`, bad id), Dec 8, 2026; alpha link probes `links.json` (Area `placeIds` bad id -> error).
- Alpha starter world validated, Dec 8, 2026; field survey 1,976 records.
- Alpha patch notes Dec 7, 2026 (paths to an Area, starting elevation), via wiki region-maps.
- Field notes, "Names and records".
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools); the place and faction probes of Dec 21, 2026 rerun on prod at revision 24 (`rollout_probes_1223_prod.txt`).
