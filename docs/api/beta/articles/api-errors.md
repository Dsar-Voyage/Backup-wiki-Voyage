---
title: "API errors, retries and access"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Official OpenAPI contract for each branch (ErrorResponse, ValidationResponse, components/responses, securitySchemes, Idempotency-Key and If-Match parameters, per-operation error descriptions), fetched 2026-12-08; the error parts are identical on all three branches"
  - "Official agent guide for each branch, sections Discover the contract, Safe world edit loop, Measure a change, Direct music upload flow, Trailer upload and removal and Mutation and failure rules, fetched 2026-12-08; those sections are identical on all three branches"
  - "Our own read-only requests on prod, beta and alpha, 2026-12-08: GET /openapi.json without a key, and POST /validate with malformed JSON, an empty object, a bad stage, a world without initialGameState, a text/plain body, a valid starter world, no Authorization header, a made-up key, an Origin header and a 65 MiB body"
  - "Bulk image uploads, Nov 2026: 3 parallel workers with back-off worked, 8 hit a 429 'Creator API rate limit exceeded'"
  - "A world PUT answered 412 revision_conflict after a Studio or platform re-save left the content byte-identical, Nov 2026"
  - "Voyage patch notes stored verbatim in this wiki's changelog (linked where used)"
summary: "The Creator API's error shape, every status code it uses, rate limits, Idempotency-Key and If-Match rules, key access, and a retry policy built only from the official contract and guide."
---
Every Creator API error has the same JSON shape. The `code` inside it tells you what to do, and the HTTP status alone often does not: one `409` must be retried after a re-read, another must never be retried. This page lists the codes, the rate-limit and idempotency rules, and the retry policy the official guide asks for.

The OpenAPI contract and the agent guide say the same about errors on prod, beta and alpha, and our test requests got the same answers on all three.

## The error envelope

The contract's `ErrorResponse` schema and the guide's "Mutation and failure rules" give the shape. This is what `POST /validate` returned for a body that was not valid JSON (request id shortened):

```json
{"error": {"code": "invalid_json", "message": "Request body is not valid JSON"}, "requestId": "<uuid>"}
```

| Field | Notes |
| --- | --- |
| `error.code` | Required. A machine-readable string. Most codes are snake_case (`revision_conflict`); the playtest endpoints use kebab-case (`invalid-config`, `not-allowed`), and one description lists both `world-not-found` and `world_not_found`. Match both spellings. |
| `error.message` | Required. Human-readable text. |
| `error.details` | Optional object of "structured facts for acting on the error". The contract names one use: `studio_version_upgrade_required` carries `sourceVersion` and `targetVersion`. |
| `requestId` | Required, a UUID. Our error responses carried the same value in an `x-request-id` header. The guide says to give this id when you report repeated failures. |

