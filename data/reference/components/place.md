---
id: component/Place
kind: component
title: "Place"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-24
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Place

## What it is

`Place` is an empty marker component (document v39, all three branches). It tells the engine that an entity is a place on the map. Every realm, region, location and area is one entity that carries `Place`, exactly one role component (`Realm`, `Region`, `Location` or `Area`) and the shared place components (`Name`, `Description` and others).

Beta has it since December 9, 2026 and prod since December 15, 2026. Before that, prod kept four separate record types (see Branch notes).

## Where it lives

- An entity under `initialGameState.entities.<id>.components.Place`, always sent as `{}`.
- Companions it needs: exactly one of `Realm`, `Region`, `Location`, `Area`; plus `Name` and `Description`. See [`Name` record](name.md), [`Description` record](description.md). On compatibility revision 2 a `Transform` was required too; on revision 3 the server manages `Transform` (see [`Transform` record](transform.md)).
- The parent link, compatibility revision 3 (alpha since 2026-12-09): it sits in the role component: `Region.parentRealm`, `Location.parentRegion`, `Area.parentLocation`. On revision 2 it was `Transform.parentId`.
- Other entities point at a place by its entity id: the role's parent field, `Location.entryAreaId`, `PlacePaths.placeIds`, `NPC.currentLocation`, `StoryStart.locations`.
- The agent guide does not list `Place` in its component table. The field survey and the validator both show it.

## Shape

- `Place` has no fields. A field inside it is unknown: `hidden` on `Place` drew an unknown-field warning (places guide probe, 2026-12-08).
- Validator messages for an empty place role (probe on a blank alpha world, revision 2, 2026-12-08): `game-state.entity.invariant` "Location requires Place." (also for Name, Description, Transform) and `game-state.invariant.place-role`: "Entity ... needs Place, exactly one place role, and Transform." Prod revision 24 still answers with the same words (2026-12-24).
- Survey of 2 real worlds read through alpha: `Place` on 3,117 entities. That equals 35 realms + 765 regions + 340 locations + 1,977 areas.

