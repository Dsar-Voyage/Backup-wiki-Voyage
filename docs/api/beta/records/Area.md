# Record `Area` (beta)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch beta, host https://api-beta.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Area

### What it is

An area is a spot inside a location, such as a dock, an inn or a cellar. Areas connect to each other with paths, and the party and NPCs stand in a specific area. Areas have no map position of their own and no known or hidden flag. [official]

### Where it lives

- Prod and beta: entity with an `Area` component. It must be listed by exactly one location in `Location.areas`; an unlisted Area is an error. [validator 2026-12-23]
- Alpha: `Area` is a role on a place entity. `Area.parentLocation` names the Location (compatibility revision 3, since 2026-12-09; revision 2 used `Transform.parentId`); `PlacePaths` record lists connections; text in `Name` record and `Description` record; art in `SceneImages` record. [official]
- Referenced by `NPC.currentArea`, `StoryStart.locationAreas`, `Location.entryAreaId` (alpha), `location-image` (`area`), `party-area`, `npc-placement` `moveTo`. [official]
### Fields

- <a id="f-record-Area-parentLocation"></a>`parentLocation` (string; optional; seen in 1,986 surveyed records [survey])
- <a id="f-record-Area-name"></a>`name` (string; optional)
- <a id="f-record-Area-description"></a>`description` (string; optional): 4,000 at publish, 6,000 in a draft.
- <a id="f-record-Area-paths"></a>`paths` (array of area ids; optional): Set on all surveyed.
- Required companion components: Area requires Place.; Area requires Name.; Area requires Description.; Area requires Transform. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "area0001": {
  "id": "area0001",
  "components": {
   "Area": {
    "parentLocation": "loc00001"
   },
   "Place": {},
   "Name": {
    "name": "The Docks"
   },
   "Description": {
    "text": "Creaking piers and drying nets."
   },
   "PlacePaths": {
    "placeIds": [
     "area0002"
    ]
   }
  }
 },
 "area0002": {
  "id": "area0002",
  "components": {
   "Area": {
    "parentLocation": "loc00001"
   },
   "Place": {},
   "Name": {
    "name": "The Lantern Inn"
   },
   "Description": {
    "text": "A warm inn above the harbor."
   },
   "PlacePaths": {
    "placeIds": [
     "area0001"
    ]
   }
  }
 }
}
```

### Shape

`initialKnown`, `hidden` and `factions` on an Area draw unknown-field warnings on prod and beta. An Area with no Location fails `game-state.invariant.area-location-required` ("Area ... has no Location. Assign it to a Location before saving or publishing."). [validator 2026-12-23]

Example (the starter areas, validated at draft and publish on prod and beta, 2026-12-08): [validator 2026-12-08]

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

(`Location.areas` of the parent must hold `"area0001": true`.) The alpha form, revision 3: `Area: {"parentLocation": "loc00001"}`, `Place`, `Name`, `Description`, `PlacePaths: {placeIds: [...]}`, no `Transform` (an area `Transform` fails at import). The revision-2 form validated in the alpha starter world (2026-12-08): `Area: {}`, `Place`, `Name`, `Description`, `Transform` with `parentId: "loc00001"`, `PlacePaths`. [validator 2026-12-08]

### How it works in play

Tester runs on default display settings (Nov 2026, prod, engine version not recorded): players saw the location's image, not the area's own art; area art showed only after the player turned that display option on. `location-image` with the optional `area` field changes an area's image (validated; not tested in play). [tested prod v37 2026-11] [retest due]

Field notes (v37): a trip to an area by name landed in another location's area with the same name; rename one. [tested v37] [retest due]

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: [tested alpha v39 2026-12-09] [retest due]

- Area text reached the narrator on arrival (almost word for word). [tested prod v38 2026-12-09] [retest due]
- Two same-name areas in two locations: "I walk to The Old Well." went to the one in the party's current location, both times. [tested prod v38 2026-12-09] [retest due]
- A walk along a path inside one location took one turn; a path to another location's area also took one turn (that area was the other location's entry area). Trips no path listed worked too. [tested prod v38 2026-12-09] [retest due]
- The engine created an area during play under a location with `complexityType` `complex`: random 8-character id, a name borrowed from a nearby place, parent that location. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a walk from the Hall Foyer to the Hall Gallery (listed in its paths) worked; a walk to the Hall Vault (no path from any area) left the party in the Gallery and the story said the door was locked. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `npc-placement` `moveTo` with a location and an `area` put the NPC in the party's scene (the party was in another area of that location); `npc-location` matched the location but `npc-area` for the target area did not. [tested prod v38 2026-12-09] [retest due]

Not tested yet: a path to a non-entry area of another location (alpha notes, Dec 7), an area image set by `location-image` with `area`, area art on alpha. [not yet tested]

### Pitfalls

- Do not put anything a player must see only in area art. [tested prod v38 2026-12-09] [retest due]
- A `location-image` `area` that is not in that location fails with `game-state.invariant.trigger-location-image-area` ("Area ... not found in location ..."). [validator 2026-12-23]
- the field notes' v37 same-name trap did not show on alpha v39 (the current location's area won), but keep area names distinct when a player could name one from another location. [tested alpha v39]
- Alpha reorders areas per location with `{"component": "Area", "locationId": ..., "keys": [...]}`; prod and beta use the `Location.areas` path form (agent guide; not called by us). [official]

### Branch notes

- prod and beta (v38): `Area` record with `name`, `description`, `paths`, `images`. alpha (v39): split components; `Area` had no fields on revision 2 and holds `parentLocation` on revision 3 (seen 2026-12-09). [validator 2026-12-09]

Evidence:
- Validator probe of empty Area (prod, beta, alpha), starter worlds validated at draft and publish, Dec 8, 2026.
- Field survey, 1,977 areas per branch.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: area text narrated, same-name area travel, path walks, an area created in play.
- Test-world build notes, alpha, Dec 9, 2026: `parentLocation`, area `Transform` rejected at import.
- Tester runs, Nov 2026 (region-maps article). Field notes.
- Patch notes via the region-maps and places articles.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 8 and 11: paths gate walks inside a location; moveTo with area.

Key rule: Every Area must be listed in its Location’s `areas` map, `{"<areaId>": true}`; the validator reports an Area no Location lists as an error. When you add one with `POST /worlds/{shortId}/entities`, also send the Location’s `locationId`. [validator]
