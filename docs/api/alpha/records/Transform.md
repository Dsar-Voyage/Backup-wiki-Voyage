# Record `Transform` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Transform

### What it is

`Transform` places an alpha entity in space: a position, a rotation, a scale and a `parentId`. It gives map coordinates in place of prod's `x` and `y`, and the party's own `Transform` records where the party is. [official]

Since compatibility revision 3 (alpha, seen 2026-12-09) the server manages `Transform`. Creators no longer link places through it: the parent of a place moved into its role component (`Region.parentRealm`, `Location.parentRegion`, `Area.parentLocation`). Under revision 2 (2026-12-08) `Transform.parentId` was that link. [official]

The agent guide lists `Transform` as the component that replaces the old `sceneObjects` list. [official]

### Where it lives

- `initialGameState.entities.<id>.components.Transform`. [official]
- Revision 3, authoring: only a Location may send it, and only `{"position": {"x": ..., "y": ...}}`. Every other entity leaves it out. [official]
- In a save: the server keeps a full `Transform` on places, and the Party entity carries one too (see How it works in play). [tested alpha v39 2026-12-09]
### Fields

- <a id="f-record-Transform-parentId"></a>`parentId` (string; optional; seen in 3,215 surveyed records [survey]): Who May Send It: nobody; Server-managed.
- <a id="f-record-Transform-position"></a>`position` (object; optional; seen in 3,250 surveyed records [survey]): `x` and `y` are the map coordinates that prod stores as `Location.x`, `Location.y`, `Region.x`, `Region.y`. All 3,250 surveyed records.
- <a id="f-record-Transform-rotation"></a>`rotation` (object; optional; seen in 3,250 surveyed records [survey]): Who May Send It: nobody; Server-managed.
- <a id="f-record-Transform-scale"></a>`scale` (object; optional; seen in 3,250 surveyed records [survey]): Who May Send It: nobody; Server-managed.

Starter example (validated with the starter world) [validator]:

```json
{
 "realm001": {
  "id": "realm001",
  "components": {
   "Realm": {},
   "Place": {},
   "Name": {
    "name": "The Known Lands"
   },
   "Description": {
    "text": "The only realm in this starter world."
   },
   "Transform": {
    "position": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "rotation": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "scale": {
     "x": 1,
     "y": 1,
     "z": 1
    }
   },
   "Discovery": {
    "initialKnown": true
   }
  }
 },
 "regn0001": {
  "id": "regn0001",
  "components": {
   "Region": {},
   "Place": {},
   "Name": {
    "name": "Saltmarsh Coast"
   },
   "Description": {
    "text": "A windy coast of marsh and fishing villages."
   },
   "Transform": {
    "position": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "rotation": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "scale": {
     "x": 1,
     "y": 1,
     "z": 1
    },
    "parentId": "realm001"
   },
   "Discovery": {
    "initialKnown": true
   }
  }
 },
 "loc00001": {
  "id": "loc00001",
  "components": {
   "Location": {
    "entryAreaId": "area0001"
   },
   "Place": {},
   "Name": {
    "name": "Gullhaven"
   },
   "Description": {
    "text": "A small fishing town on stilts."
   },
   "Transform": {
    "position": {
     "x": 10,
     "y": 10,
     "z": 0
    },
    "rotation": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "scale": {
     "x": 1,
     "y": 1,
     "z": 1
    },
    "parentId": "regn0001"
   },
   "Discovery": {
    "initialKnown": true
   },
   "Secrets": {
    "text": "The innkeeper smuggles salt."
   },
   "DetailGeneration": {
    "complexityType": "simple",
    "detailType": "basic"
   },
   "CircleCollider2D": {
    "radius": 1
   }
  }
 },
 "area0001": {
  "id": "area0001",
  "components": {
   "Area": {},
   "Place": {},
   "Name": {
    "name": "The Docks"
   },
   "Description": {
    "text": "Creaking piers and drying nets."
   },
   "Transform": {
    "position": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "rotation": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "scale": {
     "x": 1,
     "y": 1,
     "z": 1
    },
    "parentId": "loc00001"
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
   "Area": {},
   "Place": {},
   "Name": {
    "name": "The Lantern Inn"
   },
   "Description": {
    "text": "A warm inn above the harbor."
   },
   "Transform": {
    "position": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "rotation": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "scale": {
     "x": 1,
     "y": 1,
     "z": 1
    },
    "parentId": "loc00001"
   },
   "PlacePaths": {
    "placeIds": [
     "area0001"
    ]
   }
  }
 },
 "fact0001": {
  "id": "fact0001",
  "components": {
   "Faction": {
    "factionType": "minor"
   },
   "Name": {
    "name": "Net Menders' Guild"
   },
   "Description": {
    "text": "The fishers' guild that runs the town."
   },
   "Discovery": {
    "initialKnown": true
   },
   "Transform": {
    "position": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "rotation": {
     "x": 0,
     "y": 0,
     "z": 0
    },
    "scale": {
     "x": 1,
     "y": 1,
     "z": 1
    },
    "parentId": "loc00001"
   }
  }
 }
}
```

### Shape

