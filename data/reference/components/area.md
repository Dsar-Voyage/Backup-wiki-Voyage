---
id: component/Area
kind: component
title: "Area"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Area

## What it is

An area is a spot inside a location, such as a dock, an inn or a cellar. Areas connect to each other with paths, and the party and NPCs stand in a specific area. Areas have no map position of their own and no known or hidden flag.

## Where it lives

- Prod and beta: entity with an `Area` component. It must be listed by exactly one location in `Location.areas`; an unlisted Area is an error.
- Alpha: `Area` is a role on a place entity. `Area.parentLocation` names the Location (compatibility revision 3, since 2026-12-09; revision 2 used `Transform.parentId`); [`PlacePaths` record](place-paths.md) lists connections; text in [`Name` record](name.md) and [`Description` record](description.md); art in [`SceneImages` record](scene-images.md).
- Referenced by `NPC.currentArea`, `StoryStart.locationAreas`, `Location.entryAreaId` (alpha), `location-image` (`area`), `party-area`, `npc-placement` `moveTo`.

## Shape

Prod and beta (empty-record probe, survey of 1,977 areas):

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `description` | string | yes | 4,000 at publish, 6,000 in a draft. |
| `paths` | array of area ids | yes ("Expecting Array<string>") | Set on all surveyed. |
| `images.establishingShot` | `{imageUrl, crop}` | no (1,897) | |

`initialKnown`, `hidden` and `factions` on an Area draw unknown-field warnings on prod and beta. An Area with no Location fails `game-state.invariant.area-location-required` ("Area ... has no Location. Assign it to a Location before saving or publishing.").

Example (the starter areas, validated at draft and publish on prod and beta, 2026-12-08):

```json
"area0001": {
  "id": "area0001",
  "components": {
    "Area": {
      "name": "The Docks",
      "description": "Creaking piers and drying nets.",
      "paths": ["area0002"]
    }
  }
}
```

(`Location.areas` of the parent must hold `"area0001": true`.) The alpha form, revision 3: `Area: {"parentLocation": "loc00001"}`, `Place`, `Name`, `Description`, `PlacePaths: {placeIds: [...]}`, no `Transform` (an area `Transform` fails at import). The revision-2 form validated in the alpha starter world (2026-12-08): `Area: {}`, `Place`, `Name`, `Description`, `Transform` with `parentId: "loc00001"`, `PlacePaths`.

## How it works in play

Tester runs on default display settings (Nov 2026, prod, engine version not recorded): players saw the location's image, not the area's own art; area art showed only after the player turned that display option on. `location-image` with the optional `area` field changes an area's image (validated; not tested in play).

Field notes (v37): a trip to an area by name landed in another location's area with the same name; rename one.

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:
- Area text reached the narrator on arrival (almost word for word).
- Two same-name areas in two locations: "I walk to The Old Well." went to the one in the party's current location, both times.
- A walk along a path inside one location took one turn; a path to another location's area also took one turn (that area was the other location's entry area). Trips no path listed worked too.
- The engine created an area during play under a location with `complexityType` `complex`: random 8-character id, a name borrowed from a nearby place, parent that location.

- Tested (v38, prod, round 6, Dec 9, 2026): a walk from the Hall Foyer to the Hall Gallery (listed in its paths) worked; a walk to the Hall Vault (no path from any area) left the party in the Gallery and the story said the door was locked.
- Tested (v38, prod, round 6, Dec 9, 2026): `npc-placement` `moveTo` with a location and an `area` put the NPC in the party's scene (the party was in another area of that location); `npc-location` matched the location but `npc-area` for the target area did not.

Not tested yet: a path to a non-entry area of another location (alpha notes, Dec 7), an area image set by `location-image` with `area`, area art on alpha.

## Pitfalls

- Do not put anything a player must see only in area art.
- A `location-image` `area` that is not in that location fails with `game-state.invariant.trigger-location-image-area` ("Area ... not found in location ...").
- the field notes' v37 same-name trap did not show on alpha v39 (the current location's area won), but keep area names distinct when a player could name one from another location.
- Alpha reorders areas per location with `{"component": "Area", "locationId": ..., "keys": [...]}`; prod and beta use the `Location.areas` path form (agent guide; not called by us).

## Branch notes

- prod and beta (v38): `Area` record with `name`, `description`, `paths`, `images`. alpha (v39): split components; `Area` had no fields on revision 2 and holds `parentLocation` on revision 3 (seen 2026-12-09).

## Related

[`Location` record](location.md), [`Region` record](region.md), [`Place` record](place.md), [`PlacePaths` record](place-paths.md), [`SceneImages` record](scene-images.md), [`location-image` effect](../effects/location-image.md), [`party-area` effect](../effects/party-area.md), [`npc-placement` effect](../effects/npc-placement.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [Working with the v38 entity format](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html)

## Evidence

- Validator probe of empty Area (prod, beta, alpha), starter worlds validated at draft and publish, Dec 8, 2026.
- Field survey, 1,977 areas per branch.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: area text narrated, same-name area travel, path walks, an area created in play.
- Test-world build notes, alpha, Dec 9, 2026: `parentLocation`, area `Transform` rejected at import.
- Tester runs, Nov 2026 (region-maps article). Field notes.
- Patch notes via the region-maps and places articles.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 8 and 11: paths gate walks inside a location; moveTo with area.