Minimal example, native revision 3 (the test world's realm, region and location in the form the build script writes for revision 3; the parents are in the role components and no place carries `Transform`):

```json
"zqrlm001": { "id": "zqrlm001", "components": {
  "Realm": {}, "Place": {},
  "Name": { "name": "The Glass Reach" },
  "Description": { "text": "A river country of glassworks, ferries and reed marshes." },
  "Discovery": { "initialKnown": true } } },
"zqreg001": { "id": "zqreg001", "components": {
  "Region": { "parentRealm": "zqrlm001" }, "Place": {},
  "Name": { "name": "Lanternmere Vale" },
  "Description": { "text": "A green river valley lit by lantern-boats at dusk." } } },
"zqloc001": { "id": "zqloc001", "components": {
  "Location": { "entryAreaId": "zqare011", "parentRegion": "zqreg001" }, "Place": {},
  "Name": { "name": "Brightwater" },
  "Description": { "text": "A river town where every roof is tiled with blue river glass." } } }
```

What validated on alpha on 2026-12-09 was the revision-2 form of the same world (`Transform` with `parentId` on every place), which the server converted to revision 3: 0 errors, 0 warnings, draft and publish. The native revision-3 file above was written but its own validation is not recorded. The revision-2 starter realm (2026-12-08) carried `Transform` `{position, rotation, scale}` with no `parentId`.

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026, two runs:

- Places built from `Place` entities appeared everywhere a player sees places: the story header showed "Location — Area" (for example "Brightwater — Glassmarket Square"), the map showed the realm name in its realm selector and the region name as the map title, known locations showed as named pins, and Travel Update and location cards used the place names.
- Undiscovered places did not show their names: the map showed "Unknown" and "?" pins (accessible names "Unexplored region" and "Unknown location"). After a reveal, one "Unknown" pin took the revealed location's name.
- In the save (State Editor, read-only), each location carried `Location` `{entryAreaId, parentRegion}`, `Place`, `Name`, `Description`, a full `Transform` (position, rotation, scale), an `Order` number (0, 1, 2 ... in world order) and an empty `MemoryEmbedding` component, plus whatever optional components were authored. `Order` and `MemoryEmbedding` were added by the server.
- The engine created a new area during play under a location: the area had a random 8-character id, a `Name` and a parent location (see [`DetailGeneration` record](detail-generation.md)).

Not tested yet: the journal's World lists (Regions, Locations) for places; the sub-lists did not open in the test browser.

## Pitfalls

- Sending a role component with no `Place`, or two role components on one entity, fails with `game-state.invariant.place-role`. Fix: one `Place` plus one role.
- Factions are not places. A faction entity carries `Name`, `Description`, `Discovery`, `Secrets` (and on revision 2 an optional `Transform`) but no `Place` (starter world; 133 of 134 surveyed factions).
- The old record shape (`Location: { name, basicInfo, x, y, region }`) fails on every branch. Alpha says "Expecting LocationRole" for the old `initialKnown` inside `Location`; move it to `Discovery`.
- Do not send `Transform` on a realm, region, area or faction. It fails at import: "can only supply components.Transform.position.x and y on a Location". Put the parent in the role component.
- A world that lists any mod in `mods`, even an id that does not exist, skips every `spatial-edit` check (beta revision 4 and alpha revision 3, 2026-12-10): two regions in one cell then validate. Validate place edits with `mods` emptied.

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; revision 24 on 2026-12-24): required on every place. A realm without it gives "Realm requires Place.", "Realm requires Transform." and the `place-role` error. `Place` on a faction fails with `place-role` on every branch.
- **Beta (revision 30) and alpha (revision 32) no longer object to a realm or region without `Place`** (valid, no message, 2026-12-24). A location or area without it still fails, but with a confusing message: "Area "area0001" has no Location. Assign it to a Location before saving or publishing." Always send `Place`.
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): `Place` required on every realm, region, location and area, exactly as on alpha. Probe: a realm without `Place` gives "Realm requires Place.", "Realm requires Transform." and `game-state.invariant.place-role` "Entity \"realm001\" needs Place, exactly one place role, and Transform." (the same text on alpha revision 3). The starter world carries `Place` on 5 entities. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha, compatibility revision 3 (seen 2026-12-09): parents in the role components (`Region.parentRealm`, `Location.parentRegion`, `Area.parentLocation`); `Transform` is server-managed. A revision-2 upload is converted by the server.
- alpha, compatibility revision 2 (2026-12-08): place entities with `Transform.parentId` as the parent link.
- prod before 2026-12-15 (document v38), and beta before 2026-12-09: separate `Realm`, `Region`, `Location` and `Area` records with their own fields. See [`Realm` record](realm.md), [`Region` record](region.md), [`Location` record](location.md), [`Area` record](area.md).
- A save through the alpha host can upgrade a world beyond what production accepts (agent guide, "Environment compatibility"). Keep one branch per world.

## Related

[`Realm` record](realm.md), [`Region` record](region.md), [`Location` record](location.md), [`Area` record](area.md), [`Name` record](name.md), [`Description` record](description.md), [`Transform` record](transform.md), [`Discovery` record](discovery.md), [`PlacePaths` record](place-paths.md), [`SceneImages` record](scene-images.md), [`Secrets` record](secrets.md), [`DetailGeneration` record](detail-generation.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: place names in the header, map, Travel Update and location cards; "Unknown"/"?" pins for undiscovered places; State Editor read of location components (`Order`, `MemoryEmbedding` added by the server); an area created in play with a random id.
- `POST /validate` on alpha, Dec 9, 2026 (test-world build notes): revision-2 upload converted to revision 3, valid at draft and publish; `Transform` on a non-location fails at import; parents in the role components.
- Validator probe of empty Realm, Region, Location and Area on alpha, Dec 8, 2026 (wiki `sources/alpha/probes/Location.json`).
- Alpha starter world validated at draft and publish, Dec 8, 2026 (`sources/alpha/examples/starter.json`).
- Field survey, 2 worlds read through alpha (`data/fields/alpha.json`, 3,117 `Place` records).
- Wiki articles: region-maps ("On alpha (v39)"), places ("On alpha (V39)"), save-a-world.
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- `POST /validate` place mistake probes on beta (revision 4) and alpha (revision 3), draft, Dec 10, 2026: identical answers; with any entry in `mods` the `spatial-edit` checks are skipped (`beta_v4_mods_1210.txt`, `alpha_v4_mods_1210.txt`).
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
