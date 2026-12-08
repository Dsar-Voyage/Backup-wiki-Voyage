---
title: "Region maps and world maps"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Official agent guide for each branch, direct image upload flow section, fetched 2026-12-08"
  - "OpenAPI contract for each branch: POST /uploads, the upload moderate operation, POST /worlds/{shortId}/images/region-map and x-media-constraints, fetched 2026-12-08"
  - "Blank-world snapshot for each branch (locationSettings), 2026-12-08"
  - "Validator probe of an empty Region component, and the starter world's Region record validated at the draft and publish stages, production, 2026-12-08"
  - "Validator effect list for TriggerDefinition effects on each branch, 2026-12-08"
  - "Field survey of Region fields in 2 real worlds read through the production host, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Jun 5, 2026), Alpha (Aug 27, Oct 14, Oct 22, Oct 29 and Oct 31, 2026), Production (Aug 26, Sep 3, Oct 19, Nov 2 and Dec 3, 2026)"
  - "Live play in a large world whose region art was painted to join up, with feathering on and off, Oct 2026"
  - "Tester runs on default display settings, Nov 2026"
summary: "How Voyage builds the world map from Region records, how to add region map art, and how to make neighboring regions read as one map."
---
Voyage's world map is a grid of regions. Each region is a Region record with a position and, usually, one square map image. Locations sit inside regions, and areas sit inside locations. Getting the region records and their art right decides whether players see one continuous map or a patchwork of tiles.

## What a Region holds

A region is an entity with a `Region` component. The validator requires `name`, `basicInfo`, `x`, and `y`. An empty Region failed with `game-state.invariant.invalid-map-number` ("x must be a finite number."), so every region needs numeric coordinates.

Here is the Region from our starter world, which validated at the draft and publish stages:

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

Real worlds in our field survey also carry these Region fields:

| Field | What we know |
| --- | --- |
| `realm` | The realm the region belongs to. |
| `hiddenInfo` | Optional text, like other records. |
| `npcLevelRange` | `min` and `max`. Since September 2026, map headers can show a region's level range. |
| `initialKnown` | A boolean. The agent guide does not describe it. |
| `images.map.imageUrl` | The region's map image. |
| `images.map.crop` | `focus.x`, `focus.y`, and `zoom`, the crop Studio saves with the image. |

Map behavior for the whole world lives in `initialGameState.locationSettings`. The blank world on all three branches sets `regionSize` to 100, `regionLocationCount` to 8, `newRegionGenerationEnabled` to `true`, and `regionMapBorderFeatheringEnabled` to `false`.

## Adding region map art

You can upload your own image or have Voyage generate one.

**Upload.** Use the `REGION_MAP_IMAGE` target. The OpenAPI contract sets these rules:

- At least 600 x 600 pixels. There is no maximum and no required aspect ratio.
- Recommended size is 1000 x 1000.
- At most 5 MiB, as PNG, JPEG, or WebP.

Call `POST /uploads` with `target`, `width`, `height`, and `mimeType`. A 422 means the dimensions do not satisfy the target, for example an image under 600 pixels on a side. Send the bytes to the returned upload link, then moderate the upload with `{"target": "REGION_MAP_IMAGE"}`. Put the returned `data.imageUrl` into the region's `images.map.imageUrl` and save with the conditional replace flow.

Approval belongs to one world, and uploads have a daily cap. See [Images and uploads](../engine/images-uploads.md) before a big batch.

**Generate.** `POST /worlds/{shortId}/images/region-map` generates a region map. It needs a paid Voyage plan and uses that plan's Usage; without one it returns 403 `paid_plan_required`. The request can carry the region's name, `basicInfo`, position (`regionX`, `regionY`), `regionSize`, and realm, plus the world's regions, the region's locations, the world background, and an `imagePrompt`. Like every image response, the result does not edit the world. You place the returned link yourself. Uploading your own image uses no Usage.

Patch notes say generated region maps use 1000 x 1000 (August 2026), region art is square by default (November 2026), and newly generated maps stay sharp when zoomed in (December 2026). Existing maps were not changed.

## Making regions join up

`locationSettings.regionMapBorderFeatheringEnabled` controls feathering, a soft fade at the edges of each region's map image.

- Beta added the setting in June 2026. With it off, region maps render as square tiles.
- Since late August (alpha) and early September (production) 2026, new worlds use crisp borders by default. You can still turn feathering on.
- Worlds that had feathering switched on explicitly keep it (alpha patch notes, October 31, 2026).

In live play in October 2026, a world with feathering on showed blurred edges around each region image. With it off, neighboring region images lined up and read as one continuous map. If your region art is painted to join up, set the field to `false`. Check older worlds too, because they may still have it on.

To spread one large picture across many regions, Studio's Import Map tool splits an image across selected map cells, with crop and grid controls (production, October 19, 2026).

## Undiscovered regions

Since November 2026 on production, undiscovered regions show as fog with a "?" until the party finds them. Their names and art appear once they are discovered. Alpha's October 29, 2026 notes add that the narrator no longer gets details about undiscovered neighboring regions. Plan your opening view with that in mind: players will not see a hidden region's art at first.

## Location and area art in play

Region maps sit on the map. Places inside them have their own images: `images.establishingShot.imageUrl` on locations and areas.

In tester runs on default display settings (November 2026), players saw the location's image, not the area's own art. Area art showed only after the player turned that display option on. Do not put anything a player must see only in area art.

Triggers can change place images. The validator lists a `location-image` effect with a `location` id, `operator: "set"`, a `value`, and an optional `area`. Patch notes added it in October 2026, for example to show a town at night or in ruins. We have not tested which link forms it accepts. The effect list has no effect for region map images, so region art stays as you authored it.

## Summary

- A Region needs `name`, `basicInfo`, and numeric `x` and `y`. Its map image goes in `images.map.imageUrl`, with an optional `crop`.
- Upload region art with the `REGION_MAP_IMAGE` target: at least 600 x 600, 1000 x 1000 recommended, at most 5 MiB. A 422 from `POST /uploads` means the size does not fit the target.
- `POST /worlds/{shortId}/images/region-map` generates art on a paid plan and does not edit the world. Place the link yourself.
- New worlds have `locationSettings.regionMapBorderFeatheringEnabled` off. Keep it off when your region art is painted to join up, and check older worlds.
- Area art shows only when the player turns it on. `location-image` can change location and area art from a trigger, but nothing changes region map art.

**Read more:** [Images and uploads](../engine/images-uploads.md), [Working with the v38 entity format](../guides/v38-entities.md).
