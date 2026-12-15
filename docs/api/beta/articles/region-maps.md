---
title: "Region maps and world maps"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "POST /validate on prod, beta and alpha, 2026-12-15 (prod and beta at v39 compatibility revision 9, alpha at revision 11), inside the full starter world: the v39 region with SceneImages, Secrets, NPCLevelRange and FactionPresence was valid with 0 errors and 0 warnings at draft and publish on all three; the v38 region failed at draft on all three (7 errors: Expecting RegionRole, Region requires Place); the place mistake probes (parents, gridPosition, two regions in one cell, entryAreaId, FactionPresence, the old areas map, a realm without Place, Transform on a realm, region, faction or area, a Location Transform.position new and existing at draft and publish, CircleCollider2D on an Area, the same with an entry in mods) gave the same answers on all three branches; a Location with Transform.position now validated (it had failed spatial-edit on December 9-10); a mods entry must be an object with shortId and version; nothing was saved"
  - "Official agent guide for each branch, direct image upload flow section, fetched 2026-12-08"
  - "OpenAPI contract for each branch: POST /uploads, the upload moderate operation, POST /worlds/{shortId}/images/region-map and x-media-constraints, fetched 2026-12-08"
  - "Blank-world snapshot for each branch (locationSettings), 2026-12-08"
  - "Validator probe of an empty Region component, and the starter world's Region record validated at the draft and publish stages, production, 2026-12-08"
  - "Validator effect list for TriggerDefinition effects on each branch, 2026-12-08"
  - "Field survey of Region fields in 2 real worlds read through the production host, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Jun 5, 2026), Alpha (Aug 27, Oct 14, Oct 19, Oct 21, Oct 28, Oct 31, Dec 7 and Dec 9, 2026), Production (Aug 25, Sep 3, Oct 19, Oct 26, Nov 2 and Dec 2, 2026)"
  - "Alpha (v39) validator probes of empty Realm, Region, Location and Area components, and the alpha starter world's place entities validated at the draft and publish stages, 2026-12-08 (compatibility revision 2)"
  - "An alpha Region with SceneImages.map, Secrets, NPCLevelRange and FactionPresence added to the starter world, POST /validate at the draft and publish stages: valid, 0 errors, 0 warnings, 2026-12-08 (compatibility revision 2)"
  - "Field survey of the same 2 real worlds read through the alpha host (v39 place components), 2026-12-08"
  - "Official alpha agent guide after compatibility revision 3 (Region.parentRealm, Region.gridPosition, Location.parentRegion, Area.parentLocation, Transform server-managed, CircleCollider2D.radius, PlacePaths.placeIds, Location.entryAreaId), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: the starter world's places (valid, 0 errors, 0 warnings); a place without Place; a region with no parentRealm, with no gridPosition, with a gridPosition of 1.5, and two regions in one cell; a location with no parentRegion and with a missing one; a new location with Transform.position; entryAreaId left out and naming a missing area; a bad FactionPresence id; the old areas map inside Location; a faction with a Transform (refused before validation)"
  - "location-image effect with a full official link, a short uploads/ link and an off-site link, POST /validate at the draft and publish stages on prod, beta and alpha, 2026-12-08"
  - "Live play in a large world whose region art was painted to join up, with feathering on and off, Oct 2026"
  - "Tester runs on default display settings, Nov 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: one story mention discovered a region and its realm"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "POST /validate on beta and alpha, draft and publish, 2026-12-10: the starter world with any entry in mods, even an id that does not exist, validated a new Location with Transform.position, a Location far outside its region (warnings only), two regions in one cell and an Area with CircleCollider2D, all game-state.invariant.spatial-edit errors without it; a faction with a Transform was still refused before validation"
  - "Beta world saves, 2026-12-09 and 2026-12-10, engine v39 revision 4: with mods emptied, POST /validate failed game-state.invariant.spatial-edit on the server's own version-upgraded copy of a world and on its on-read conversion of a production world, and passed with the Location Transforms removed; a PUT that kept every existing Location Transform unchanged was accepted and read back with 0 differences"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 10, 2026), older drafts show existing grid coordinates"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), paths to a specific area and the starting area's elevation"
summary: "How Voyage builds the world map from Region records, how to add region map art, and how to make neighboring regions read as one map."
---
Voyage's world map is a grid of regions. Each region is a Region record with a position and, usually, one square map image. Locations sit inside regions, and areas sit inside locations. Getting the region records and their art right decides whether players see one continuous map or a patchwork of tiles.

