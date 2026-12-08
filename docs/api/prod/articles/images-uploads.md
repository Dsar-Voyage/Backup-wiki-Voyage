---
title: "Images, uploads and approval"
section: engine
branches: [prod, beta]
verified: 2026-11-25
evidence:
  - "Publish error 403 studio_action_failed while publishing a world, Nov 2026 (Voyage 2.60.3)"
  - "Upload error 429 upload_rate_limited after 2,000 uploads, Nov 2026"
  - "Server rewrite of image links seen on GET after compatibility revision 22, Nov 2026"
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

When you publish, the publish response always shows `visibility: private`. That is normal.

## Upload limits

Uploads are capped at 2,000 images per account per day. Exceeding the daily cap returns 429 `upload_rate_limited`.

Parallel uploads also hit the general rate limit:

- About 3 workers with back-off worked.
- 8 workers did not.

## Short links and full links

Since compatibility revision 22, the server stores record image fields as short links (`uploads/<uid>/<file>`) and re-shortens them on every save. Trigger effect values and script text keep full links.

| Where the image is used | Link format | Behavior |
| --- | --- | --- |
| Record image fields (NPC portraits, location and region images, item images, premade portraits) | `uploads/<uid>/<file>` | Stored as short links since compatibility revision 22 and re-shortened on every save |
| Trigger effect values and script text | Full link | Keeps full links |
| `npc-portrait` effect | Full official image link | A short link fails validation |

When you use an `npc-portrait` effect, you must provide a full official image link. Passing a short link fails validation.

## Display behavior in play

Two behaviors control how players see your images in play:

- **Area images:** Area images only show in play if the player has turned area art on in their settings. By default, players see the location image.
- **Region map borders:** `locationSettings.regionMapBorderFeatheringEnabled` is off in new worlds (crisp borders since September 2026 on production), but older worlds may still have it on. Turning it off makes neighboring region maps line up as one map. See [Region maps and world maps](../guides/region-maps.md).

## Summary

- Image approval belongs to ONE world; reusing an image from another world fails publish with 403 `studio_action_failed` and requires uploading the file again under the target world.
- Uploads are capped at 2,000 images per account per day (429 `upload_rate_limited`), and parallel uploads also hit the general rate limit (about 3 workers with back-off worked; 8 did not).
- Since compatibility revision 22, record image fields store `uploads/<uid>/<file>` and re-shorten on every save, while trigger effect values and script text keep full links and `npc-portrait` requires a full official image link.
- A publish response always shows `visibility: private`; that is normal.
- Area images only show in play if the player turned area art on in their settings, and turning off `locationSettings.regionMapBorderFeatheringEnabled` makes neighboring region maps line up as one map.
