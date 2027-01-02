# Record `Region` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2027-01-02 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Region

### What it is

A region is one cell of Voyage's world map: it has a position, usually one square map image, and holds locations. A grid of regions is the world map, so region records and art decide whether players see one continuous map. [official]

### Where it lives

- Entity with `Region`, `Place`, `Name` and `Description` (same on all branches). `Region.parentRealm` links up; each `Location.parentRegion` links down. [official]
- Map-wide behavior is in `initialGameState.locationSettings` (`regionSize`, `regionMapBorderFeatheringEnabled`, ...). [official]
- Triggers: `known-entity`, `party-region` (effect and condition), `npc-region` (matches by id), `location-move` (a location can move into a region). [official]
### Fields

- <a id="f-record-Region-gridPosition"></a>`gridPosition` (object; optional; seen in 766 surveyed records [survey])
- <a id="f-record-Region-parentRealm"></a>`parentRealm` (string; optional; seen in 766 surveyed records [survey])
- <a id="f-record-Region-Region"></a>`Region` (type not recorded; optional): Field: `parentRealm`; Realm id. Missing: `game-state.invariant.place-parent`, "needs a containing Realm." An id that does not exist is an error.
- <a id="f-record-Region-Place"></a>`Place` (type not recorded; optional): Field: none; write `{}`
- <a id="f-record-Region-Name"></a>`Name` (type not recorded; optional): Field: `name`, `text`; The old `name` and `basicInfo`.
- <a id="f-record-Region-Description"></a>`Description` (type not recorded; optional): Field: `name`, `text`; The old `name` and `basicInfo`.
- <a id="f-record-Region-Discovery"></a>`Discovery` (type not recorded; optional): Field: `initialKnown`
- <a id="f-record-Region-Secrets"></a>`Secrets` (type not recorded; optional): Field: `text`; The old `hiddenInfo`.
- <a id="f-record-Region-NPCLevelRange"></a>`NPCLevelRange` (type not recorded; optional): Field: `min`, `max`; The old `npcLevelRange`.
- <a id="f-record-Region-FactionPresence"></a>`FactionPresence` (type not recorded; optional): Field: `factionIds`; The old `factions`. A bad id is a warning.
- <a id="f-record-Region-SceneImages"></a>`SceneImages` (type not recorded; optional): Field: `map: {imageUrl, crop}`; The map image. `crop` (`{focus: {x, y}, zoom}`) is required with it.
- Required companion components: Region requires Place.; Region requires Name.; Region requires Description.; Region requires Transform. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "regn0001": {
  "id": "regn0001",
  "components": {
   "Region": {
    "parentRealm": "realm001",
    "gridPosition": {
     "x": 0,
     "y": 0
    }
   },
   "Place": {},
   "Name": {
    "name": "Saltmarsh Coast"
   },
   "Description": {
    "text": "A windy coast of marsh and fishing villages."
   },
   "Discovery": {
    "initialKnown": true
   }
  }
 }
}
```

### Shape

Survey on the old fields (765 regions): 764 had a map image, 582 `initialKnown`, 287 hidden text, 273 factions, 191 a level range. [survey]

Prod requires `Place`, `Name` and `Description`: leaving one out is an error such as "Region requires Place." The agent guides call them required on beta and alpha too, but there the validator says nothing. Description and secret text limits (4,000 characters at publish, 6,000 in a draft) were measured on the old fields on December 8. [validator 2026-12-27]

Example (validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27): [validator 2026-12-27]

```json
"regn0002": {
  "id": "regn0002",
  "components": {
    "Region": {
      "parentRealm": "realm001",
      "gridPosition": {
        "x": 1,
        "y": 0
      }
    },
    "Place": {},
    "Name": {
      "name": "Fenwick Reach"
    },
    "Description": {
      "text": "Fens and reeds."
    },
    "Discovery": {
      "initialKnown": false
    },
    "Secrets": {
      "text": "Old barrows."
    },
    "NPCLevelRange": {
      "min": 3,
      "max": 6
    },
    "FactionPresence": {
      "factionIds": [
        "fact0001"
      ]
    }
  }
}
```

Region art upload: target `REGION_MAP_IMAGE`, at least 600 x 600, 1000 x 1000 recommended, at most 5 MiB (PNG, JPEG, WebP). [validator 2026-12-27]

### How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it. [tested prod]

- Live (private production test world, v38, Dec 8-9, 2026): one question naming an undiscovered region discovered it and its realm. A location that the story never named, inside a just-discovered region, stayed undiscovered. Moving a location (party aboard) into an undiscovered region made that region known, and the map showed the new region. [tested prod v38 2026-12-09] [retest due]
- Live (Oct 2026, large world): with `regionMapBorderFeatheringEnabled` on, region images showed blurred edges; with it off, neighbors lined up as one map. Field notes note (v37): the house setting is off. [tested v37 2026-10] [retest due]
- Patch notes (not tested by us): undiscovered regions show as fog with a "?" (Prod Nov 2, 2026); the narrator gets no details about undiscovered neighbors (Alpha Oct 28); in-game Studio can reveal an undiscovered region (Prod Dec 2). [patch note, untested]
- Field notes (v37): `regionSize` is the region's width in km and the figure reaches the prose; distance is the straight-line pin distance in km. [tested v37] [retest due]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: a region's `NPCLevelRange` 7-9 showed in the map title ("Lanternmere Vale (Lvl 7-9)") and a story-introduced NPC in a town of that region came in at level 7; a location's own range (40-42) won over it for an NPC created there. A region with `Discovery.initialKnown` false stayed unknown and off the map for 14 turns, also after a location was moved into it while the party was not aboard. Region `Secrets` came up in gossip unasked and in full when asked about legends. The story header showed no region name; it showed "Wilderness" outside locations. [tested alpha v39 2026-12-09] [retest due]

Not tested yet: Studio region reveal, region discovery by mention on alpha, region art through alpha `SceneImages`, `gridPosition` conflicts. [not yet tested]

- Tested (v38, prod, round 6, Dec 9, 2026): `npcLevelRange` 40-45 gave a generated NPC at level 40. `party-region` set to the region landed the party with location and area both "Wilderness" ("Traveled North"). [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- The old flat record (`name`, `basicInfo`, `x`, `y`, `realm`, `factions` inside `Region`) fails on all three branches: "Expecting RegionRole". One leftover field, such as `factions`, is enough to fail. [validator 2026-12-27]
- Two regions in one cell fail with `game-state.invariant.spatial-edit`: "Region ... overlaps this grid cell. Choose an empty cell in the realm." A world that lists any mod skips this check (wiki region-maps article, December 10 and 15). [validator 2026-12-27]
- A fractional cell fails: "Expecting GridCoordinate". A converted alpha revision 2 region at x 100 became cell (1, 0). [validator 2026-12-27]
- A map image without `crop` fails at `SceneImages.map.crop`. [validator 2026-12-27]
- Location coordinates are local to the region; one too far out warns `invalid-map`. [validator 2026-12-27]
- Feathering on makes regions look blurred at the edges; check older worlds. [tested prod v38 2026-12-09] [retest due]
- Leave `Transform` out. `position.x` and `.y` validate on a region on all three branches, but the map cell is `Region.gridPosition`; no test shows what a position does here. [validator 2026-12-27]
- Players see no hidden region art at first; plan the opening view. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Component layout: alpha and beta since December 9, 2026, prod since December 15. Rollouts: place-parents-v39, faction-presence. [validator 2026-12-09]
- Same shape on all branches; only prod reports a missing companion component. [validator 2026-12-27]
- Patch notes by branch: region discovery Alpha Oct 28, Beta Oct 29, Prod Nov 2; Studio region reveal Alpha Nov 20, Beta Nov 30, Prod Dec 2, 2026. [patch note, untested]

Evidence:
- Validator probe of empty Region (prod, beta, alpha), starter world validated at draft and publish, Dec 8, 2026.
- Field survey of 765 regions on each branch.
- Live play: private production test world, engine v38, Dec 8-9, 2026; large-world play Oct 2026 (feathering).
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: map title with level range, NPC levels from region and location ranges, undiscovered region kept unknown, region `Secrets` in gossip.
- Test-world build notes, alpha, Dec 9, 2026: revision-3 `parentRealm`, `gridPosition`, import error for region `Transform`, conversion to `gridPosition` (1, 0).
- Patch notes, see Branch notes. OpenAPI: `POST /uploads` target `REGION_MAP_IMAGE` and `POST /worlds/{shortId}/images/region-map`.
- Field notes, "Locations and maps".
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 4-5: party-region and npcLevelRange.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).
