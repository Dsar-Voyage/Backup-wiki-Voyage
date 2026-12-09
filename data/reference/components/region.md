---
id: component/Region
kind: component
title: "Region"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Region

## What it is

A region is one cell of Voyage's world map: it has a position, usually one square map image, and holds locations. A grid of regions is the world map, so region records and art decide whether players see one continuous map.

## Where it lives

- Prod and beta: entity with a `Region` component. `Region.realm` links up to a realm; each `Location.region` links down. Map-wide behavior is in `initialGameState.locationSettings` (`regionSize`, `regionMapBorderFeatheringEnabled`, ...).
- Alpha: `Region` is an empty role on a place entity (see [`Place` record](place.md)); fields moved to [`Name` record](name.md), [`Description` record](description.md), `Region.parentRealm` (compatibility revision 3, since 2026-12-09; revision 2 used `Transform.parentId`), `Region.gridPosition` (whole-number `x`, `y`, one region per cell per realm), [`Discovery` record](discovery.md), [`SceneImages` record](scene-images.md), [`Secrets` record](secrets.md), [`NPCLevelRange` record](npc-level-range.md), [`FactionPresence` record](faction-presence.md).
- Triggers: `known-entity`, `party-region` (effect and condition), `npc-region` (matches by id), `location-move` (a location can move into a region).

## Shape

Prod and beta (empty-record probe plus survey of 765 regions):

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `basicInfo` | string | yes | 4,000 characters at publish, 6,000 in a draft. |
| `x`, `y` | number | yes | Finite numbers (`game-state.invariant.invalid-map-number`: "x must be a finite number."). |
| `realm` | string | no (set on all surveyed) | Realm id. |
| `factions` | array of faction ids | no (273 of 765) | A bad id is a warning (`invalid-reference`). |
| `hiddenInfo` | string | no (287) | Hidden text, 4,000 / 6,000. |
| `npcLevelRange` | `{min, max}` numbers | no (191) | |
| `initialKnown` | boolean | no (582) | |
| `images.map.imageUrl` | string | no (764) | Map image. |
| `images.map.crop` | `{focus: {x, y}, zoom}` | with the image | Studio saves it; field notes note: without `crop` the draft failed (v37). |

`hidden` on a Region draws an unknown-field warning. Example (the starter region, validated at draft and publish on prod and beta, 2026-12-08):

```json
"regn0001": {
  "id": "regn0001",
  "components": {
    "Region": {
      "name": "Saltmarsh Coast",
      "basicInfo": "A windy coast of marsh and fishing villages.",
      "x": 0,
      "y": 0,
      "realm": "realm001",
      "factions": ["fact0001"]
    }
  }
}
```

The alpha shape of the same region, revision 2 (validated on alpha, 0 errors, 0 warnings, 2026-12-08), is in the wiki region-maps article: `Region`, `Place`, `Name`, `Description`, `Transform` with `parentId` of the realm, `Discovery`, optional `SceneImages.map`, `Secrets`, `NPCLevelRange`, `FactionPresence`. Revision 3 (alpha, 2026-12-09): `Region: {"parentRealm": "realm001"}` and no `Transform` (a `Transform` on a region fails at import: "can only supply components.Transform.position.x and y on a Location"); placement is `Region.gridPosition` with whole-number `x` and `y`, one region per cell per realm (alpha agent guide). A revision-2 region at `Transform.position.x` 100 was converted to `gridPosition` (1, 0).

Region art upload: target `REGION_MAP_IMAGE`, at least 600 x 600, 1000 x 1000 recommended, at most 5 MiB (PNG, JPEG, WebP).

## How it works in play

- Live (private production test world, v38, Dec 8-9, 2026): one question naming an undiscovered region discovered it and its realm. A location that the story never named, inside a just-discovered region, stayed undiscovered. Moving a location (party aboard) into an undiscovered region made that region known, and the map showed the new region.
- Live (Oct 2026, large world): with `regionMapBorderFeatheringEnabled` on, region images showed blurred edges; with it off, neighbors lined up as one map. Field notes note (v37): the house setting is off.
- Patch notes (not tested by us): undiscovered regions show as fog with a "?" (Prod Nov 2, 2026); the narrator gets no details about undiscovered neighbors (Alpha Oct 28); in-game Studio can reveal an undiscovered region (Prod Dec 2).
- Field notes (v37): `regionSize` is the region's width in km and the figure reaches the prose; distance is the straight-line pin distance in km.

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: a region's `NPCLevelRange` 7-9 showed in the map title ("Lanternmere Vale (Lvl 7-9)") and a story-introduced NPC in a town of that region came in at level 7; a location's own range (40-42) won over it for an NPC created there. A region with `Discovery.initialKnown` false stayed unknown and off the map for 14 turns, also after a location was moved into it while the party was not aboard. Region `Secrets` came up in gossip unasked and in full when asked about legends. The story header showed no region name; it showed "Wilderness" outside locations.

Not tested yet: Studio region reveal, region discovery by mention on alpha, region art through alpha `SceneImages`, `gridPosition` conflicts.

- Tested (v38, prod, round 6, Dec 9, 2026): `npcLevelRange` 40-45 gave a generated NPC at level 40. `party-region` set to the region landed the party with location and area both "Wilderness" ("Traveled North").

## Pitfalls

- A region needs numeric `x` and `y`; otherwise `invalid-map-number`.
- A location more than 50 units from its region's center warns `invalid-map`; coordinates are local to the region.
- Feathering on makes regions look blurred at the edges; check older worlds.
- On alpha there are no `x` and `y`. Revision 2 used `Transform.position`; revision 3 uses `Region.gridPosition` (whole numbers) and the parent in `Region.parentRealm`.
- Players see no hidden region art at first; plan the opening view.

## Branch notes

- prod and beta (v38): fields above.
- alpha (v39): split into components; notes in Where it lives. Compatibility revision 3 (seen 2026-12-09): `parentRealm` and `gridPosition` in `Region`, server-managed `Transform`. A `factions` list inside `Region` fails ("Expecting EmptyPlaceRole").
- Patch notes by branch: region discovery Alpha Oct 28, Beta Oct 29, Prod Nov 2; Studio region reveal Alpha Nov 20, Beta Nov 30, Prod Dec 2, 2026.

## Related

[`Realm` record](realm.md), [`Location` record](location.md), [`Area` record](area.md), [`Faction` record](faction.md), [`Discovery` record](discovery.md), [`Place` record](place.md), [`SceneImages` record](scene-images.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [`locationSettings` setting](../settings/location-settings.md), [`party-region` effect](../effects/party-region.md), [`npc-region` condition](../conditions/npc-region.md)

## Evidence

- Validator probe of empty Region (prod, beta, alpha), starter world validated at draft and publish, Dec 8, 2026.
- Field survey of 765 regions on each branch.
- Live play: private production test world, engine v38, Dec 8-9, 2026; large-world play Oct 2026 (feathering).
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: map title with level range, NPC levels from region and location ranges, undiscovered region kept unknown, region `Secrets` in gossip.
- Test-world build notes, alpha, Dec 9, 2026: revision-3 `parentRealm`, `gridPosition`, import error for region `Transform`, conversion to `gridPosition` (1, 0).
- Patch notes, see Branch notes. OpenAPI: `POST /uploads` target `REGION_MAP_IMAGE` and `POST /worlds/{shortId}/images/region-map`.
- Field notes, "Locations and maps".
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 4-5: party-region and npcLevelRange.
