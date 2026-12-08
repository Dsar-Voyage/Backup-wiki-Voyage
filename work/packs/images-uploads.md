title: Images, uploads and approval
section: engine
branches: [prod, beta]
verified: 2026-11-25
evidence:
- "Publish error 403 studio_action_failed while publishing a world, Nov 2026 (Voyage 2.60.3)"
- "Upload error 429 upload_rate_limited after 2,000 uploads, Nov 2026"
- "Server rewrite of image links seen on GET after compatibility revision 22, Nov 2026"
FACTS:
- Image approval belongs to ONE world. An image uploaded and moderated under another world (even by the same account, same pixels) fails publish with 403 `studio_action_failed`: "Upload and approve this image before using it in Studio. Check image field <path>". The error names one image at a time. Re-moderating the old upload fails; upload the file again under the target world.
- Uploads are capped at 2,000 images per account per day (429 `upload_rate_limited`). Parallel uploads also hit the general rate limit: about 3 workers with back-off worked, 8 did not.
- Since compatibility revision 22 the server stores record image fields (NPC portraits, location and region images, item images, premade portraits) as short links `uploads/<uid>/<file>` and re-shortens them on every save. Trigger effect values and script text keep full links, and an `npc-portrait` effect must use a full official image link (a short link fails validation).
- A publish response always shows `visibility: private`; that is normal.
- Area images only show in play if the player has turned area art on in their settings; by default players see the location image.
- `locationSettings.regionMapBorderFeatheringEnabled` defaults to on in new worlds; turning it off makes neighbouring region maps line up as one map.