## What a Region holds

This section describes the v38 layout: production until December 15, 2026, and beta until December 9. All three branches now store places in the v39 layout; see [On alpha (v39)](#on-alpha-v39) for the shape to use today.

A region is an entity with a `Region` component. The validator requires `name`, `basicInfo`, `x`, and `y`. An empty Region failed with `game-state.invariant.invalid-map-number` ("x must be a finite number."), so every region needs numeric coordinates.

Here is the v38 Region from our starter world, which validated at the draft and publish stages on production on December 8, 2026. On December 15 it failed at draft on prod, beta and alpha ("Expecting RegionRole …", "Region requires Place."):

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

Real worlds in our field survey (read before the switch) also carried these v38 Region fields:

| Field | What we know |
| --- | --- |
| `realm` | The realm the region belongs to. |
| `hiddenInfo` | Optional hidden text. The notes say it shapes the story, quests, new locations, encounters and NPCs, and is revealed gradually as players explore ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067); [Alpha, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1561894540066168963)). |
| `npcLevelRange` | `min` and `max`. Map headers can show a region's level range ([Prod, September 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1545151882748760137)). |
| `initialKnown` | A boolean. The agent guide does not describe it; see [Places: hidden, discovered and moving](places.md#known-and-hidden-are-two-flags). |
| `images.map.imageUrl` | The region's map image. |
| `images.map.crop` | `focus.x`, `focus.y`, and `zoom`, the crop Studio saves with the image. |

Map behavior for the whole world lives in `initialGameState.locationSettings`. The blank world on all three branches sets `regionSize` to 100, `regionLocationCount` to 8, `newRegionGenerationEnabled` to `true`, and `regionMapBorderFeatheringEnabled` to `false`. Every field, what the validator checks and our travel tests are in [AI task instructions and generation settings](ai-instructions.md#locationsettings). A region's `factions` list links it to [factions](factions-and-lore.md#linking-npcs-and-places-to-a-faction).

## Adding region map art

You can upload your own image or have Voyage generate one.

**Upload.** Use the `REGION_MAP_IMAGE` target. The OpenAPI contract sets these rules:

- At least 600 x 600 pixels. There is no maximum and no required aspect ratio.
- Recommended size is 1000 x 1000.
- At most 5 MiB, as PNG, JPEG, or WebP.

Call `POST /uploads` with `target`, `width`, `height`, and `mimeType`. A 422 means the dimensions do not satisfy the target, for example an image under 600 pixels on a side. Send the bytes to the returned upload link, then moderate the upload with `{"target": "REGION_MAP_IMAGE"}`. Put the returned `data.imageUrl` into the region's `SceneImages.map.imageUrl` (in v38, `images.map.imageUrl`) and save with the conditional replace flow.

Approval belongs to one world, and uploads have a daily cap. See [Images and uploads](images-uploads.md) before a big batch.

**Generate.** `POST /worlds/{shortId}/images/region-map` generates a region map. It needs a paid Voyage plan and uses that plan's Usage; without one it returns 403 `paid_plan_required`. The request can carry the region's name, `basicInfo`, position (`regionX`, `regionY`), `regionSize`, and realm, plus the world's regions, the region's locations, the world background, and an `imagePrompt`. Like every image response, the result does not edit the world. You place the returned link yourself. Uploading your own image uses no Usage.

Patch notes say generated region maps use 1000 x 1000 ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)), region art is square by default ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)), and newly generated maps stay sharp when zoomed in ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). Existing maps were not changed.

## Making regions join up

`locationSettings.regionMapBorderFeatheringEnabled` controls feathering, a soft fade at the edges of each region's map image.

- Beta added the setting in June 2026. With it off, region maps render as square tiles ([Beta, June 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512601707299733554)).
- New worlds use crisp borders by default since late August on alpha and early September on production ([Alpha, August 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1542598775833493524); [Prod, September 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1545151882748760137)). You can still turn feathering on.
- Worlds that had feathering switched on explicitly keep it ([Alpha, October 31](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1566135086330675313)).

In live play in October 2026, a world with feathering on showed blurred edges around each region image. With it off, neighboring region images lined up and read as one continuous map. If your region art is painted to join up, set the field to `false`. Check older worlds too, because they may still have it on.

To spread one large picture across many regions, Studio's Import Map tool splits an image across selected map cells, with crop and grid controls ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956); [Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)).

## Undiscovered regions

