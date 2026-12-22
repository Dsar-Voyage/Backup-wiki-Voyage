---
title: "Images, uploads and approval"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Publish error 403 studio_action_failed while publishing a world, Nov 2026 (Voyage 2.60.3)"
  - "Upload error 429 upload_rate_limited after 2,000 uploads, Nov 2026"
  - "Server rewrite of image links seen on GET after compatibility revision 22, Nov 2026"
  - "Official OpenAPI for each branch: /uploads, /uploads/{uploadId}, /worlds/{shortId}/uploads/{uploadId}/moderate, /worlds/{shortId}/images/*, /usage and x-media-constraints, fetched 2026-12-08 (identical on all three branches)"
  - "Official agent guide for each branch, Direct image upload flow and Endpoint families sections, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Nov 19, Dec 2, Dec 5), Beta (Nov 18, Dec 3), Alpha (Nov 18, Nov 30, Dec 1, 2026)"
  - "Tests on test worlds, Nov 2026: a draft PUT with another world's image from the same account succeeded while publish refused it; another account's upload could not be moderated (404 world_not_found) and its approved image was refused on PUT (403 unapproved_image_upload); a world over the image limit got the 403 with no field named"
summary: "When you add images to a world in Voyage, you need to account for how approval, uploads, link formats, and display settings work."
---
When you add images to a world in Voyage, you need to account for how approval, uploads, link formats, and display settings work. Knowing these rules helps you avoid publish errors, rate limits, and failed validation.

## Image approval and publishing

Image approval belongs to ONE world. If you use an image uploaded and moderated under another world, publishing fails. This happens even if you used the same account and the same pixels.

Publish fails with 403 `studio_action_failed` and this error message:

```text
Upload and approve this image before using it in Studio. Check image field <path>
```

Keep these details in mind when fixing publish errors:

- The error names one image at a time.
- Re-moderating the old upload fails.
- You must upload the file again under the target world.

> **Warning** Do not reuse an image uploaded under another world, even from the same account. Re-moderating the old upload fails. Upload the file again under the target world.

We saw this in November 2026, before the Assets library below. We have not retested it since.

Where each check happens, from our November 2026 tests:

- **Same account, another world.** Saving the draft (`PUT`) with such an image succeeded. Only publish refused it, so a successful draft save proves nothing about approval.
- **Another account's image.** Moderating another account's upload under your world failed with 404 `world_not_found`, and a draft save that used an image approved under the other account's world failed with 403 `unapproved_image_upload`.

The notes match the second case: Studio and the Creator API reject images that haven't been approved or that belong to another creator, and name the image they rejected ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577); [Beta, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1572725830927392818); [Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)).

When you publish, the publish response always shows `visibility: private`. That is normal.

Worlds with more than 2,048 uploaded images could not be published until [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037) and [Beta, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578170987114004714) fixed it. Alpha's note adds that such worlds still have to meet the approval rules and stay within the world size limit ([Alpha, December 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577474746293952684)). In our test, this limit showed as the same 403 "Upload and approve this image before using it in Studio." with no image field named, even after every image had been approved under the world. If that error names no field on a large world, count the world's distinct images first.

## The Assets library

Studio now keeps every image you upload or generate in an Assets library, shared with My images. You can search and filter it, group images into collections, and reuse any image with the "From library" button on image fields. Image fields also keep a history ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). On alpha the library sits under Content > Assets, and eligible images from worlds you own are added when you open Assets or an image picker ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)).

The notes do not say whether "From library" re-approves an image for the world you put it in. We have not tested whether picking another world's image from the library passes publish.

## Upload limits

Uploads are capped at 2,000 images per account per day. Exceeding the daily cap returns 429 `upload_rate_limited`.

Parallel uploads also hit the general [rate limit](api-errors.md#rate-limits):

- About 3 workers with back-off worked.
- 8 workers did not.

New players can upload images as soon as they create an account, instead of waiting 48 hours ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). The alpha notes add a limit of 100 Studio uploads a day during the first 48 hours ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). For other caps, see [Limits](limits.md).

## Through the Creator API

This section describes the official contract. It is the same on prod, beta and alpha. We did not call these endpoints for this page.

### Upload your own image

Uploading your own image uses no Usage. Every side-effecting call needs a unique `Idempotency-Key` header.

