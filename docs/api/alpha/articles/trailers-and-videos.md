---
title: "Trailers and gameplay videos"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Official OpenAPI for each branch: /worlds/{shortId}/trailer, /worlds/{shortId}/trailer/uploads, /worlds/{shortId}/trailer/uploads/{uploadId}/complete, /saves, /saves/{saveId}/video-creator, /saves/{saveId}/videos and x-media-constraints, fetched 2026-12-08 (identical on all three branches)"
  - "Official agent guide for each branch, sections Trailer upload and removal and Video generation, fetched 2026-12-08"
  - "Blank world and field survey on each branch: no trailer or video field"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production October 19 to December 5, Beta October 12 to December 4, Alpha September 17 to December 3, 2026"
summary: "How a world trailer is uploaded, checked and attached, what file it accepts, who may upload one, and how the Video Creator endpoints make videos from your own saves."
---
Voyage has two kinds of video. A **world trailer** is a video file you upload, and it shows on the world's page. A **gameplay video** is made by Video Creator from moments in one of your own saves. Neither one is a field in the world file. The blank world on every branch has no trailer or video field, and neither does our survey of real worlds.

We did not upload, remove or generate anything for this page. The API steps below come from the official contract, and the rest comes from the patch notes.

## Where a trailer shows

The production notes say "trailers appear on world pages" ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). The alpha notes say players can watch a trailer straight from the world's cover ([Alpha, September 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1550271635330695208)). While a new trailer is processing, the old one stays visible until the new one is ready ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)).

The trailer is attached to the world itself, not written into the world file. You never paste a trailer link into the JSON, and the official contract says "No world replacement is needed" after an upload.

## Who can upload one

| Rule | Value | Source |
| --- | --- | --- |
| Account age | At least 48 hours. Images dropped this wait, but music and trailers kept it. | [Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956), [Beta, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614) |
| World plays | 500 total world plays (1,000 before November 13). On alpha, 250 since December 22. The alpha notes say "active, non-mod worlds" and "combined plays". | [Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936), [Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192), [Alpha, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-5182bfa56874) |
| Mods | No trailers for [Mods](mods-and-remixes.md). Only the alpha notes say this. | [Alpha, October 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1558614814987780200) |
| Daily cap | 20 completed uploads a day. Canceled and failed uploads do not count. Before that it was 5 a day. | [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037), [Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915) |

For the full list of caps, see [Limits](limits.md). The API checks the same rules. The upload request description says it "Preserves account age, play count, daily limits, account restrictions, and world eligibility." If you are not eligible, the completion step answers `403` ("Trailer upload is unavailable for this account or world").

## The trailer file

| Property | Rule | Source |
| --- | --- | --- |
| Format | MP4 (`video/mp4`), MOV (`video/quicktime`) or WebM (`video/webm`) | OpenAPI `mimeType` enum on [`POST /worlds/{shortId}/trailer/uploads`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-trailer-uploads) |
| Size | `fileSize` from 12 to 262,144,000 bytes. That is exactly 250 MiB. The API description and the agent guide write it as "250 MB". | Same OpenAPI request body |
| Length | Five minutes. This appears only in the alpha notes ("the existing 250 MB and five-minute limits"), not in the OpenAPI. | [Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803) |
| Resolution and aspect ratio | Nothing published | - |

The OpenAPI `x-media-constraints` block covers images only. Its targets are `WORLD_COVER`, `AREA_IMAGE`, `ITEM_IMAGE`, `LOCATION_IMAGE`, `NPC_PORTRAIT` and `REGION_MAP_IMAGE`, with a 5 MiB cap and PNG, JPEG or WebP. It has no trailer target, so the image rules on [Image sizes](https://dsar-voyage.github.io/Backup-wiki-Voyage/images.html) and [Images, uploads and approval](images-uploads.md) do not apply to trailers.

Notes about the file:

- Trailers whose audio ran longer than the video used to fail. That was fixed on [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964). The alpha notes say audio may end "slightly after the video", and if Studio cannot read a frame it suggests exporting a fresh MP4 ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)).
- Large trailers that timed out or failed during processing were fixed on [Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956).

## Uploading in Studio

Eligible creators upload trailers in Studio ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). The alpha notes say Studio can upload, replace or remove a trailer ([Alpha, September 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1550271635330695208)), but only for saved worlds ([Alpha, October 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1558614814987780200)).

If the connection drops right after the file finishes uploading, "Try processing again" stays available, so you do not have to upload again ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)). The alpha notes add that this retry does not use another daily upload slot ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)). Several uploads at once may wait for processing capacity ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)).

## Uploading through the Creator API

