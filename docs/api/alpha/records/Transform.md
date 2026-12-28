# Companion component `Transform` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-28 UTC.

## What it is

`Transform` places an alpha entity in space: a position, a rotation, a scale and a `parentId`. It gives map coordinates in place of prod's `x` and `y`, and the party's own `Transform` records where the party is. [official]

Since compatibility revision 3 (alpha, seen 2026-12-09) the server manages `Transform`. Creators no longer link places through it: the parent of a place moved into its role component (`Region.parentRealm`, `Location.parentRegion`, `Area.parentLocation`). Under revision 2 (2026-12-08) `Transform.parentId` was that link. [official]

The agent guide lists `Transform` as the component that replaces the old `sceneObjects` list. [official]

## Where it lives

- `initialGameState.entities.<id>.components.Transform`. [official]
- Revision 3, authoring: only a Location may send it, and only `{"position": {"x": ..., "y": ...}}`. Every other entity leaves it out. [official]
- In a save: the server keeps a full `Transform` on places, and the Party entity carries one too (see How it works in play). [tested alpha v39 2026-12-09] [retest due]

## Shape

Revision 3 (alpha since 2026-12-09): [validator 2026-12-09]

- `POST /validate` rejected every revision-3 Location position it was given, even the server's own converted world read back from the alpha host: `game-state.invariant.spatial-edit` "Only Region and Location X and Y coordinates can be edited." A Location with no `Transform` validated. [validator 2026-12-27]
- What works today: upload the revision-2 form (`heroesVersion` 39, `compatibilityRevision` 2, `Transform.parentId` on every place); the server converts it to revision 3 and it validates (0 errors, 0 warnings, draft and publish, 2026-12-09). Or send the native revision-3 form with no `Transform` at all; the locations then have no authored position. [validator 2026-12-09]
- Region placement on revision 3 is `Region.gridPosition` with whole-number `x` and `y`, one region per cell per realm (alpha agent guide). A revision-2 region at `position.x` 100 came back with `gridPosition` (1, 0). [official]

Revision-2 parent rules seen in the validator (2026-12-08): a Location without a containing Region: warning `game-state.invariant.invalid-reference`, "Location ... needs a containing Region."; an Area without a Location: error `game-state.invariant.area-location-required`; a `parentId` that names nothing or an entity with no `Transform`: error `game-state.entity.invariant`, "Expected zzZZ9999 to reference an entity with Transform."; a location far from its region drew `regionSize` "outside the containing region's bounds". [validator 2026-12-08]

Revision-2 example (a location; the server converts it): [validator 2026-12-27]