1. Check the image locally, then call [`POST /uploads`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-uploads) with `target`, `width`, `height` and `mimeType`. Bad dimensions fail with `422 invalid_image_dimensions` before anything is stored.
2. The answer holds `data.uploadId`, `data.directUploadUrl`, `data.expiresAt` and `data.dailyUploadCount`. The count includes completed uploads and pending allowances issued today, including this one.
3. Before `expiresAt` (about five minutes after issue), send the raw bytes to `directUploadUrl` with HTTP `PUT` and a `Content-Type` that matches the `mimeType` you asked for. If it expires, ask for a new allowance with a new `Idempotency-Key`.
4. Call [`POST /worlds/{shortId}/uploads/{uploadId}/moderate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-uploads-uploadid-moderate) with `{ "target": "NPC_PORTRAIT" }` (or the target you uploaded for). The call names a world in its path, which fits what we saw: approval is per world. On success, `data.imageUrl` is the link to put in the world document.
5. Put `data.imageUrl` in the record's image field, for example `ItemDefinition.imageUrl` for an item (`Image.url` on alpha since December 21, 2026). For a cover, set `world.image`. Moderation does not save the world: save with `PUT /worlds/{shortId}` and `If-Match`, as in [Building and saving a world](save-a-world.md).

If moderation answers `422 studio_media_failed`, the image was rejected before any world edit, and repeating the same key replays that answer ([Idempotency-Key](api-errors.md#idempotency-key)). Fix the image, start again with a new upload and key, and call [`DELETE /uploads/{uploadId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-delete-uploads-uploadid) to remove the rejected or unmoderated object. A moderated upload cannot be deleted this way (`409`), because a world may already use it.

The targets and their sizes, from the OpenAPI `x-media-constraints`:

| Target | Minimum | Recommended |
| --- | --- | --- |
| `WORLD_COVER` | any size | 1280 x 720 |
| `AREA_IMAGE` | 600 x 600 | 750 x 1333 |
| `ITEM_IMAGE` | 600 x 600 | 1000 x 1000 |
| `LOCATION_IMAGE` | 600 x 600 | 750 x 1333 |
| `NPC_PORTRAIT` | 600 x 600 | 750 x 1000 |
| `REGION_MAP_IMAGE` | 600 x 600 | 1000 x 1000 |

Every upload is at most 5 MiB and must be `image/png`, `image/jpeg`, `image/jpg` or `image/webp`. There is no maximum size in pixels and no required aspect ratio. These targets and limits cover images only; world trailers have their own flow (see [Trailers and gameplay videos](trailers-and-videos.md)). `POST /uploads` can also answer `400` (unsupported type), `403` (account not yet eligible), `429` (daily or pending limit) or `503`.

### Generate an image

Generation uses Usage from a paid Voyage plan, the same as generating in Studio. Read [`GET /usage`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-usage) first. A `403` means a paid plan is required (`paid_plan_required`).

| Endpoint | Required fields | Other fields |
| --- | --- | --- |
| [`POST /worlds/{shortId}/images/npc`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-npc) | `npcName`, `npcType` | `basicInfo`, `gender`, `portraitPrompt`, `visualDescription`, `cacheHitsConsumed` |
| [`POST /worlds/{shortId}/images/item`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-item) | `itemName` | `imagePrompt`, `itemCategory`, `itemDescription`, `itemSlot`, `mediaContent` |
| [`POST /worlds/{shortId}/images/location`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-location) | none | `imagePrompt`, `locationName`, `locationBasicInfo`, `locationHiddenInfo`, `regionName`, `regionBasicInfo`, `worldBackground` |
| [`POST /worlds/{shortId}/images/area`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-area) | none | the location fields plus `areaName`, `areaDescription`, `areaPaths` |
| [`POST /worlds/{shortId}/images/region-map`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-images-region-map) | none | `imagePrompt`, `regionName`, `regionBasicInfo`, `regionRealm`, `realmBasicInfo`, `regionSize`, `regionX`, `regionY`, `regionLocations`, `allRegions`, `worldBackground` |

Every generation body also takes these shared fields:

- `excludedUrls`: up to 100 links.
- `imageModelSource`: a string.
- `imagePromptConfiguration`: an object with `areas`, `items`, `locations`, `npcs` and `regions` strings.

A `503` with `studio_unavailable` is safe to retry after `Retry-After`. A `studio_media_failed` is a settled attempt: the same key replays it, so use a new key only for a deliberate new try.

The official guide says image responses do not edit the world. Put the returned link into the downloaded world yourself and save with the conditional replace flow. For item art in particular, see [Items](items.md).

## Short links and full links

Since compatibility revision 22, the server stores record image fields as short links (`uploads/<uid>/<file>`) and re-shortens them on every save. Trigger effect values and script text keep full links.

| Where the image is used | Link format | Behavior |
| --- | --- | --- |
| Record image fields (NPC portraits, location and region images, item images, premade portraits) | `uploads/<uid>/<file>` | Stored as short links since compatibility revision 22 and re-shortened on every save |
| Trigger effect values and script text | Full link | Keeps full links |
| `npc-portrait` effect | Full official image link | A short link fails validation |

When you use an `npc-portrait` effect, you must provide a full official image link. Passing a short link fails validation. See [Portrait swaps](portrait-swaps.md).

## Display behavior in play

Two behaviors control how players see your images in play:

- **Area images:** Area images only show in play if the player has turned area art on in their settings. By default, players see the location image.
- **Region map borders:** `locationSettings.regionMapBorderFeatheringEnabled` is off in new worlds (crisp borders since September 2026 on production), but older worlds may still have it on. Turning it off makes neighboring region maps line up as one map. See [Region maps and world maps](region-maps.md).

## Summary

- Image approval belonged to ONE world in our November 2026 tests; reusing an image from another world failed publish with 403 `studio_action_failed`, although the draft save passed. Another account's images are refused already on save. Whether the new Assets library changes this is untested.
- Uploads are capped at 2,000 images per account per day (429 `upload_rate_limited`), and parallel uploads also hit the general rate limit (about 3 workers with back-off worked; 8 did not).
- Through the API: `POST /uploads`, PUT the bytes before `expiresAt`, then `.../moderate` under the target world and place `data.imageUrl` in the world. Generation needs a paid plan and Usage; check `GET /usage` first.
- Since compatibility revision 22, record image fields store `uploads/<uid>/<file>` and re-shorten on every save, while trigger effect values and script text keep full links and `npc-portrait` requires a full official image link.
- A publish response always shows `visibility: private`; that is normal.
- Area images only show in play if the player turned area art on in their settings, and turning off `locationSettings.regionMapBorderFeatheringEnabled` makes neighboring region maps line up as one map.

**Read more:** [Portrait swaps](portrait-swaps.md), [Items](items.md), [Places: hidden, discovered and moving](places.md), [Trailers and gameplay videos](trailers-and-videos.md), [API errors, retries and access](api-errors.md), [Limits](limits.md), [Building and saving a world](save-a-world.md), [Image model and image prompt settings](image-settings.md), [Making map art](map-art.md).
