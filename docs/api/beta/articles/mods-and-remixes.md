---
title: "Mods and remixes"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-10
evidence:
  - "OpenAPI contract for each branch: GET /worlds (type), POST /worlds (CreateWorld isMod, isUnremixable), EditableWorld, GET /mods, GET /mods/{shortId}/changes, GET /mods/{shortId}/consumer-count, POST /worlds/{shortId}/mod-impact, POST /worlds/{shortId}/duplicate, the Studio action coverage map, and the analytics schemas VoyageCreatorMod, VoyageCreatorModHost, CreatorRewardsScore, CreatorRewardsBreakdown, CreatorRewardsScoreSource and VoyageCreatorPlaytimeBreakdown, fetched 2026-12-08; identical on all three branches"
  - "Official agent guide for each branch, sections Endpoint families, Mod previews, Revision history and restore, and World deletion and trash, fetched 2026-12-08; same text on all three branches"
  - "Blank world snapshot for each branch: isMod false, isUnremixable false, mods [] at the top level and in initialGameState, 2026-12-08"
  - "POST /validate on the starter world, prod, beta and alpha, draft and publish stages, 2026-12-08: isMod true, isUnremixable true, a mods entry, a repeated mods entry and a list of 101 distinct entries all valid; a bare string in mods rejected with game-state.schema.invalid-value"
  - "A downloaded world's mods list held one { shortId, version } reference, the same in both places, 2026-12"
  - "A mod applied in Studio to a throwaway test world overwrote the world's matching entries, read back through the API, Nov 2026 (engine v37)"
  - "A mod with empty sections wiped those sections in worlds that adopted it, Nov 2026 (engine v37)"
  - "Removing a mod reference by draft PUT, and adding it back, Nov 2026 (engine v37)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 25, Sep 9, Sep 21, Sep 28, Oct 12, Oct 19, Oct 26, Nov 2, Nov 13, Nov 19, Dec 2 and Dec 5, 2026), Beta (Jun 12, Jun 18, Jul 7 and Jul 10, 2026), Alpha (Aug 27, Oct 10, Oct 12, Nov 11, Nov 18 and Dec 3, 2026)"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
summary: "A mod is a world flagged isMod that other worlds import by shortId and version; a remix is a copy of someone else's world that keeps a link to its source. What the API exposes for each, what applying a mod did in our tests, and how credit works."
---
A **mod** is a world with `isMod` set to `true`. Other worlds import it by listing it in their `mods`. A **remix** is a new world made from another creator's published world. It keeps a "Remixed from" link to the source. A **duplicate** is a copy of a world you own. None of these has a dedicated record type: a mod uses the same world document as any world.

## Making a mod

`POST /worlds` takes `isMod` (default `false`) next to `title`, `visibility` and the other world fields. The same flag is in the downloaded world (`EditableWorld`), so you can also change it with the normal download, edit and replace loop. The patch notes confirm that a published world can be switched to a mod and back. Since October 12, that no longer leaves an old Discover listing behind ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). `GET /worlds?type=mod` lists only your mods, and `type=world` lists only your worlds ([`GET /worlds`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds)).

The validator accepted the starter world with `isMod: true` at the draft and publish stages on prod, beta and alpha.

Things that differ for mods, according to the patch notes:

- Mods have their own set of 13 tags describing what the mod does. Mod-only Discover shows those tags instead of world genres ([Prod, September 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1547326052966080523)).
- Discover has a "Has Mods" filter for worlds ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)).
- Mod pages use the same tabs as world pages ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)), including an Updates tab ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)), and you can reply to comments on them ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)).
- Mods can be duplicated and deleted from the Studio starting screen ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).
- Trailers are not available for mods. Only the alpha notes say this ([Alpha, October 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1558614814987780200)). See [Trailers and gameplay videos](trailers-and-videos.md).

## Attaching a mod to a world

In Studio, mods live in the Content file tree ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). The Mods tab has a Browse mods button that opens Discover in a new tab. Before you add a mod, you can review everything it adds, changes or removes, which of your entries would change, and whether it would push your world over a size limit ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)).

In the world document, the imported mods are a list of references:

```json
"mods": [
  { "shortId": "AAAAAAAAAAAA", "version": 1 }
]
```

`AAAAAAAAAAAA` is a placeholder, not a real mod. In the blank world, `mods` is an empty list both at the top level and inside `initialGameState`, and a downloaded world we checked had the same reference in both places.

What the validator checks in `initialGameState.mods` (draft and publish stages, prod, beta and alpha, 2026-12-08):

