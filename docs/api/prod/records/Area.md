# Record `Area` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2027-01-01 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Area

### What it is

An area is a spot inside a location, such as a dock, an inn or a cellar. Areas connect to each other with paths, and the party and NPCs stand in a specific area. Areas have no map position of their own and no known or hidden flag. [official]

### Where it lives

- Entity with `Area`, `Place`, `Name` and `Description` (same on all branches). `Area.parentLocation` names its Location; the Location holds no list. [official]
- `PlacePaths` lists its connections; art is in `SceneImages`. [official]
- Referenced by the NPC's `currentArea`, `StoryStart.locationAreas`, `Location.entryAreaId`, `location-image` (`area`), `party-area`, `npc-placement` `moveTo`. [official]
### Fields

- <a id="f-record-Area-parentLocation"></a>`parentLocation` (string; optional; seen in 1,986 surveyed records [survey])
- <a id="f-record-Area-Area"></a>`Area` (type not recorded; optional): Field: `parentLocation`; Location id. Missing, unknown or not a Location: error.
- <a id="f-record-Area-Place"></a>`Place` (type not recorded; optional): Field: none; write `{}`
- <a id="f-record-Area-Name"></a>`Name` (type not recorded; optional): Field: `name`, `text`; The old `name` and `description`.
- <a id="f-record-Area-Description"></a>`Description` (type not recorded; optional): Field: `name`, `text`; The old `name` and `description`.
- <a id="f-record-Area-PlacePaths"></a>`PlacePaths` (type not recorded; optional): Field: `placeIds`; Array of place ids; may be empty or left out. A bad id is a warning.
- <a id="f-record-Area-SceneImages"></a>`SceneImages` (type not recorded; optional): Field: `establishingShot: {imageUrl, crop}`; 1,897 of 1,977 surveyed areas had one.
- <a id="f-record-Area-Secrets"></a>`Secrets` (type not recorded; optional): Field: `text`; Validates; not in the old layout.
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

Prod requires `Place`, `Name` and `Description`: leaving one out is an error such as "Area requires Place." The agent guides call them required on beta and alpha too, but there the validator says nothing about `Name` or `Description`. Without `Place` the area fails with `area-location-required`. Description and secret text limits (4,000 characters at publish, 6,000 in a draft) were measured on the old fields on December 8. [validator 2026-12-27]

Example (validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27): [validator 2026-12-27]

```json
"area0003": {
  "id": "area0003",
  "components": {
    "Area": {
      "parentLocation": "loc00001"
    },
    "Place": {},
    "Name": {
      "name": "The Net Loft"
    },
    "Description": {
      "text": "Nets hang from the beams."
    },
    "PlacePaths": {
      "placeIds": [
        "area0001"
      ]
    }
  }
}
```

### How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it. [tested prod]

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

- The old flat record (`name`, `description`, `paths` inside `Area`) fails on all three branches: "Expecting AreaRole". It also fails `game-state.invariant.area-location-required` ("Area ... has no Location. Assign it to a Location before saving or publishing."). [validator 2026-12-27]
- `Discovery.hidden` fails on an area, and areas have no known flag. `Discovery` with only `initialKnown` validated on December 27; an earlier probe (wiki places article) had it failing. Leave it out. [validator 2026-12-27]
- Leave `Transform` out. A position such as (10, 5) fails on all three branches with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). Position (0, 0) validates, so a clean result there proves nothing. [validator 2026-12-27]
- Do not put anything a player must see only in area art. [tested prod v38 2026-12-09] [retest due]
- A `location-image` `area` that is not in that location fails with `game-state.invariant.trigger-location-image-area` ("Area ... not found in location ..."). [validator 2026-12-27]
- the field notes' v37 same-name trap did not show on alpha v39 (the current location's area won), but keep area names distinct when a player could name one from another location. [tested alpha v39]
- Reorder areas per location with `{"component": "Area", "locationId": ..., "keys": [...]}` (agent guide; not called by us). [official]

### Branch notes

- Component layout: alpha and beta since December 9, 2026, prod since December 15. Rollouts: place-parents-v39, faction-presence. [validator 2026-12-09]
- Same shape on all branches; only prod reports a missing `Name` or `Description`. [validator 2026-12-27]

Evidence:
- Validator probe of empty Area (prod, beta, alpha), starter worlds validated at draft and publish, Dec 8, 2026.
- Field survey, 1,977 areas per branch.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: area text narrated, same-name area travel, path walks, an area created in play.
- Test-world build notes, alpha, Dec 9, 2026: `parentLocation`, area `Transform` rejected at import.
- Tester runs, Nov 2026 (region-maps article). Field notes.
- Patch notes via the region-maps and places articles.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 8 and 11: paths gate walks inside a location; moveTo with area.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).

Key rule: Every Area must be listed in its Location’s `areas` map, `{"<areaId>": true}`; the validator reports an Area no Location lists as an error. When you add one with `POST /worlds/{shortId}/entities`, also send the Location’s `locationId`. [validator]