Since November 2026 on production, undiscovered regions show as fog with a "?" until the party finds them. Their names and art appear once they are discovered ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). Undiscovered realms and their maps also stay hidden until players find them ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). Alpha's notes add that the narrator no longer gets details about undiscovered neighboring regions ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)). Plan your opening view with that in mind: players will not see a hidden region's art at first.

The notes say a region and its realm become discovered when the narrator mentions them in the story ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246); on alpha, the latest story message, [Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)). Since December 2, in-game Studio can also find an undiscovered region and reveal it on the party map ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). In a December 2026 prod test (engine v38), one question that named an undiscovered region discovered it and its realm. To set a place's starting state, reveal or hide it with a trigger, or move a location, see [Places: hidden, discovered and moving](places.md).

## Location and area art in play

Region maps sit on the map. Places inside them have their own images: `SceneImages.establishingShot.imageUrl` on locations and areas (in v38, `images.establishingShot.imageUrl`).

In tester runs on default display settings (November 2026), players saw the location's image, not the area's own art. Area art showed only after the player turned that display option on. Do not put anything a player must see only in area art.

Triggers can change place images. The validator lists a `location-image` effect with a `location` id, `operator: "set"`, a `value`, and an optional `area`. Patch notes added it in October 2026, for example to show a town at night or in ruins ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067); [Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)). An [example trigger](time-and-clock.md#example-triggers) with a full `https://images.aidungeon.com/user_content/` link validated at the draft and publish stages on all three branches. A short `uploads/<uid>/<file>` link, the form the server stores in record image fields ([Images, uploads and approval](images-uploads.md)), also validated, and an off-site link failed with `game-state.invariant.trigger-location-image-url`; on December 15 the short and off-site links gave the same answers on all three branches at the draft stage. We have not tested in play whether the short form displays, so use the full link. More probe results, including the area error, are in [Places](places.md#changing-a-place-s-image). The effect list has no effect for region map images, so region art stays as you authored it.

## On alpha (v39)

This section now applies to all three branches. Alpha and beta moved to the v39 layout on December 9, 2026 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), and production on December 15: that day its blank world read as version 39, compatibility revision 9, like beta's (alpha's was revision 11), its agent guide and OpenAPI contract matched beta's, and its validator checked v39. On December 15 we re-ran the example and the mistake probes below on prod, beta and alpha: all three gave the same answers. One answer changed from December 10: a Location with `Transform.position` now validates (below). Earlier results name their revision: in our December 10 refreshes, beta's blank world moved from compatibility revision 3 to revision 4, and the revision 3 probes gave the same answers on beta.

All three branches store every place (realm, region, location and area) as one entity built from shared components, and a world read through any host comes back in this layout. See [Building and saving a world](save-a-world.md#errors-and-branch-layouts) for what that means for saving. During the production switch a download could come back without its place components; see [Check that a download is complete](save-a-world.md#check-that-a-download-is-complete).

Since compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), each place names its parent on its role component: `Region.parentRealm`, `Location.parentRegion` and `Area.parentLocation`. The agent guide marks `Transform` as server-managed. Before that, on revision 2, places named their parent in `Transform.parentId`; that layout no longer validates (see below).

Each place needs `Place` and exactly one place role (`Realm`, `Region`, `Location` or `Area`). On revision 3, and on all three branches on December 15, a realm without `Place` failed with `game-state.entity.invariant` ("Realm requires Place."); it also drew "Realm requires Transform." and `game-state.invariant.place-role` ("Entity "realm001" needs Place, exactly one place role, and Transform."), although a realm with `Place` and no `Transform` validates. On revision 2 (December 8), an empty Region failed with `game-state.invariant.place-role` ("needs Place, exactly one place role, and Transform") and with `game-state.entity.invariant` errors for each missing `Place`, `Name`, `Description` and `Transform`.

