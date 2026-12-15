---
title: "Making map art for regions and the world map"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Official OpenAPI for each branch, x-media-constraints for REGION_MAP_IMAGE and the region-map generation request, fetched 2026-12-08"
  - "Our own POST /validate runs on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: location coordinates from 0 to 100 and -51, second regions at duplicate, fractional, negative and distant coordinates, region map images with full, short and off-site links, with and without a crop, regionMapBorderFeatheringEnabled as a boolean and a string, and the example on this page. The alpha runs used compatibility revision 2, before alpha moved to revision 3 that day"
  - "Official alpha agent guide after compatibility revision 3 (Region.gridPosition, whole numbers, one region per cell per realm), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: a region at x 1.5 and two regions in one cell (both errors)"
  - "Our own 400-region world, Oct-Dec 2026: one master image cut into 2048-pixel region tiles, uploaded and approved under the world (draft save, read back 400 of 400), feathering off; the tiles lined up as one map in play"
  - "Tile repaint upscales of region art for two large worlds, Oct-Dec 2026: overlapping sub-tiles repainted by an image model and stitched; measured seam differences; failure cases"
  - "Upload and publish errors in our worlds, Nov 2026: per-world approval, 2,000 uploads per account per day, the rate limit with 8 parallel uploads, a world over the image cap"
  - "Live play in a large world whose region art was painted to join up, with feathering on and off, Oct 2026"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the v39 region on this page with SceneImages.map at grid cell 1, -1 validated at draft and publish with 0 errors and 0 warnings; without a crop it failed with the Expecting { focus ... } message on all three; on prod a Location Transform.position x of 50 validated cleanly and 51 or -51 drew invalid-map (outside the containing region's bounds)"
summary: "How to plan, paint, cut, upscale, upload and attach region map art so the world map reads as one picture, with the validator rules and the traps we hit."
---
Voyage draws its world map from region records. Each region is one square on a grid, and each square shows one image. If you paint those images as pieces of one picture, players see a single continuous map. This guide covers the whole job: planning the grid, the image rules, painting and cutting, upscaling, uploading and attaching the art.

The Region record, discovery and feathering are covered in [Region maps and world maps](region-maps.md). Upload and approval rules for every kind of image are in [Images, uploads and approval](images-uploads.md).

## 1. Plan the grid

**Regions.** A region's `x` and `y` give its square on the map. On all three branches they are `Region.gridPosition.x` and `.y`: whole numbers, one region per cell per realm (alpha and beta since compatibility revision 3, [Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219), [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); production since its move to v39 on December 15, 2026). In the v38 layout (production until December 15, beta until December 9) they were `x` and `y` fields of the `Region` component, and that validator did not check the grid: a second region at the same `x` and `y` as the first, at `0.5`, at negative numbers and at `1000, 1000` all validated with no warning. On revision 3 (alpha on December 9, beta on December 10), and on all three branches on December 15 ([Region maps](region-maps.md#on-alpha-v39)), `1.5` failed with `game-state.schema.invalid-value` ("Expecting GridCoordinate …"), and a second region in the same cell failed with `game-state.invariant.spatial-edit` ("Region "regn0002" overlaps this grid cell. Choose an empty cell in the realm."). A region at cell 1, -1 validated on all three branches on December 15; we have not rerun distant cells there. Use whole numbers, one step per square, and check for duplicates yourself.

In our own 400-region world, `x` ran from 1 to 20 and `y` from −20 to −1. A tile cut from column *c* and row *r* of the master image (counting from 0 at the top left) went to `x = c + 1` and `y = −(r + 1)`. So `x` grows to the right and `y` grows upward. The tiles lined up as one map in play with this layout. It is our convention, not an official rule, but it matched what Voyage drew.

**Places inside a region.** A location's position is local to its region and centered on it. In v38 it was the location's `x` and `y`; in v39 it is `Transform.position.x` and `.y`, which the server sets when you leave it out ([Region maps](region-maps.md#on-alpha-v39)). With the default `locationSettings.regionSize` of 100, every value from −50 to 50 validated in v38, and 51 or −51 drew a warning:

```text
game-state.invariant.invalid-map: x 51 is outside the local region bounds (50 units of distance from center).
```

So the bounds are half of `regionSize` in each direction. It is a warning, so the world still saves. In v39 the bound is the same: on December 15, 2026 a `Transform.position.x` of 50 validated cleanly on prod, and 51 or −51 drew `game-state.invariant.invalid-map` worded "x 51 is outside the containing region's bounds." Lay out your art so that the places a location sits on are where its coordinates put it.

**Region size and scale.** `regionSize` is one number for the whole world. It also changes travel: with `regionSize` 500, nearby places in our tests were far enough apart that short errands turned into journeys with travel encounters ([AI task instructions and generation settings](ai-instructions.md#locationsettings)). Pick it for travel feel, then paint to it.

## 2. Image rules

From the OpenAPI `x-media-constraints` (the same on all three branches; also on [Image sizes](https://dsar-voyage.github.io/Backup-wiki-Voyage/images.html)):

| Rule | Region map image (`REGION_MAP_IMAGE`) |
| --- | --- |
| Minimum | 600 x 600 pixels |
| Recommended | 1000 x 1000 pixels |
| Maximum | none in pixels |
| Aspect ratio | no required ratio |
| File | at most 5 MiB; PNG, JPEG or WebP |

Region art is square by default ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)), and generated region maps are 1000 x 1000 ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). Since [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) newly generated maps stay sharp when zoomed in.

Our 400 region tiles were 2048 x 2048 JPEGs, the largest 2.8 MiB. They uploaded and passed moderation, and looked sharp to us at the map's zoom. One upload got a `422` dimension error that passed on retry. Keep files well under 5 MiB: a 2048-pixel PNG of a detailed map can pass it.

## 3. Paint one picture, then cut it

Squares painted one at a time almost never meet at the edges. What worked for us:

1. Make one master image for the whole grid (or one per group of neighboring regions). Its size is the number of squares times the tile size.
2. Cut it into equal squares on the grid, one per region, with no gaps and no overlap between the final tiles.
3. Keep a small margin of real map around each square while you work on it (we used 1/16 of a tile), so edits near an edge can be blended with the neighbor before the final cut.

Studio has an Import Map tool that splits one image across selected map cells, with crop and grid controls ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). We cut our tiles ourselves.

Things that don't fit the grid, such as a far-off island, can be a separate square placed away from the main map. Its scale won't match its neighbors, so keep it apart.

## 4. Upscale or repaint by tiles

A whole-world master is usually soft once it is cut into hundreds of squares. Our way to add detail without a paid upscaler:

1. Split the image into a grid of overlapping sub-tiles. We used 10 x 10 per region or block, with 12.5% overlap.
2. Have an image model repaint each sub-tile at its native resolution, with the same short prompt every time: keep every coastline, road and building where it is, add detail, add no text.
3. Stitch the sub-tiles back, matching each seam inside the overlap, and match low-frequency color to the source so the tiles don't drift in tone.
4. Cut the region squares from the stitched result.

Measured on the stitched results, the median color difference along seams was between about 3 and 9 out of 255 per run, which we could not see at full size.

Traps we hit:

- **Flat sea next to skipped tiles.** We skipped open-sea sub-tiles to save time. The model then painted strong swell on the near-flat tiles beside them, and the boundary showed as a rectangle. Calm those tiles, or repaint them too.
- **A smooth patch becomes a lake.** Blurred or flat fills, such as a painted-over label, were redrawn as water. Fill with texture from nearby land instead.
- **The source wins over the prompt.** A note like "paint this as forest" did not override a snowfield in the source; it came back as open sea with islands. Fix the source first.
- **Invented buildings.** On terrain-only sub-tiles the model added houses. Separate prompts for built-up and open-country tiles stopped it.
- **Pasted rectangles show.** Matching the color of a pasted-in patch did not hide it, because the texture changes at the edge. Repaint the whole area around it instead.

## 5. Turn feathering off

`locationSettings.regionMapBorderFeatheringEnabled` fades each region's edges. With it on, a world painted to join up showed blurred seams; with it off, the tiles read as one map (live play, October 2026). New worlds have it off by default, but older worlds may not ([Region maps](region-maps.md#making-regions-join-up)). It must be a boolean: `"false"` as a string was an error.

## 6. Upload and approve under the world

Upload each tile with the `REGION_MAP_IMAGE` target, then moderate it under the world that will use it. The full flow is in [Images, uploads and approval](images-uploads.md#upload-your-own-image). What decides whether a big map goes in cleanly:

- **Approval belongs to one world.** An image uploaded and moderated under another world, even from the same account, made publish fail. A draft save did not catch it: only publish did. Upload the files again under the target world.
- **2,000 uploads per account per day.** A 400-region map is a fifth of that.
- **Go slowly.** About 3 parallel uploads with back-off worked; 8 hit the rate limit.
- **The image cap.** Worlds with more than 2,048 uploaded images could not publish until [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037). Our world over that cap got a publish error that named no image field.

The validator does not check where a region image link points. A full official link, a short `uploads/...` link and an off-site link all validated on all three branches. So a clean validation says nothing about approval or hosting: only images uploaded and approved for this world will publish.

## 7. Attach the art

On all three branches (v39), the image goes in the region's `SceneImages.map` component. In the v38 layout (production until December 15, 2026) it was `Region.images.map`. Both need a `crop` next to the link. Without one, the validator answered (v38 shown; on December 15 the v39 message on all three branches ended in `...SceneImages.map.0.crop but instead got: undefined`):

```text
Expecting { focus: { x: number, y: number }, zoom: number } at ... images.map.crop but instead got: undefined
```

Our full-square tiles used `focus` 50, 50 and `zoom` 100, the values in our world after upload. This region replaced the starter world's region and validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings:

```json
"regn0001": {
  "id": "regn0001",
  "components": {
    "Region": { "parentRealm": "realm001", "gridPosition": { "x": 1, "y": -1 } },
    "Place": {},
    "Name": { "name": "Saltmarsh Coast" },
    "Description": { "text": "A windy coast of marsh and fishing villages." },
    "Discovery": { "initialKnown": true },
    "SceneImages": {
      "map": {
        "imageUrl": "https://images.aidungeon.com/user_content/00000000/example-map.png",
        "crop": { "focus": { "x": 50, "y": 50 }, "zoom": 100 }
      }
    }
  }
}
```

**The same region in the v38 layout (production until December 15, 2026)**
This validated on prod and beta on December 9, 2026, before v39 reached them. It now fails on all three branches.

```json
"regn0001": {
  "id": "regn0001",
  "components": {
    "Region": {
      "name": "Saltmarsh Coast",
      "basicInfo": "A windy coast of marsh and fishing villages.",
      "x": 1,
      "y": -1,
      "realm": "realm001",
      "images": {
        "map": {
          "imageUrl": "https://images.aidungeon.com/user_content/00000000/example-map.png",
          "crop": { "focus": { "x": 50, "y": 50 }, "zoom": 100 }
        }
      }
    }
  }
}
```

The link is a placeholder. Use the `imageUrl` that moderation returns. The server stores record image links in the short `uploads/...` form ([Images, uploads and approval](images-uploads.md#short-links-and-full-links)). Validation shows the records are well formed; it does not show how the map draws.

Save the world with the conditional replace flow in [Building and saving a world](save-a-world.md), then read it back and count the regions that have art.

## Generating instead of painting

`POST /worlds/{shortId}/images/region-map` generates one region at a time. It uses Usage from a paid plan, and its result does not edit the world. It can take the region's name, description, position, `regionSize`, realm, the other regions and the region's locations, the world background and an `imagePrompt` ([Region maps](region-maps.md#adding-region-map-art)). The world's `regions` image prompt holds style text for generated maps; see [Image model and image prompt settings](image-settings.md). Generated squares are made one by one, so expect to blend their edges or repaint them as one picture.

## Not yet tested

- Which way Voyage reads `y` in a world that uses positive `y` values. We only built grids with negative `y`.
- What other `crop` values do on the map.
- Whether players see region art outside the grid you planned, such as fractional or duplicate coordinates.
- Whether the Import Map tool keeps tile edges exact.

## Summary

- Plan a whole-number grid in `Region.gridPosition`: in v39 (all three branches since December 15, 2026) a fractional cell or two regions in one cell is an error, unless the world lists a mod.
- Location coordinates are local to the region and must stay within half of `regionSize` of its center, or they draw an `invalid-map` warning.
- Paint one picture and cut it into equal squares; upscale by repainting overlapping sub-tiles and stitching them.
- Turn feathering off, upload and approve every tile under the world that uses it, and keep under the daily upload cap.
- Every map image needs a `crop`; `focus` 50, 50 and `zoom` 100 showed the full square for us.

**Read more:** [Region maps and world maps](region-maps.md), [Images, uploads and approval](images-uploads.md), [Image sizes](https://dsar-voyage.github.io/Backup-wiki-Voyage/images.html), [Image model and image prompt settings](image-settings.md), [Realms](realms.md).