API trailer uploads came to production on [December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) ([Beta, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1573448006185910493); [Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). Every POST and DELETE below needs its own `Idempotency-Key` header. Reuse a key only to retry the exact same request.

1. **Check eligibility.** Call [`GET /worlds/{shortId}/trailer?includeEligibility=true`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid-trailer). It returns `data.trailerUrl`, the upload eligibility and `data.processing`.
2. **Ask for an upload link.** Call [`POST /worlds/{shortId}/trailer/uploads`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-trailer-uploads) with `{ "fileSize": <bytes>, "mimeType": "video/mp4" }`. Both fields are required. The answer holds `data.uploadId` and `data.uploadUrl`.
3. **Send the file.** PUT the raw bytes to `uploadUrl` with a `Content-Type` that matches your `mimeType`.
4. **Start processing.** Call [`POST /worlds/{shortId}/trailer/uploads/{uploadId}/complete`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-trailer-uploads-uploadid-complete) with a new key. A `202` means processing started, and the answer has `data.processing: true` and `data.uploadId`. A `200` means this upload is already attached, and `data.trailerUrl` holds the link.
5. **Poll.** Call `GET /worlds/{shortId}/trailer` without `includeEligibility`, which skips the play-total and quota checks. Repeat until `data.processing.state` is `ATTACHED`, then read `data.trailerUrl`.

Things the contract warns about:

- Replaying a completion request with the same key returns the original answer, even after processing has finished. Use the GET for the current state.
- `409` on completion means another trailer for this world is still processing.
- A daily-quota `429` on the upload request includes `Retry-After`. It also releases the key, because no upload was allocated, so the same request and key can run again later.
- Other completion answers: `400` (invalid, expired or unverifiable upload), `404` (world or upload not found or not yours) and `500` (trailer operation failed).

## Processing and moderation

Completion starts conversion, moderation and attachment in the background. The agent guide calls the result "the approved trailer", and the media summary says "Trailer completion attaches the approved trailer directly." Rejected and retryable outcomes show up in `data.processing`. The contract names only the `ATTACHED` state, not the others.

We have not tested whether trailer moderation follows the per-world image approval described in [Images, uploads and approval](images-uploads.md).

## Removing a trailer

[`DELETE /worlds/{shortId}/trailer`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-delete-worlds-shortid-trailer) with an `Idempotency-Key` removes the trailer, cancels any pending attachment and returns `data.trailerUrl: null`. In Studio, removal sits next to upload and replace ([Alpha, September 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1550271635330695208)).

## Gameplay videos (Video Creator)

The Creator API can also generate video from your own gameplay. This came to production on [December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) ([Beta, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1573448006185910493)).

| Endpoint | What it does |
| --- | --- |
| [`GET /saves`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-saves) | Lists your active gameplay saves. Saves stay owner-only, even for staff keys. |
| [`GET /saves/{saveId}/video-creator`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-saves-saveid-video-creator) | Returns `data.characters`, `turns` (with moment ids and `eligibleFormats`), `generatedContent` and `save`. Add `focusTurn` to include an older turn. It shares the costly request budget. |
| [`POST /saves/{saveId}/videos`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-saves-saveid-videos) | Queues a generation and answers `202` with the job in `data`. |
| [`GET /saves/{saveId}/videos`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-saves-saveid-videos) | Returns generation statuses. Reload `video-creator` to get finished media links. |

The POST body:

| Field | Rule |
| --- | --- |
| `format` | Required: `cutscene`, `music_text`, `trailer` or `comic` |
| `momentIds` | Required: 1 to 30 moment ids from `video-creator` |
| `focusTurn` | Optional integer, 0 or more |
| `options` | Optional object of format-specific Video Creator options. The OpenAPI does not list them. |

The server works out the moments again from your own save instead of trusting the request. Generation uses the normal Video Creator access, account restrictions and generation billing. A `403` means Video Creator is not available for the account, and a `422` means the selected moments or the normal generation limits rejected the request.

A generated video with format `trailer` is not a world trailer. The agent guide says generation "does not attach a world trailer automatically." We have not tested uploading a generated video through the trailer flow.

## Branch differences

The trailer and Video Creator parts of the OpenAPI and agent guide are the same on prod, beta and alpha (fetched 2026-12-08). The rollout dates differ:

| Change | Prod | Beta | Alpha |
| --- | --- | --- | --- |
| Studio trailers | [October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956) | [October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1559338021755555873) | [September 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1550271635330695208), with eligibility rules on [October 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1558614814987780200) |
| Fix for large trailers | [October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956) | [October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1560754365873127505) | [October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803) |
| 500 plays instead of 1,000 | [November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936) | [November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1570845390369063032) | [November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192) |
| 250 plays instead of 500 (also for story videos) | not in the notes yet | not in the notes yet | [December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-5182bfa56874) |
| Retry processing without uploading again | [November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256) | [November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1572029541562716392) | [November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192) |
| API trailers | [December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) | [November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1573448006185910493) | [November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176) |
| 20 uploads a day | [December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037) | [December 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578587222721175732) | [December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915) |

Alpha's wording of the cap is "per account in a rolling 24-hour period", and on alpha expired uploads do not count either. The five-minute length and the ban on Mods appear only in the alpha notes.

## Not tested

- Any upload, removal or generation call. We did not make one.
- Whether the five-minute limit is enforced on every branch, and how.
- Resolution, frame rate, codec or aspect ratio rules. None are published.
- How the trailer plays on the world page or cover.
- The `options` for each Video Creator format.

## Summary

- A world trailer is attached to the world by its own endpoints. It is not a field in the world file.
- It accepts MP4, MOV or WebM, up to 262,144,000 bytes (250 MiB). The alpha notes add a five-minute limit.
- To upload one, you need an account at least 48 hours old and 500 total world plays. You can complete 20 uploads a day.
- In the API: check eligibility, ask for an upload link, PUT the file, complete, then poll until the state is `ATTACHED`. Processing includes moderation.
- `x-media-constraints` and the 5 MiB cap cover images only.
- Video Creator turns moments from your own saves into `cutscene`, `music_text`, `trailer` or `comic` output. Its output is never attached as a world trailer automatically.

**Read more:** [Limits](limits.md), [Images, uploads and approval](images-uploads.md), [Music and audio](music-and-audio.md), [Publish checklist](publish-checklist.md).