| Component | What it holds on a region |
| --- | --- |
| `Region` | `parentRealm`, the realm's id, and `gridPosition`, the region's map cell as whole-number `x` and `y`. One region per cell per realm. |
| `Place` | Nothing. It marks the entity as a place. |
| `Name` | `name` |
| `Description` | `text` |
| `Discovery` | `initialKnown` |
| `SceneImages` | `map.imageUrl` and `map.crop` for the region map. Locations and areas use `establishingShot` instead. |
| `Secrets` | `text`, the hidden information |
| `NPCLevelRange` | `min` and `max` |
| `FactionPresence` | `factionIds`; see [Factions on alpha and beta](factions-and-lore.md#on-alpha-v39) |

Leave `Transform` out of a region. On revision 3, the agent guide gives only locations a `Transform.position.x` and `.y`, and a `Transform` on any other entity was refused before validation on alpha: "Entity <id> can only supply components.Transform.position.x and y on a Location." Leaving it out validated. Beta refused a realm, region and faction with a `Transform` the same way at revision 4 (December 10), and on December 15 prod, beta and alpha refused a `Transform` on a realm, region, faction or area with the same message.

What the validator said about region grid cells at the draft stage (alpha at revision 3 on December 9, beta at revision 4 on December 10, and prod, beta and alpha on December 15, all the same; a world that lists a mod skips the one-region-per-cell check, see below):

- A region with no `gridPosition` validated with no diagnostic. We have not checked which cell the server gives it. On alpha, older drafts show eligible regions' existing grid coordinates in Grid Position and JSON without moving them, and positions you set or cleared stay as they are ([Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897)).
- `"x": 1.5` failed with `game-state.schema.invalid-value`: "Expecting GridCoordinate at entities.regn0001.components.Region.gridPosition.x but instead got: 1.5".
- Two regions in the same cell failed with `game-state.invariant.spatial-edit`: "Region "regn0002" overlaps this grid cell. Choose an empty cell in the realm."
- A region with no `parentRealm` validated with the warning `game-state.invariant.place-parent`: "Region "regn0001" needs a containing Realm."

In the two surveyed worlds read through alpha on December 8 (revision 2), regions carried `Secrets`, `NPCLevelRange`, `FactionPresence` and `SceneImages.map` where the production read had `hiddenInfo`, `npcLevelRange`, `factions` and `images.map`. The revision 3 agent guide lists `Secrets`, `SceneImages`, `FactionPresence` and `NPCLevelRange` as optional Region components. The region below, with all four optional components, replaced the starter region and validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings. Validation does not prove how a region plays.

```json
"regn0001": {
  "id": "regn0001",
  "components": {
    "Region": { "parentRealm": "realm001", "gridPosition": { "x": 0, "y": 0 } },
    "Place": {},
    "Name": { "name": "Saltmarsh Coast" },
    "Description": { "text": "A windy coast of marsh and fishing villages." },
    "Discovery": { "initialKnown": true },
    "SceneImages": {
      "map": {
        "imageUrl": "https://images.aidungeon.com/user_content/your-upload.png",
        "crop": { "focus": { "x": 0.5, "y": 0.5 }, "zoom": 1 }
      }
    },
    "Secrets": { "text": "A drowned temple lies under the eastern marsh." },
    "NPCLevelRange": { "min": 1, "max": 5 },
    "FactionPresence": { "factionIds": ["fact0001"] }
  }
}
```

Locations and areas hang under it. The results below are from the draft stage on alpha (revision 3) and beta (revision 4), which gave the same answers on December 10, and from prod, beta and alpha on December 15, which gave the same answers as each other. Where December 15 differs from December 10, the bullet says so:

- A Location names its Region in `Location.parentRegion`. Without one, the validator warns `game-state.invariant.invalid-reference` ("Location "loc00001" needs a containing Region."). An id that does not exist is an error: `game-state.entity.invariant` (`"nope0001" does not exist. Choose an existing Region or remove this reference.`) plus `game-state.invariant.place-parent` ("Location "loc00001" must have a Region parent when placed.").
- Leave `Transform` out of a new Location unless you mean to set its position. The agent guide lists `Transform` as required on a Location, marks it server-managed and says Locations expose `Transform.position.x` and `.y`. A new Location without it validated with 0 errors and 0 warnings, and the server places it. **This answer changed on December 15.** On December 9 and 10, a Location with only `Transform.position.x` and `.y` failed on alpha and beta with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited.") at every position we tried, at draft and publish. On December 15 the same probes validated on prod, beta and alpha at draft and publish with 0 errors and 0 warnings: a new Location with `Transform.position`, and the starter Location given one, with or without a `CircleCollider2D`. A position far outside the region (400, 400) drew only two `game-state.invariant.invalid-map` warnings ("x 400 is outside the containing region's bounds."). We have not saved a world with a Location position since, so we do not know whether a save keeps it. A `z` value, or any other `Transform` field, was still refused before validation. A Location's radius is `CircleCollider2D.radius` (agent guide); a `CircleCollider2D` on an Area failed with "Collision shapes are managed by the game. Creators can change a location’s radius." (the same on all three branches on December 15).
- **A world that lists a mod skips some checks.** With any entry in `mods`, even one whose `shortId` does not exist, the validator accepted two regions in one cell and an Area with a `CircleCollider2D` at draft and publish, on alpha and beta on December 10 and on all three branches on December 15. On December 15 it also accepted `Discovery.hidden` on a region and `Discovery` on an Area, both errors without a mod ([Places](places.md#setting-the-starting-state)). A `Transform` on a faction, realm or region was still refused. Each `mods` entry is an object: on December 15 a bare string failed on all three branches with `game-state.schema.invalid-value` ("Expecting { shortId: string, version: (number | null) }"). A 0-error result for a world with a mod does not show that a save will keep these places. Test new places with `mods` emptied before you save.
- **On December 9 and 10, with `mods` emptied, validate also flagged places the server had already placed.** `POST /validate` has no stored world to compare with, so every Location that carried a `Transform` position counted as an edit. On beta it failed `spatial-edit` even on the server's own version-upgraded copy of a world we had not touched, and passed once the Location `Transform`s were removed. A save (`PUT`) is compared with the stored world instead: a beta save that kept every existing Location `Transform` unchanged was accepted on December 9 and read back with no differences. On December 15 validate accepted Location positions without a mod on all three branches; we have not re-validated a downloaded world or repeated the save test since. Do not strip `Transform` from existing locations to pass validate: they would lose their positions.
- A Location names its first Area in `entryAreaId`. Reordering a Location's Areas changes it (agent guide). Leaving it out validated. An id that does not exist failed twice: `game-state.entity.invariant` (`"nope0001" does not exist. Choose an existing Area or remove this reference.`) and `game-state.invariant.location-entry-area` ("Entry area "nope0001" must be a direct Area child of "loc00001".").
- An Area names its Location in `Area.parentLocation`. An Area with no Location fails with `game-state.invariant.area-location-required`; the other cases are in [Areas without a location](orphan-areas.md).
- The old `areas` map inside `Location` failed with `game-state.schema.invalid-value` ("Expecting LocationRole …") and an unknown-field warning for `areas`.
- Areas list the places they connect to in `PlacePaths.placeIds`. Alpha's December 7 notes say paths that lead to a specific Area take the party directly there, and new games start at the elevation set for the starting Area ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)). The beta and production notes say the same ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). The December 9 notes say a party arriving at a destination with areas but no entry area arrives in the first area. We have not tested any of these in play.

To reorder areas within a location in v39, see [Working with the v38 entity format](v38-entities.md#ordering-records).

## Summary

- All three branches use the v39 layout (production since December 15, 2026). A region is a place entity with `Region`, `Place`, `Name` and `Description`. `Region.parentRealm` names its realm, `Region.gridPosition` its whole-number map cell (one region per cell per realm), and its map image goes in `SceneImages.map.imageUrl`, with an optional `crop`. The example region validated on prod, beta and alpha at draft and publish on December 15.
- Upload region art with the `REGION_MAP_IMAGE` target: at least 600 x 600, 1000 x 1000 recommended, at most 5 MiB. A 422 from `POST /uploads` means the size does not fit the target.
- `POST /worlds/{shortId}/images/region-map` generates art on a paid plan and does not edit the world. Place the link yourself.
- New worlds have `locationSettings.regionMapBorderFeatheringEnabled` off. Keep it off when your region art is painted to join up, and check older worlds.
- Area art shows only when the player turns it on. `location-image` can change location and area art from a trigger (use a full official link), but nothing changes region map art.
- Undiscovered regions and realms stay hidden; the notes say a narrator mention reveals a region and its realm.
- `Transform` is server-managed: leave it off realms, regions, factions and areas (refused before validation). A Location with `Transform.position` failed on December 9 and 10 but validated on all three branches on December 15. A world that lists a mod skips the grid-cell and collider checks, so test with `mods` emptied.
- In v38 (production until December 15, 2026; beta until December 9), a Region held `name`, `basicInfo`, numeric `x` and `y`, and `images.map.imageUrl`. That shape now fails on every branch.

**Read more:** [Realms: parallel worlds and realm travel](realms.md), [Places: hidden, discovered and moving](places.md), [Factions, NPC types, lore and relationships](factions-and-lore.md), [Images, uploads and approval](images-uploads.md), [Working with the v38 entity format](v38-entities.md), [Building and saving a world through the Creator API](save-a-world.md), [Time and the clock](time-and-clock.md), [Making map art](map-art.md), [Areas without a location](orphan-areas.md).