| Test | Result |
| --- | --- |
| One `{ shortId, version }` entry | Valid |
| The same entry twice | Valid |
| 101 different entries | Valid |
| A bare string instead of an object | Invalid: `game-state.schema.invalid-value` at `$.mods[0]`, "Expecting { shortId: string, version: (number \| null) }" |

The validator checks only the shape. It did not check that the mod exists, and it did not reject a repeated entry or a list of 101 mods. The alpha notes say create and replace requests reject repeated mod references and lists of more than 100 mods ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)), so `POST /validate` passing does not mean a save will. We have not sent a create or replace request to check this, because this wiki only validates. Validation does not show what a mod does in play.

`version` is a mod's publication number. A world can stay on an older publication: we saw a world that kept version 1 of a mod after the mod published version 2. The schema also allows `null`, but no source explains what `null` means.

Rules about publishing with mods:

- A published world uses the published versions of its imported mods. Editing a mod's draft no longer changes worlds that were already published with it ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).
- Publishing a world or mod that uses a draft mod or a draft remix source fails with a message naming each one ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)).
- If a source world or one of its mods has been blocked, Studio explains why a remix can't be published. Blocked mods can be removed from the Mods tab ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).
- Combining worlds and mods made on different engine versions became more compatible ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). A revision download or restore can return `409 revision_version_mismatch` when an imported mod needs a newer Voyage version than the host supports (agent guide, Revision history and restore). See [Drafts, publishing and updating a live world](revisions-and-trash.md#engine-versions-and-older-environments).

## What a mod can change

A mod is a world document, so it is built from the same records and settings. The sources show these kinds of mods:

- **AI instructions and triggers.** We applied a mod that contained only AI instruction text and triggers to a throwaway test world. All of its entries landed.
- **Art direction.** Art direction from imported mods applies to portraits and other generated images ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)).
- **Name filters.** The beta notes mention "name-filter mods" and say worlds with them pass validation up to 150,000 characters ([Beta, June 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1517269517967823010)). See [Limits](limits.md).
- **Removals.** The alpha notes say published mod change lists show inherited files that the mod removes ([Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915)).

What we observed (Studio, engine v37, November 2026; not retested on v38):

- **A mod overwrites entries the world already has.** Studio's review dialog spoke of changing the world's existing entries. When we read the world back through the API, those entries matched the mod, not the world.
- **A mod with empty sections empties those sections in the adopting world.** A mod built by stripping a world down to a few triggers deleted a lot of content from every world that adopted it. The fix was to build the mod on a complete stock world and add only the new entries.
- **Removing a mod by draft PUT had side effects.** The PUT failed validation with an error on a story start. It passed only after that story start was removed and then added back in a second PUT. Removing and re-adding the mod also reset a region-map setting to its default and dropped a regional image-prompt setting. Check your settings after you change the `mods` list.

Some creators publish an empty mod whose only job is to credit them when other worlds include it. We have seen one such mod in use.

## Previewing a mod through the API

These endpoints read only. None of them applies a mod.

| Endpoint | What it returns |
| --- | --- |
| [`GET /mods`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-mods) | Owned, bookmarked, pending and remix-source mods. Optional `pendingModShortId` (up to 100) and `remixSourceShortId` query parameters, which the contract does not describe. This is the API side of Studio's mod list (Studio action coverage map). |
| [`GET /mods/{shortId}/changes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-mods-shortid-changes) | `data.sections` with files and `contentJson` for a mod or a remix source. Leave out `publishedVersion` for your own draft. Set it to read another creator's public publication. Another creator's draft is never readable, even with staff keys. |
| [`GET /mods/{shortId}/consumer-count`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-mods-shortid-consumer-count) | `data.consumerCount` for a mod you own, without naming the worlds that use it. |
| [`POST /worlds/{shortId}/mod-impact`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-mod-impact) | Body `{ "modShortId": "...", "publishedVersion": 1 }`. Returns `data.files` classified by impact and `data.limitIssues` against your saved draft. Leave out the version only for a mod you own. No `Idempotency-Key` is needed. |

The contract calls both mods and remix sources "patch changes". Both are read through the same changes endpoint. The API has no call that applies a mod. To change a world's mods through the API, edit the `mods` list and save the world as described in [Building and saving a world through the Creator API](save-a-world.md).

## Remixes

Patch notes describe a world's page showing Actions, Plays and Remixes ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). They also describe a "Remixed from" link back to the source world. It leads to the published version of the original ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). On alpha, the link shows the original's published title and stays hidden when the original is private or unavailable ([Alpha, November 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570236222742208573)).

What the notes say a remix keeps or changes:

- A remix keeps the source world's Image Prompts ([Beta, July 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1524068287045177515)).
- Remixing an over-limit world creates a draft. You must fix validation errors before publishing ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525247313079959623)).
- On alpha, a remix can keep its immediate source world included as a mod when you apply changes in Studio ([Alpha, August 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1542598775833493524)). Mods can also be managed on a remix of a remix ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)).
- Remixing an older world uses the newest compatible publication and its pinned mods ([Alpha, October 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1558614814987780200)).
- "Always Run NPC Intents" starts off in remixes. See [Narrator instructions and NPC intents](narrator-and-intents.md).

The Creator API has no remix call. The agent guide lists the world calls as list, create, download, replace and duplicate. The world document has no field that names a remix's source.

### Turning remixing off

The notes describe an "Allow Remixing" toggle: when remixing is off, other players don't see the remix action, and remix creation is blocked ([Beta, June 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1515051687105007646)). Studio's Publish workspace holds the remix settings ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). In the API, `POST /worlds` and the downloaded world have `isUnremixable` (default `false`). Its name matches the toggle, but the contract does not describe it, and we have not tested that one sets the other. The validator accepted `isUnremixable: true` on all three branches.

## Duplicates

[`POST /worlds/{shortId}/duplicate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-duplicate) copies a world you own. It needs an `Idempotency-Key`. A copy we made this way came out private and kept the source's record ids. Since December 5, existing errors carry over to the copy and still need fixing before it can be published ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). Duplicates also keep their Studio notes and agent guidance ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). For using a copy as a test world, see [Drafts, publishing and updating a live world](revisions-and-trash.md#test-copies).