Revision 3 (alpha since 2026-12-09): [validator 2026-12-09]

- `POST /validate` rejected every revision-3 Location position it was given, even the server's own converted world read back from the alpha host: `game-state.invariant.spatial-edit` "Only Region and Location X and Y coordinates can be edited." A Location with no `Transform` validated. [validator 2026-12-08]
- What works today: upload the revision-2 form (`heroesVersion` 39, `compatibilityRevision` 2, `Transform.parentId` on every place); the server converts it to revision 3 and it validates (0 errors, 0 warnings, draft and publish, 2026-12-09). Or send the native revision-3 form with no `Transform` at all; the locations then have no authored position. [validator 2026-12-09]
- Region placement on revision 3 is `Region.gridPosition` with whole-number `x` and `y`, one region per cell per realm (alpha agent guide). A revision-2 region at `position.x` 100 came back with `gridPosition` (1, 0). [official]

Revision-2 parent rules seen in the validator (2026-12-08): a Location without a containing Region: warning `game-state.invariant.invalid-reference`, "Location ... needs a containing Region."; an Area without a Location: error `game-state.invariant.area-location-required`; a `parentId` that names nothing or an entity with no `Transform`: error `game-state.entity.invariant`, "Expected zzZZ9999 to reference an entity with Transform."; a location far from its region drew `regionSize` "outside the containing region's bounds". [validator 2026-12-08]

Revision-2 example (a location; the server converts it): [validator 2026-12-08]

```json
"Transform": {
  "position": { "x": 10, "y": 10, "z": 0 },
  "rotation": { "x": 0, "y": 0, "z": 0 },
  "scale": { "x": 1, "y": 1, "z": 1 },
  "parentId": "zqreg001"
}
```

### How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (world uploaded in the revision-2 form): [tested alpha v39 2026-12-09]

- The save kept a full `Transform` on each location: the authored position (for example (10, 10, 0)), rotation (0, 0, 0) and scale (1, 1, 1). The parent showed in `Location.parentRegion`, not in `Transform`. [tested alpha v39 2026-12-09]
- `location-move` `add` `x` 5 changed the moved location's `Transform.position` from (20, 20, 0) to (25, 20, 0). `location-move` `set` with a new `region` and `x` 10, `y` 10 wrote position (10, 10, 0) and changed `Location.parentRegion` to the new region. [tested alpha v39 2026-12-09]
- The Party entity's `Transform.parentId` held the party's current area id (position (0, 0, 0) or (1, 0, 0) inside an area). When the header said "Wilderness", `parentId` held the region id, with a position such as (20, 0, 0). [tested alpha v39 2026-12-09]
- Two locations with `CircleCollider2D` radius 1 and 3 drew as the same plain dot on the map (see `CircleCollider2D` record). [tested alpha v39 2026-12-09]

Not tested yet: reordering areas with `PATCH /worlds/{shortId}/order`; whether a Location position authored as revision-3 `position.x`/`y` ever validates; how the party position inside an area is used. [not yet tested]

### Pitfalls

- Revision 3: a `Transform` on a realm, region, area or faction fails at import. Put the parent in the role component. [validator 2026-12-08]
- Revision 3: a read-back of an alpha world fails `POST /validate` with `spatial-edit` when its locations carry positions. Do not round-trip a read-back through validate unchanged; drop the location `Transform` or keep the revision-2 source as the master file. [validator 2026-12-08]
- Prod fields `x` and `y` do not exist inside `Transform`; use `position.x` and `position.y`. [tested prod]
- `z` is not an effect field: `location-move` with `z` drew an unknown-field warning. [validator 2026-12-08]
- The area order inside a location comes from the `Order` component of each Area, reordered per location with `{"component": "Area", "locationId": "...", "keys": [...]}` (agent guide, not called by us). [official]

### Branch notes

- alpha, compatibility revision 3 (seen 2026-12-09): server-managed; Location `position.x`/`y` only; parents in role components. [validator 2026-12-09]
- alpha, compatibility revision 2 (2026-12-08): creator-written on every place, `parentId` as the place link. Revision-2 uploads are still converted. [validator 2026-12-08]
- prod and beta (v38): no `Transform` component. `Location` stores `x`, `y`, `region`; `Region` stores `x`, `y`, `realm`; the Location lists areas in `areas`. [validator 2026-12-08]

Evidence:
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: State Editor reads of location and Party `Transform` before and after `location-move` `add` and `set` with a region.
- `POST /validate` and import on alpha, Dec 9, 2026 (test-world build notes): revision-3 rules, the import message for non-location `Transform`, `spatial-edit` on location positions, revision-2 conversion, `gridPosition`.
- Alpha starter world and link probes (`sources/alpha/examples/starter.json`, `links.json`), Dec 8, 2026 (revision 2).
- Field survey, 2 worlds via alpha: 3,250 `Transform` records, `parentId` on 3,215 (revision 2).
- Official alpha agent guide, component table (Transform replaces `sceneObjects`), "Areas belong to locations", region grid.
- Wiki articles scene-objects, region-maps, places, save-a-world; `docs/api/alpha/records/Transform.json`.