```json
"Transform": {
  "position": { "x": 10, "y": 10, "z": 0 },
  "rotation": { "x": 0, "y": 0, "z": 0 },
  "scale": { "x": 1, "y": 1, "z": 1 },
  "parentId": "zqreg001"
}
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (world uploaded in the revision-2 form): [tested alpha v39 2026-12-09] [retest due]

- The save kept a full `Transform` on each location: the authored position (for example (10, 10, 0)), rotation (0, 0, 0) and scale (1, 1, 1). The parent showed in `Location.parentRegion`, not in `Transform`. [tested alpha v39 2026-12-09] [retest due]
- `location-move` `add` `x` 5 changed the moved location's `Transform.position` from (20, 20, 0) to (25, 20, 0). `location-move` `set` with a new `region` and `x` 10, `y` 10 wrote position (10, 10, 0) and changed `Location.parentRegion` to the new region. [tested alpha v39 2026-12-09] [retest due]
- The Party entity's `Transform.parentId` held the party's current area id (position (0, 0, 0) or (1, 0, 0) inside an area). When the header said "Wilderness", `parentId` held the region id, with a position such as (20, 0, 0). [tested alpha v39 2026-12-09] [retest due]
- Two locations with `CircleCollider2D` radius 1 and 3 drew as the same plain dot on the map (see `CircleCollider2D` record). [tested alpha v39 2026-12-09] [retest due]

A new Location with only `position.x` and `y` failed `spatial-edit` at every position probed, at draft and publish, on alpha (revision 3) and beta (revision 4), 2026-12-10, unless the world listed a mod (see Pitfalls). [validator 2026-12-10]

Not tested yet: reordering areas with `PATCH /worlds/{shortId}/order`; editing the position of a Location the server has already placed; how the party position inside an area is used. [not yet tested]

## Pitfalls

- Current rules (prod and beta revision 24, alpha revision 30, 2026-12-23): `position.z` on a Location, or a `Transform` on an area or faction, fails with `spatial-edit` "Only Region and Location X and Y coordinates can be edited."; `x` without `y` fails with "y must be a finite number."; `rotation` must be an object. Checked again 2026-12-27 on all branches (alpha revision 33): a position of (10, 5) passes on a region or location and fails on a realm, area or faction; (0, 0) passes everywhere, so do not test with it. The revision 3 and 4 entries below are history. [validator 2026-12-27]
- Revision 3: a `Transform` on a realm, region, area or faction fails at import. Put the parent in the role component. [validator 2026-12-27]
- Revision 3: a read-back of an alpha world fails `POST /validate` with `spatial-edit` when its locations carry positions. Do not round-trip a read-back through validate unchanged; drop the location `Transform` or keep the revision-2 source as the master file. [validator 2026-12-27]
- Prod fields `x` and `y` do not exist inside `Transform`; use `position.x` and `position.y`. [tested prod]
- `z` is not an effect field: `location-move` with `z` drew an unknown-field warning. [validator 2026-12-27]
- The area order inside a location comes from the `Order` component of each Area, reordered per location with `{"component": "Area", "locationId": "...", "keys": [...]}` (agent guide, not called by us). [official]
- A world that lists any mod in `mods`, even an id that does not exist, skipped every `spatial-edit` check (alpha revision 3 and beta revision 4, 2026-12-10): new Location positions, two regions in one cell and an Area `CircleCollider2D` all validated. A faction `Transform` was still refused. Validate place edits with `mods` emptied. [validator 2026-12-10]

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; compatibility revision 24 on 2026-12-23): a Location may send `position.x` and `position.y`, and that validates at draft and publish, on beta and alpha too. A Region with a position also validates. Values outside 0 to 1 (1.5, -1) validate. Live play on prod in this shape: not tested yet. [tested prod v39 2026-12-23]
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): server-managed, the same as alpha revision 3 in every probe. A new Location with only `Transform.position` `x`/`y` failed `spatial-edit` ("Only Region and Location X and Y coordinates can be edited.") at (0.5, 0.5), (0.2, 0.7), (0, 0), (0.99, 0.01) and at publish; a Location with no `Transform` validated; `position.z`, or a `Transform` on an area or faction, is refused before validation ("can only supply components.Transform.position.x and y on a Location"). A faction `Transform` that validated on beta earlier the same day at revision 3 is refused at revision 4. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39. [tested beta v39 2026-12-10] [retest due]
- alpha, compatibility revision 3 (seen 2026-12-09): server-managed; Location `position.x`/`y` only; parents in role components. [validator 2026-12-09]
- alpha, compatibility revision 2 (2026-12-08): creator-written on every place, `parentId` as the place link. Revision-2 uploads are still converted. [validator 2026-12-08]
- prod (v38), and beta before 2026-12-09: no `Transform` component. `Location` stores `x`, `y`, `region`; `Region` stores `x`, `y`, `realm`; the Location lists areas in `areas`. [validator 2026-12-09]

Evidence:
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: State Editor reads of location and Party `Transform` before and after `location-move` `add` and `set` with a region.
- `POST /validate` and import on alpha, Dec 9, 2026 (test-world build notes): revision-3 rules, the import message for non-location `Transform`, `spatial-edit` on location positions, revision-2 conversion, `gridPosition`.
- Alpha starter world and link probes (`sources/alpha/examples/starter.json`, `links.json`), Dec 8, 2026 (revision 2).
- Field survey, 2 worlds via alpha: 3,250 `Transform` records, `parentId` on 3,215 (revision 2).
- Official alpha agent guide, component table (Transform replaces `sceneObjects`), "Areas belong to locations", region grid.
- Wiki articles scene-objects, region-maps, places, save-a-world; `docs/api/alpha/records/Transform.json`.
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- `POST /validate` place mistake probes on beta (revision 4) and alpha (revision 3), draft, Dec 10, 2026: identical answers; with any entry in `mods` the `spatial-edit` checks are skipped (`beta_v4_mods_1210.txt`, `alpha_v4_mods_1210.txt`).
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools); the place and faction probes of Dec 21, 2026 rerun on prod at revision 24 (`rollout_probes_1223_prod.txt`).
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).