A failed validation is not an HTTP error. `POST /validate` answers `200` with `data.valid`, `data.stage`, `data.errors` and `data.warnings`; each issue has `code`, `message` and `path` ([ValidationResponse](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#schema-validationresponse)). The validator codes are listed on [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).

## What our test requests returned

We sent these on 2026-12-08 to prod, beta and alpha. Nothing was saved. Every branch gave the same status, code and message.

| Request | Status | Code and message |
| --- | --- | --- |
| `GET /openapi.json` without a key | 200 | The contract |
| `POST /validate`, body cut off mid-JSON | 400 | `invalid_json`: "Request body is not valid JSON" |
| `POST /validate`, `{"stage": "bogus", ...}` | 400 | `invalid_request`: "stage must be draft or publish" |
| `POST /validate`, body sent as `text/plain` | 415 | `unsupported_media_type`: "Content-Type must be application/json" |
| `POST /validate`, no `Authorization` header | 401 | `unauthenticated`: "Authorization bearer token is required" |
| `POST /validate`, a made-up key in the right format | 401 | `unauthenticated`: "Authorization bearer token is invalid" |
| `POST /validate` with an `Origin` header | 403 | `browser_origin_forbidden`: "Browser-origin requests are not supported" |
| `POST /validate`, a 65 MiB body | 413 | `request_too_large`: "Request body exceeds 64 MiB" |
| `POST /validate`, `{}` or `{"world": {}}` | 200 | `valid: false`, 30 errors, all [`game-state.schema.invalid-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-schema-invalid-value) |
| `POST /validate`, the starter world at `draft` | 200 | `valid: true` |

The contract's status lists are not complete. It lists only `200` for [`POST /validate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-validate), and it lists `401`, `413` and `415` for no operation at all. Neither the contract nor the guide names `browser_origin_forbidden` or `request_too_large`. It also marks `world` and `world.initialGameState` as required, yet a body without them was validated as an empty world instead of being rejected. Handle any status, not only the ones the contract lists.

## Status codes

The middle column summarizes the contract's response descriptions across all 60 operations.

| Status | What the contract uses it for | Codes named | What to do |
| --- | --- | --- | --- |
| 400 | Bad request body, query or header | `invalid_request`, `invalid_game_state` (the message names the failing paths), `invalid_revision` (If-Match is not a quoted revision), `short_id_mismatch`, `invalid_range`, `invalid_analytics_view`, `invalid_query`, `invalid-config` | Fix the request. Don't resend it unchanged. |
| 401 | Not in the contract. We got it with no `Authorization` header and with a made-up key. | `unauthenticated` | Send `Authorization: Bearer <key>` with a key that exists. |
| 403 | Feature, plan, pilot or account not eligible | `paid_plan_required`, `analytics_not_enabled`, `not-allowed` (playtest pilot); also "Account is less than 48 hours old" (music), "Account is not yet eligible to upload"; we also got `browser_origin_forbidden` for a request with an `Origin` header | Tell the creator. Retrying will not help. For `browser_origin_forbidden`, drop the `Origin` header. |
| 404 | Not found **or not owned** | `world-not-found`, `run-not-found` | Check the id and the account. Another creator's world answers 404, not 403. |
| 409 | State conflict | `studio_version_mismatch`, `studio_version_upgrade_required`, `revision_version_mismatch`, `world_changed`, `version_upgrade_mismatch`, `request_in_progress`, `run-already-active`, `limit-reached`, `draft-unavailable` | Depends on the code; see the retry policy below. |
| 412 | The world changed since your read | `revision_conflict` | Read again, redo the change, then save. |
| 413 | Not in the contract. We got it for a body over 64 MiB. | `request_too_large` | Send less. Don't resend it unchanged. |
| 415 | Not in the contract. We got it for a non-JSON body. | `unsupported_media_type` | Send `Content-Type: application/json`. |
| 422 | Validation, generation or media rejected | `studio_media_failed`, `invalid_image_dimensions` | Fix the input. For a rejected image, use a new upload and a new key. |
| 428 | `If-Match` missing | `revision_required` | Read the world and send its `ETag`. |
| 429 | Rate or daily limit | `moderation_daily_limit`; we have also seen `upload_rate_limited` | Wait. See [Rate limits](#rate-limits). |
| 500 | Listed once: "Trailer operation failed" | none | Check state with a read before trying again. |
| 503 | Service unavailable, or a change whose outcome is unknown | `studio_unavailable`, `request_status_unknown`, `analytics_unavailable` | `studio_unavailable` and `analytics_unavailable`: retry after `Retry-After`. `request_status_unknown`: reconcile first. |

Two `403` codes on saves and publishes come from images, not keys. A `PUT` that uses an image approved under another world answered `403 unapproved_image_upload` in our tests, and a publish can answer `403 studio_action_failed`. See [Images, uploads and approval](images-uploads.md#image-approval-and-publishing). Since November the notes say Studio and the API reject unapproved images or images that belong to another creator, and name the image ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577); [Beta, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1572725830927392818)).

The version-mismatch codes became clear, non-retryable errors in October; before that the API retried them endlessly ([Alpha, October 6](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1557166499213348975), [Beta, October 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1558243594559557632), [Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). `revision_version_mismatch` replaced a generic error a week later ([Alpha, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1559336112021835826), [Beta, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1559338021755555873), [Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). What each version code means for your draft is in [Building and saving a world](save-a-world.md#errors-and-branch-layouts).

## Rate limits

The guide says: "Respect `429`, `Retry-After`, and the `RateLimit-*` headers." The contract declares no `RateLimit-*` headers, so this is what we saw:

| Header | What we saw on 2026-12-08 |
| --- | --- |
| `RateLimit-Limit` | `480` on every branch |
| `RateLimit-Remaining` | Counted down from the limit |
| `RateLimit-Reset` | Counted down in seconds. On beta it went from 4 to 60 between two requests while Remaining went from 395 back to 477. That fits a window of about one minute, but Voyage doesn't document the window. |

- The headers came only on `200` answers. Our `400`, `401` and `415` answers had none.
- `RateLimit-Remaining` sometimes fell by more than one per request we sent. We did not test whether other clients on the same account share the count, or whether requests are weighted. Read the headers instead of counting your own calls.
- We did not trigger a `429` to see its headers. The contract types `Retry-After` as whole seconds, at least 1. For `studio_unavailable` the guide says it is "normally 5 seconds".

The contract lists `429` on 26 of its 60 operations. It does not list it for `GET`, `PUT` or `PATCH` on a world, for creating records, or for `POST /validate`. Don't take that to mean those calls are never limited.

### The costly-request limit

Some calls share a separate per-account "costly" limit. The contract and guide don't give its size.

- Publishing ([`POST /worlds/{shortId}/publish`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-publish))
- All analytics reads; the guide says to "fetch a range once rather than one day at a time" (see [World analytics](world-analytics.md))
- Starting a playtest ([`POST /worlds/{shortId}/playtests`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-playtests)); polling and estimates use the normal limits
- Reading Video Creator moments ([`GET /saves/{saveId}/video-creator`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-saves-saveid-video-creator))
- Feedback state, reproduction links and deletes, with a "Per-account costly feedback budget"

### Daily limits

Daily caps also answer `429`. The numbers are on [Limits](limits.md#images-music-and-trailers).

- **Moderation.** Publishing can answer `429 moderation_daily_limit`; "no publication occurred". The claim on your key is released, so the same request and key can be retried after the limit resets.
- **Image uploads.** [`POST /uploads`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-uploads) answers `429` for the "daily or pending upload limit". We have seen `upload_rate_limited` after 2,000 uploads in a day ([Upload limits](images-uploads.md#upload-limits)).
- **Music uploads.** Each issued slot counts toward the 200-a-day limit, including failed or abandoned uploads.
- **Trailers.** A daily-quota `429` includes `Retry-After` and releases the key, so the same request and key can go again after recovery.

When we uploaded images in bulk, 3 parallel workers that backed off on `429` worked, and 8 workers hit "Creator API rate limit exceeded".

## Idempotency-Key

The guide: "Every side-effecting `POST` and world/trailer `DELETE` requires a unique `Idempotency-Key`. Reuse the same key only for an exact retry of the same request."

- **Which calls.** The contract requires the header on 25 operations. On 19 of them it allows at most 128 characters; on the other 6 (world restore from trash, music generation, trailer uploads, completion and removal, and video generation) it sets no maximum. Keep keys to 128 characters.
- **Calls that need none.** `PUT /worlds/{shortId}` and `PATCH /worlds/{shortId}/order` (they use `If-Match`), `POST /validate`, playtest estimates and [`POST /worlds/{shortId}/mod-impact`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-mod-impact).
- **Contract and guide differ.** The guide asks for a "separate `Idempotency-Key`" on `POST /uploads/music/{uploadId}/finalize`; the contract lists no header there. Sending one costs nothing.
- **Replay window.** A protected key stays protected for 24 hours.

What happens to a key after an error decides whether you may reuse it:

| Answer | Key afterwards | Next step |
| --- | --- | --- |
| A clean failure before any side effect: `studio_unavailable`, input or eligibility errors, rate limits, `revision_conflict`, `studio_version_mismatch`, `revision_version_mismatch`, `moderation_daily_limit`, a trailer daily-quota `429` | Released | Retry the identical request with the same key only when the error is retryable. After changing the request, use a new key. |
| `request_in_progress` | Protected for 24 hours | Wait at least `Retry-After`, which is "the earliest useful recheck, not an expiry promise". For music, don't switch to a new key: that asks for another quota slot. |
| `request_status_unknown` (`503`) | Protected for 24 hours | The change may have happened. Read the world (and the Studio state) before you retry. This covers world replacement and publishing. |
| A settled result, such as `422 studio_media_failed` or an accepted trailer completion | The same key replays the original answer | Use a new key only for a deliberate new attempt. For a trailer, read the current state with `GET` instead of replaying. |
| An upload allowance that expired (about five minutes) | n/a | Ask for a new allowance with a new key. |

## ETag and If-Match

Four calls require `If-Match`: [`PUT /worlds/{shortId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-put-worlds-shortid), [`POST /worlds/{shortId}/entities`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-entities), [`PATCH /worlds/{shortId}/order`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-patch-worlds-shortid-order) and [revision restore](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-revisions-revisionid-restore). Three responses carry a fresh `ETag`: `GET /worlds/{shortId}`, a created record (`201`) and a restore (`200`). Use the newest one for the next write.

| Answer | Meaning |
| --- | --- |
| `428 revision_required` | `If-Match` was missing. |
| `400 invalid_revision` | `If-Match` is not a quoted revision. Send the `ETag` exactly as it came, quotes included. |
| `412 revision_conflict` | The world changed since that `ETag`. Read again, reconcile, retry. The guide: "Never retry a stale full replacement blindly." |

A `412` doesn't always mean someone edited the world. In one of our saves it came after a Studio or platform re-save that left the content byte-identical. We read the world again, confirmed nothing had changed, and saved with the new `ETag`. The full save loop is in [Building and saving a world](save-a-world.md) and [Saving and publishing safely](safe-saves.md).

## Keys and access

- **Header.** Send `Authorization: Bearer <key>` on every call except `GET /openapi.json` and `GET /agent-guide.md`. The contract's one security scheme is `creatorApiKey`, HTTP bearer, format `[redacted API key]<token>`.
- **Keys.** Creators make keys in Studio under Settings > API keys ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568); [Alpha, September 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545220185500418202)), and a key needs a name ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)).
- **When a key works.** The guide says only while it exists in that environment's key store, "has the required scope", belongs to an active account, and the account is a developer or has both Creator Studio and Creator API rollout access. The contract names no scopes: every operation lists `creatorApiKey` with an empty scope list. A missing header and a made-up key both answered `401 unauthenticated` ("is required" and "is invalid"). Which status a missing scope, a deleted key or a lost rollout returns is not documented, and we did not test it.
- **No `Origin` header.** "Browser-origin requests are rejected." The status is not documented. In our test, a `POST /validate` with an `Origin` header answered `403 browser_origin_forbidden` on all three branches.
- **Owner only.** World operations are owner-only, even for developers, and foreign worlds answer `404`. Keys "never inherit staff access to foreign drafts".
- **Past fix.** The alpha notes fixed wrong access-denied errors for eligible open-beta creators using keys ([Alpha, October 31](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1566135086330675313)).

Keys are secrets. Keep them out of files you share or commit.

## Request size and format

- The JSON request limit is 64 MiB (guide, "Mutation and failure rules"). The guide does not say which status a larger body gets. Our 65 MiB `POST /validate` answered `413 request_too_large` ("Request body exceeds 64 MiB") on all three branches.
- Send `Content-Type: application/json`; a `text/plain` body got `415` (see above).
- Uploaded files have their own limits (images 5 MiB, music 25 MiB, trailers 250 MB); see [Limits](limits.md#images-music-and-trailers).
- The alpha notes say world create and replace requests reject duplicate mod references and lists of more than 100 mods ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). We found no matching beta or prod note.

## A safe retry policy

This follows the guide's failure rules. It is not something Voyage publishes as one list.

1. **Read `error.code`, not just the status.** Keep the `requestId`.
2. **Never retry against another host.** Alpha and beta can upgrade a shared draft, and the guide forbids moving a change to another environment on your own.
3. **Wait and retry unchanged** (same body, same key): `429` after `Retry-After` (or the `RateLimit-Reset` time); `503 studio_unavailable` after `Retry-After`; `503 analytics_unavailable` after `Retry-After`. Retry `429 moderation_daily_limit` and a trailer daily-quota `429` once the limit resets. The guide gives no back-off schedule beyond `Retry-After`. If failures repeat after backing off, stop and report them with the `requestId`.
4. **Reconcile, then decide:** `503 request_status_unknown` and a `500` on a trailer completion. Read the current state first. The change may already be done.
5. **Wait on the same key:** `409 request_in_progress`. Recheck after `Retry-After`. Don't swap in a new key.
6. **Re-read and redo:** `412 revision_conflict` (new `ETag`, redo the change on the fresh copy); `409 world_changed` (read again and confirm the version pair with the creator).
7. **Stop and ask the creator:** `409 studio_version_mismatch`, `409 revision_version_mismatch` and `409 studio_version_upgrade_required` need the creator's choice of environment or their approval to upgrade. Also stop on `403` plan, pilot, analytics or eligibility errors.
8. **Fix the request, then send it with a new key:** `400`, `413`, `415`, `422` and `428`. For `422 studio_media_failed`, make a new upload as well.
9. **Check access:** `401` (key header) and `404` (wrong id or not your world).

## Branch differences

None for errors. The contract's error schema, shared responses, per-operation error descriptions and header parameters are identical on prod, beta and alpha. The agent guide's failure, rate-limit and idempotency text is identical too; its branch differences are about areas, ordering and playtests. Our test requests got the same answers on all three. Patch notes reached the branches on different dates, as linked above.

## Summary

- Errors are `{"error": {"code", "message", "details?"}, "requestId"}`. Act on `code`, and keep the `requestId` (also in `x-request-id`).
- A failed validation is a `200` with `valid: false`, not an HTTP error. Missing or bad JSON gets `400`, a non-JSON content type `415`, a body over 64 MiB `413`, an `Origin` header `403 browser_origin_forbidden`, and no key or a made-up key `401 unauthenticated`; the contract lists none of these for `/validate`.
- Responses carried `RateLimit-Limit: 480`, `RateLimit-Remaining` and `RateLimit-Reset` (seconds, about a one-minute window). Publishing, analytics, playtest starts, Video Creator reads and feedback reads share a separate costly-request limit of unpublished size.
- Use a unique `Idempotency-Key` for every side-effecting `POST` and world or trailer `DELETE`, at most 128 characters, and reuse it only for an exact retry. Clean failures release it; `request_in_progress` and `request_status_unknown` keep it for 24 hours.
- Writes need the latest `ETag` as `If-Match`: `428` if missing, `400` if unquoted, `412` if stale. A `412` can follow a Studio or platform re-save with no content change.
- Wait on `429` and `503 studio_unavailable`, reconcile on `request_status_unknown`, re-read on `412`, stop and ask on version mismatches, and never retry on another host.

**Read more:** [Building and saving a world through the Creator API](save-a-world.md), [Saving and publishing safely](safe-saves.md), [Limits](limits.md), [Images, uploads and approval](images-uploads.md), [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html), [Creator API reference](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html), [Troubleshooting](troubleshooting.md).