## Credit

The creator score counts hours from three sources: your own worlds, remixes of them, and other creators' worlds that embed your mods (`CreatorRewardsScoreSource`).

| Field | Meaning (contract) |
| --- | --- |
| `remixHours`, `modHours` | Score hours from remixes and from mods, part of the total in `CreatorRewardsScore` |
| `remixPublicHours`, `remixPrivateHours`, `modPublicHours`, `modPrivateHours` | Public and private splits; `null` on older snapshots |
| `remixCreationHours`, `modCreationHours` | The character-creation share inside each, already counted |
| `deniedHours` | Mod and public-remix credit from denied content: inside the totals, left out of the grant split |
| `CreatorRewardsBreakdown` | Lists `worlds`, `remixes` and `mods`, each with `shortId`, `title` and `hours` |
| `privateRemixHours` | Per world, in the playtime breakdown |

For a mod, the dashboard ([`GET /worlds/{shortId}/analytics/dashboard`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid-analytics-dashboard)) returns a mod card (`VoyageCreatorMod`). It has:

- `hosts`: other creators' published worlds that use the mod, by name, with each one's score hours.
- `worldCount`: published worlds whose live version embeds the mod now. Private worlds are not counted.
- `privateWorldsHours`: hours from private worlds, combined so that none is named.
- `bookmarks`.

See [Reading your world's analytics](world-analytics.md) for the endpoints. Since December 2, unpublishing, deleting or replacing a mod or remixed world no longer loses a month of credit ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)).

## Branch differences

The contract, agent guide, blank-world fields and validator results above are the same on prod, beta and alpha. The differences are in the patch notes. This wiki's production log starts on August 12, 2026, so older features, such as the Allow Remixing toggle, appear only in the beta notes. These items appear only in the alpha notes so far:

- Limits on repeated mod references and on lists of more than 100 mods.
- Hiding the "Remixed from" link when the original is private.
- Remixes keeping their source as a mod.

Alpha, and beta since December 9, 2026 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), use document V39. We did not test mod references in that layout beyond the validator results above.

## Summary

- A mod is a world with `isMod: true`. Worlds import it through `mods`: `[{ "shortId": "...", "version": n }]`, which pins a publication.
- The validator checks only the shape of `mods`. It did not check that the mod exists, reject a repeated entry, or reject a list of 101 mods.
- A published world uses the published versions of its mods, and publishing fails while any mod or remix source is still a draft.
- In our v37 tests, applying a mod overwrote the world's matching entries, a mod with empty sections wiped them in adopting worlds, and removing a mod by PUT reset some settings.
- The API can preview a mod (`/mods/{shortId}/changes`, `mod-impact`) but cannot apply one or create a remix. Duplicate copies only worlds you own.
- `isUnremixable` matches the Allow Remixing toggle by name only (untested). Remixes keep a "Remixed from" link.
- Remixes of your worlds and worlds that embed your mods add to your creator score.

**Read more:** [Drafts, publishing and updating a live world](revisions-and-trash.md), [Building and saving a world through the Creator API](save-a-world.md), [Before you publish: a checklist](publish-checklist.md), [Reading your world's analytics](world-analytics.md), [Limits](limits.md), [Production API](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-mods).
