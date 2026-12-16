---
title: "Saving and publishing safely through the API"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Daily refresh and POST /validate, 2026-12-15: production's and beta's blank worlds are v39 compatibility revision 9 and alpha's is revision 11, and production's agent guide and OpenAPI contract match beta's; the starter world validated at draft and publish on prod, beta and alpha with 0 errors and 0 warnings (6 runs); nothing was saved"
  - "Maintainer report from a world builder on beta, Dec 2026: lore records saved without the empty WorldLore component validated but were not stored"
  - "A publish from an old-layout backup that validated with warnings only but stored four collections empty, Nov 2026"
  - "Server-side migrations of drafts between compatibility revisions observed on GET, Nov-Dec 2026"
  - "Blank worlds created on all three branches on 2026-12-08: production v38 rev 7, beta v38 (pending upgrade to rev 7), alpha v39 (pending upgrade to rev 2)"
  - "Official agent guide for each branch, sections Revision history and restore, Older worlds and World deletion and trash, fetched 2026-12-08"
  - "OpenAPI contract for each branch: revisions, DELETE /worlds/{shortId}, GET /worlds?deleted=true and POST /worlds/{shortId}/restore, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Oct 27, Nov 9, Nov 13, Nov 17, Dec 2 and Dec 5, 2026), Beta (Nov 20, 2026), Alpha (Oct 28 and Nov 18, 2026)"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 10, 2026), Studio applies updates by each draft's saved version and revision"
  - "Refresh of 2026-12-11 (UTC), after the Alpha December 10, 2026 notes: alpha's blank world is version 39, compatibility revision 4 (was 3), like beta; the agent guide did not change; the v39 starter world validated on alpha at draft and publish with 0 errors and 0 warnings; feature examples, link probes and trigger probes gave the same results as at revision 3"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), world files use the version 39 layout"
  - "Daily refresh, 2026-12-16 UTC: alpha's blank world is v39 compatibility revision 14 (revision 11 the day before); prod and beta stayed at revision 9"
summary: "Saving and publishing a Voyage world through the API takes a few extra checks to keep your data intact."
---
Saving and publishing a Voyage world through the API takes a few extra checks to keep your data intact. Validation passing does not prove that a save kept your content, and drafts can change on the server without an edit from you. Following the steps below helps you catch missing data, avoid branch upgrades you cannot undo, and prevent publish failures.

## Count collections before and after a save

Validation passing is not proof that a save kept your data. A world built from an older-layout backup validated with warnings only, yet the save stored its quests, quest triggers, arcs, and narrative events empty. The published world had none of them.

> **Warning**
> A save can validate with warnings only and still store major collections as empty. Never rely on validation alone before you publish.

Before any save or publish, count the main collections in your file. After the save, take a fresh download and count those same collections again. Stop if any collection is empty or smaller than before.

Check these main collections:

- Quests
- Quest triggers
- [Narrative events](narrative-events.md)
- NPCs
- Locations
- Triggers
- World lore: a world builder reported that a beta save of lore entries without the empty `"WorldLore": {}` component validated but stored no lore ([World lore](factions-and-lore.md#world-lore))

Count only a complete download. During production's switch to v39 on December 15, 2026, one download of a world came back without its place components; see [Check that a download is complete](save-a-world.md#check-that-a-download-is-complete).

Compare the records you authored. The server may regenerate some records itself, for example generated quest-progress triggers (see [Quests and story arcs](quests-and-arcs.md#questtrigger)). Comparing the records you authored keeps those server-regenerated records from skewing your check.

## Account for server-side draft migrations

Drafts can migrate on the server without any edit from you. For example, a compatibility revision bump can rewrite fields such as image links. On alpha, Studio uses each draft's saved version and revision to decide which updates to apply, and some version 39 drafts saved at revision 2 or 3 may still contain older-format records ([Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897)).

If you use a "the live draft changed" check, normalize those server-side rewrites before the check stops you.

## Work on one branch per world

Work on one branch per world. A draft saved through alpha or beta can be upgraded beyond what production supports, and publishing on production does not downgrade it.

Branches do not always run the same version. A blank world on each branch had the following version:

| Branch | 2026-12-08 (blank worlds we created) | 2026-12-15 (daily refresh) |
| --- | --- | --- |
| production | v38, compatibility revision 7 | v39, compatibility revision 9 |
| beta | v38 | v39, compatibility revision 9 |
| alpha | v39 | v39, compatibility revision 11 |

Beta's blank world became v39 on December 9, 2026: compatibility revision 3 at first and revision 4 by our later December 10 refresh ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)). Alpha's reached revision 4 in our refresh of December 11 (UTC), after the [Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897) update. Production moved to v39 on December 15, 2026, at the same revision as beta, and its agent guide and OpenAPI contract now match beta's. Production's release post of that day announced the layout and says existing worlds and saves convert automatically ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). That day alpha was two compatibility revisions ahead, and only alpha wanted `NPCType` and `StoryStart` names in `Name` and `Description` ([Record names live in Name and Description](save-a-world.md#record-names-live-in-name-and-description)). On December 16, 2026 (UTC) alpha moved to revision 14 and also wanted `GameMode` and `Quest` names there.

Keep each world on its own branch so a save through alpha or beta does not upgrade your draft past what production supports.

## Check publish behavior and trigger limits

Publish only when you mean to. A publish response always shows `visibility: private`, which is normal.

Also check trigger length before you publish. Triggers have a 10,000-character limit that the validator checks at publish. Long packed data in one trigger can pass draft validation and fail at publish.

## Go back to an earlier draft

Voyage keeps saved drafts as immutable revisions. The official agent guide ("Revision history and restore") describes three calls:

| Call | What it does |
| --- | --- |
| [`GET /worlds/{shortId}/revisions`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid-revisions) | Lists saved draft revisions, oldest first. |
| [`GET /worlds/{shortId}/revisions/{revisionId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid-revisions-revisionid) | Downloads one revision in the current schema. It holds `shortId` and `initialGameState` only, not the world's metadata from that time. |
| [`POST /worlds/{shortId}/revisions/{revisionId}/restore`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-revisions-revisionid-restore) | Restores it. Read the current world first and send its `ETag` as `If-Match`, plus an `Idempotency-Key`. |

A restore only moves forward: it saves the old content as a new head revision. It does not delete the revision you picked or the state you had before the restore, and it keeps the world's current metadata.

History is shared across environments. A revision saved through alpha or beta may need a newer Voyage version than the host you call. Downloading or restoring it then returns `409 revision_version_mismatch` before anything changes (see [API errors](api-errors.md#status-codes)). Tell the creator and let them choose a compatible environment; do not switch hosts on your own. A save can also be missing from the list if its history copy failed, even though the save itself succeeded, so keep your own downloads as checkpoints too.

## Trash and restoring a deleted world

`DELETE /worlds/{shortId}` with an `Idempotency-Key` moves an owned world or mod to the trash. It saves pending Studio edits first and closes the live room. `GET /worlds?deleted=true` lists what is in the trash, and `POST /worlds/{shortId}/restore` with a new key brings a world back. This is separate from restoring a revision. The API has no permanent delete (agent guide, "World deletion and trash").

The patch notes say worlds and mods left in the trash for 30 days are deleted for good, except ones still used by saves or other creations, or that were ever published ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). The API trash calls reached production on December 2 ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)), beta on November 20 ([Beta, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1573448006185910493)) and alpha on November 18 ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). Since December 5, Trash has its own page in the app ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).

## Updating a published world

The patch notes describe how an update reaches games that players already have; we have not tested these ourselves. What we did test (existing saves kept the triggers they started with) and a safe order for updating are in [Drafts, publishing and updating a live world](revisions-and-trash.md#a-safe-order-for-updating-a-live-world).

- Skills, resources, locations and areas you rename show their new names in the game and keep their progress and mechanics ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)).
- A world update no longer changes the resources in adventures already in progress, including the ones behind health bars ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).
- Characters created after an update get the updated traits, abilities, skills, items and voices ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). For characters made before the update, the notes cover only voices and resources: characters that already have a voice in existing saves keep it ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)), and existing characters' saved resources stay unchanged ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)). No note says whether they pick up changed traits, abilities, skills or items.

## Summary

- Count quests, quest triggers, narrative events, NPCs, locations, and triggers in your file and in a fresh, complete download after saving, and stop if any is empty or smaller than before.
- Compare the records you authored, because the server may regenerate some records itself, such as generated quest-progress triggers.
- Normalize server-side rewrites from compatibility revision bumps (such as image links) before a "the live draft changed" check stops you.
- Work on one branch per world, because a draft saved through alpha or beta can be upgraded beyond what production supports, and publishing on production does not downgrade it. All three branches are v39 since December 15, 2026, but alpha was two compatibility revisions ahead that day.
- Publish only when you mean to, expect `visibility: private` in the publish response, and keep triggers within the 10,000-character limit checked at publish.
- Go back with the revision calls: list, download, then restore with a fresh `If-Match`. Restores move forward and keep current metadata; `409 revision_version_mismatch` means the revision needs a newer environment.
- `DELETE /worlds/{shortId}` moves a world to the trash; list it with `GET /worlds?deleted=true` and bring it back with `POST /worlds/{shortId}/restore`. Unused, never-published worlds are deleted for good after 30 days in the trash.
- Renames keep players' progress, updates no longer change resources in running adventures, and new characters get the updated traits.

**Read more:** [Drafts, publishing and updating a live world](revisions-and-trash.md), [Building and saving a world through the Creator API](save-a-world.md), [API errors, retries and access](api-errors.md), [Working with the v38 entity format](v38-entities.md), [Before you publish: a checklist](publish-checklist.md), [Quests and story arcs](quests-and-arcs.md), [Narrative events](narrative-events.md).
