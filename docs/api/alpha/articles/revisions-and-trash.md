---
title: "Drafts, publishing and updating a live world"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "List of the fields Auto-update world settings syncs into a save on load, received 2026-12-12 (unofficial: not in the official docs or patch notes; untested)"
  - "OpenAPI contract for each branch: GET and PUT /worlds/{shortId}, POST /worlds (visibility), the revision paths, POST /worlds/{shortId}/version-upgrade, POST /worlds/{shortId}/duplicate, publish, unpublish, GET /worlds/{shortId}/analytics (publishes), the Studio action coverage map and the shared error responses, fetched 2026-12-08; identical on all three branches except the initialGameState layout text"
  - "Official agent guide for each branch, sections Environment compatibility, Safe world edit loop, Revision history and restore, Older worlds, Direct music upload flow, World deletion and trash and Mutation and failure rules, fetched 2026-12-08"
  - "Blank world snapshot for each branch: visibility private, 2026-12-08"
  - "Old saves kept the triggers they were created with while changed triggers reached only new games, observed in live play, Oct 2026"
  - "A restore through the alpha host saved the draft at alpha's version and beta then refused the world with 409 studio_version_mismatch, Oct 2026"
  - "A PUT returned 412 revision_conflict after a Studio re-save that left the content byte-identical, Oct 2026"
  - "Publish responses showed visibility private while the world stayed public, Nov 2026"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Sep 28, Oct 12, Oct 19, Oct 23, Oct 27, Nov 9, Nov 13, Nov 17, Dec 2 and Dec 5, 2026), Beta (Apr 24, Apr 28, May 13, May 21 and Jun 4, 2026), Alpha (Sep 23, Oct 19, Oct 28, Oct 31, Nov 30, Dec 1 and Dec 3, 2026)"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "Daily refresh, 2026-12-15: production's blank world, agent guide and OpenAPI contract read as v39 revision 9, matching beta's (alpha's blank world was revision 11)"
  - "Live probe on a production singleplayer test game, 2026-12-15 (Voyage 2.67.3 State Editor): pasted JSON was refused with \"Fix invalid values before saving\" / \"IDs cannot be edited. Use the named dropdown in Form to change a reference.\" when it added an NPC type, a trigger definition or a runtime trigger, deleted an NPC type, changed an NPC's faction, changed a condition's npc, inserted a condition before a reference condition or removed one, and for a whole save (and its sections one at a time) that added records and changed a resource reference; accepted were a description edit, appended conditions, Trigger Writable edits, and a whole save with text and loader-table changes only, which saved, survived a reload and played two more turns"
  - "The State Editor's ID check in the production web app, read 2026-12-15: locked collection and party-map keys, reference fields, triggerWritable exempt"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), State Editor reorganized like Studio, Areas created from the State Editor's Areas page"
summary: "How a world's draft and published version relate, what publishing, visibility, unpublishing, restores and deletes mean for players, and a safe order of steps for updating a live world."
---
Every Voyage world has one live draft that Studio and the Creator API edit, and, once you publish, a published version that players get. This page covers how the two relate: publishing, visibility, unpublishing, what restores and deletes mean for a published world, test copies, what an update does to saves players already have, and a safe order for updating a live world. The save mechanics, the revision calls and the trash calls are in [Building and saving a world](save-a-world.md) and [Saving and publishing safely](safe-saves.md).

## Draft and published version

The Creator API's world calls edit the draft. [`GET /worlds/{shortId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid) downloads "the live Creator Studio draft" with its revision `ETag`, and [`PUT /worlds/{shortId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-put-worlds-shortid) replaces it. The published version changes when you call [`POST /worlds/{shortId}/publish`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-publish); until then, the notes say, unpublished edits stay private. The agent guide says to publish only when the creator explicitly asks ("Safe world edit loop").

The patch notes describe who sees which version:

| Who | Sees | Source |
| --- | --- | --- |
| Players opening a shared link | The published world; unpublished edits stay private | [Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870) |
| Other players on Discover and your profile | The published version, not the draft | [Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219) |
| You, on your own profile cards | The draft: playing from those cards uses the draft version | [Beta, May 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1504211243676733490) |
| A multiplayer host, before anyone else joins | Either: the host can switch the lobby between draft and published | [Beta, April 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1498781051537850528) |

Imported [mods](mods-and-remixes.md#attaching-a-mod-to-a-world) follow the same split. A published world uses the published versions of its imported mods, so editing a mod's draft no longer changes worlds already published with it ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). Publishing a world that uses a draft mod or draft remix source fails with a message naming each one ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)).

What the publish call can return, from the contract:

| Status | Meaning |
| --- | --- |
| `200` | World published. |
| `400` | Invalid world, or the refreshed moderation rating is not publishable. |
| `409` | `studio_version_mismatch`: the world was saved with a newer Voyage version than this host. Not retryable. |
| `429` | Request rate limit or daily moderation limit reached; no publication occurred. |
| `503` | `studio_unavailable` (clean, retry after `Retry-After`) or `request_status_unknown` (the publish may have happened; check before retrying). |

Every publish needs an `Idempotency-Key` header. Reuse a key only for an exact retry of the same request ("Mutation and failure rules"). Studio warns before publishing if the world uses a newer Voyage version than the live game ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)).

[`GET /worlds/{shortId}/analytics`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid-analytics) returns your publish history as `publishes`, oldest first, each with a `version` number and `publishedAt`. See [Reading your world's analytics](world-analytics.md#did-an-update-help) for comparing days before and after a publish.

## Visibility: private, unlisted and public

In the API, `visibility` is a world field next to `title` and `tags`, and it accepts only two values:

| Value | Where it appears |
| --- | --- |
| `private` | Default for `POST /worlds`; the blank world on every branch has it. |
| `unlisted` | Allowed in `POST /worlds` and `PUT /worlds/{shortId}`. |

There is no `public` value. A world reaches players through the publish call, not through this field. In our tests a publish response showed `visibility: private` while the world stayed public, so do not read that response as a failure (see [Saving and publishing safely](safe-saves.md#check-publish-behavior-and-trigger-limits)). We have not tested what changing `visibility` through `PUT` does to a published world.

In Studio, the notes say changing visibility asks you to confirm first, and Unlisted worlds and mods keep a link you can copy at any time ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). Draft worlds can't be switched to Public by accident; they still work in friends-only multiplayer ([Beta, April 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1497374721711276092)).

## Unpublishing

[`POST /worlds/{shortId}/unpublish`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-unpublish) takes an `Idempotency-Key` and no body. The contract maps Studio's unpublish action to it. The notes add:

- Creators no longer lose a month of mod or remix credit after unpublishing, deleting or replacing a mod or remixed world ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)).
- On alpha, players can no longer load old published copies of worlds that are unpublished or blocked ([Alpha, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1561894540066168963)), and a publish or unpublish request that timed out can be retried, with Studio keeping your latest choice ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)).

No note covers players' saves after an ordinary unpublish, and we have not tested it. Two alpha notes come close: when a full account ban unpublishes public and unlisted creations, other players' saves are preserved ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)), and creators can find and resume saves of their own unpublished private world from its Details page ([Alpha, October 31](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1566135086330675313)).

## Revisions and publishing

Each save of the draft is kept as an immutable revision. The revision calls, the forward-only restore and `409 revision_version_mismatch` are covered in [Go back to an earlier draft](safe-saves.md#go-back-to-an-earlier-draft). What matters for a published world:

- **Revisions record the draft, not publishes.** The list of publishes is in analytics (above).
- **A restore changes the draft only.** The notes say unpublished edits stay private ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)), so publish again if players should get the restored content.
- **A revision download uses the host's current layout.** Downloads come "in the current GameState schema" (contract), which on all three branches is now the v39 place layout (alpha and beta since December 9, [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); production since December 15, 2026).
- **Music stays recoverable.** Music referenced by saved Studio revisions stays available for recovery (agent guide, "Direct music upload flow").

> **Warning**
> A restore is a save like any other, and it goes through the host you call. In our test in October 2026, a restore through the alpha host saved the draft at alpha's version; beta then refused the world with `409 studio_version_mismatch`, and there was no way to downgrade it. Restore through the host your players use.

In Studio, if a draft is too new for your version, you can recover an earlier copy as a separate private world ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). When a world or save was made with a newer version, Studio offers to open it where it is supported, make a compatible copy, or download your data ([Prod, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1563268275587121212)).

## Deleting a published world

The trash calls and the 30-day window are covered in [Trash and restoring a deleted world](safe-saves.md#trash-and-restoring-a-deleted-world). For a world players already have, the notes add:

- Deleting a world does not delete players' saves tied to it. A world with remaining saves stays in the trash with a warning instead of being removed ([Beta, May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221)).
- A world that was ever published is kept rather than deleted for good after 30 days ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)).
- In the app, Empty Trash deletes only the items shown, names them in its confirmation, and explains why any worlds were kept ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). The API has no permanent delete (agent guide, "World deletion and trash").

The agent guide says the delete call closes the world's live room. On alpha, old game links to a deleted world show "Room not found" to new participants, while existing participants can still rejoin ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). We have not tested either in play, or whether players can start new games from their saves while the world sits in the trash. To take a world down without deleting it, unpublish it (above).

## Test copies

[`POST /worlds/{shortId}/duplicate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-duplicate) copies an owned world. It needs an `Idempotency-Key`, takes no body, and can return `409 studio_version_mismatch` or `503` like the other world changes (contract). A copy is the place to try an update before it touches the world players have:

- Records added by an upload get a different generated id in each copy, so a script that names one works in only one of them. See [Working with the v38 entity format](v38-entities.md#how-record-ids-are-assigned).
- On alpha, you can duplicate a world you own that still loads even if it doesn't meet today's Studio rules or draft size limits; fix any issues before publishing ([Alpha, December 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577474746293952684)).
- Players can save a copy of their own game from Settings > Game and keep playing ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). That copies a save, not the world.
- Duplicating is not remixing. The API cannot create a remix, and a duplicate copies only worlds you own; see [Mods and remixes](mods-and-remixes.md#duplicates).

## What an update does to existing saves

What we observed in live play (October 2026, engine v37): existing saves kept the triggers they were created with, and changed triggers reached only games started after the update. An old save is therefore a fair test only for parts of the world you did not change. Test an update in a new game.

The patch notes add the following. We have not tested these ourselves.

- Renames keep progress, a world update no longer changes resources in adventures already in progress, and characters created after an update get the updated traits, abilities, skills, items and voices. These three are covered with their sources in [Updating a published world](safe-saves.md#updating-a-published-world).
- Characters that already have a voice in existing saves keep it ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).
- Studio's warning about premade characters above the Max Starting Attribute does not change published worlds or existing games ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).
- Some platform improvements reach a world only when you republish it, such as advance preparation of named NPC portraits for visual novel mode ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)) and, on alpha, the order of trait categories, game modes and story starts ([Alpha, September 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1552452221453737997)).

### Auto-update world settings

A save carries its own copy of the world. A player setting, **Auto-update world settings**, is on by default and copies part of the current world into the save each time the save is loaded. This list of what it copies is unofficial: it is not in the official docs or patch notes yet, and we have not tested it.

Top-level game state fields it syncs (18):

- `aiInstructions`
- `narratorStyle`
- `storySettings`
- `encounterElements`
- `tipSettings`
- `otherSettings`
- `progressionSettings`
- `nameFilterSettings`
- `authorSeeds`
- `skillSettings`
- `attributeSettings`
- `combatSettings`
- `resourceSettings`
- `locationSettings`
- `itemSettings`
- `death`
- `characterCreationSettings`
- `premadeCharacters`

World details it syncs from `gameConfig`:

- `worldTitle`
- `worldDescription`
- `worldImage`
- `worldContentRating`
- `worldUpdatedAt`
- `worldPublishedVersion`, bumped to the new version on a full sync

What this means for an update, read from the list:

- Settings changes reach games already in progress: AI instructions, narrator style, story settings, the combat, skill, attribute, resource, location and item settings, death settings, character creation settings and premade characters. Players who turned the setting off keep the old values.
- World records are not on the list: NPCs, places, items, quests, events and triggers stay as the save has them. That matches what we observed above (existing saves kept their triggers). Test record changes in a new game.
- The names are the older top-level section names. On a v38 or v39 world some of these live elsewhere (premade characters, for example, are records in the `entities` table); we have not checked how the sync maps them.

### The State Editor locks IDs

Production's December 15, 2026 release (2.67.3) rebuilt the in-game State Editor to look and work like Studio ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). We probed it live the same day on a singleplayer test game on production, by pasting JSON into the editor and opening Review changes. Unless a step below says it was saved, each change was discarded after Review.

The editor's footer says "IDs are locked. Change references in Form." When pasted JSON breaks that rule, the editor shows "Fix invalid values before saving" and "IDs cannot be edited. Use the named dropdown in Form to change a reference."

**Refused** (pasted as JSON):

- Adding or removing a record: adding an NPC type, a trigger definition or a runtime trigger, and deleting an NPC type.
- Changing a reference: setting an NPC's faction to another existing faction, and changing a condition's `npc` from `anySceneNPC` to a named NPC.
- Inserting a condition before a reference condition, or removing a reference condition. Arrays are compared by position, so a reference condition that moves counts as a changed reference.
- A whole save that added an NPC, a trigger definition and its runtime trigger, and changed the resource a trigger names. It was refused in All sections, and its changed sections were refused one at a time too.

**Accepted:**

- Text edits, such as an NPC type's description (Review showed "1 change across 1 section").
- A condition appended at the end of a trigger's conditions, such as an `npc-in-scene` condition that names an existing NPC, or a `read-number` condition.
- Loader tables in Mechanics › Advanced › Trigger Writable: one table value changed and one table removed passed Review.
- A whole save whose only changes were text and Trigger Writable tables. Review showed "28 changes across 1 section", Save changes was accepted, the change was still there after a page reload, and two more turns played normally.

**What the check covers.** We also read the editor's check in production's web app code the same day. Beyond the cases above, it is not probed one by one:

- the keys of every entity collection (for example `npcs`, `triggerDefinitions`, `npcTypes`, `traits`, `abilities` and `itemTypes`) and of each party's `triggers`, `quests`, `questTriggers`, `narrativeEvents`, `arcs` and `objectives` maps;
- reference values: id fields (`id`, fields ending in `Id` or `Ids`, and `uuid`), fields such as an NPC's `type` and `faction`, trait lists, and the references inside trigger conditions and effects (NPC, location, area, region, resource, skill, attribute, item, `questId`, `eventId`, and the `value` of typed conditions such as `party-location` or `npc-type`);
- `triggerWritable` is exempt.

**Where things are in the 2.67.3 editor:**

- Every top-level collection is one file in the tree, for example Characters › NPCs › World NPCs for `npcs` and Mechanics › Advanced › Trigger Definitions for `triggerDefinitions`.
- The old `parties` state is split into Party State, Story › Quests, Story › Narrative Events, and Mechanics › Advanced › Triggers, Trigger Writable and Quest Triggers.
- The { } button switches a file to JSON.
- "Download whole game state JSON" exports the whole save.

**What this means for creators and players:**

- New records can't be pasted into a running game. Add them in the State Editor's Form view, add them in Studio so they reach new games, or start a new game. Per the notes, hosts can create an Area from the State Editor's Areas page ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).
- To change a reference in a running game, use the named dropdown in Form, as the message says.
- A tool that patches saves must keep every key and every reference value as the save has them. Text, scripts, appended conditions and loader tables can change; leave new records and changed references for a new game.

**Not probed:**

- Pasting into each file of the tree on its own, apart from Trigger Writable and the whole save in All sections.
- Whether Form view can add every record type.
- Beta: its December 11 notes describe the same rebuilt editor ([Beta, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1581102741907050588)), but we probed production only.

### Engine versions and older environments

Upgrading a world's engine version is a separate step from publishing. The contract says confirming [`POST /worlds/{shortId}/version-upgrade`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-version-upgrade) saves the world at the newer version, after which older environments may no longer play it once it is published. Production upgrades older worlds automatically when they open. See [Building and saving a world](save-a-world.md#read-and-check-the-version-first).

The notes describe how players are handled across versions:

- A player whose save needs a newer version of Voyage is offered a compatible environment (Beta or Alpha) to keep playing it ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)).
- Worlds updated in a newer version can be played and remixed in older environments using the newest compatible version ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)).
- On alpha, Discovery hides worlds whose published versions need a newer environment, while content with an older compatible publication stays discoverable ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)). Alpha's Studio also shows whether a world works in Alpha, Beta and Production, and says when an environment can still use the previous published version ([Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915)).

## A safe order for updating a live world

1. **Pick the host.** Use the branch your players use, usually production, and keep every call for this world on that host. See [Building and saving a world](save-a-world.md#branch-hosts).
2. **Read and checkpoint.** `GET /worlds/{shortId}`, keep the download and its `ETag`, and note `data.savedVersion` and any `data.pendingVersionUpgrade`. Upgrade only on purpose.
3. **Note where you are in history.** `GET /worlds/{shortId}/revisions` and note the newest revision. Your own download in step 2 is the backup that never goes missing.
4. **Build on a copy.** Make and test the change on a duplicate (see Test copies above), with no script naming a generated id.
5. **Test in a new game.** Existing saves keep the triggers they started with (above). [Studio AI Playtests](ai-playtests.md) play a frozen copy of the draft.
6. **Validate.** `POST /validate` at `draft`, then at `publish`, and read the warnings. Work through [Before you publish](publish-checklist.md).
7. **Save the real draft.** Read it again for a fresh `ETag`, then `PUT` with `If-Match`. On `412 revision_conflict`, read again and redo the change; in our tests a Studio re-save caused a `412` even when the content was byte-identical.
8. **Read back and count.** Download again and compare collection counts with your file. See [Saving and publishing safely](safe-saves.md#count-collections-before-and-after-a-save).
9. **Publish.** `POST /worlds/{shortId}/publish` with a new `Idempotency-Key`, only when the creator says go. On `request_status_unknown`, check the world's state before retrying, and retry only with the same key.
10. **Watch and roll back if needed.** Read feedback and compare analytics around the publish day. To roll back, restore the revision you noted in step 3 through the same host, read it back and count again, then publish. Be careful sending an old download back with `PUT` instead: a backup in an older layout once validated with warnings only and stored whole collections empty (see [Saving and publishing safely](safe-saves.md#count-collections-before-and-after-a-save)).

## Branch differences

- The endpoints on this page, their parameters and responses, and the agent guide's revision, trash and older-world sections are identical on production, beta and alpha (contracts fetched 2026-12-08). The document layout used to differ: since December 15, 2026 a download through any of the three hosts, including a revision download, uses the v39 place layout, at compatibility revision 9 on production and beta and 11 on alpha.
- Blocking old published copies of unpublished worlds, retrying a timed-out publish, duplicating a world that fails today's rules, the per-environment compatibility view and Discovery hiding incompatible worlds are in the alpha notes only so far.

## Summary

- The API edits the draft only; players get changes when you publish, and unpublished edits stay private.
- `visibility` accepts `private` or `unlisted`; there is no `public` value, and a publish response showing `private` is normal.
- Unpublish is the API's take-down call. Outside an account ban, what it does to players' existing saves is undocumented and untested.
- Revisions record the draft. A restore changes only the draft, on the host you call (a restore through alpha upgraded a world beyond beta in our test); publish again to ship it.
- Deleting a published world keeps players' saves, and a world that was ever published is not purged after 30 days.
- Try updates on a duplicate, and test them in a new game: existing saves kept the triggers they started with in our tests. An engine upgrade can stop older environments from playing the published world.
- Since production 2.67.3 the State Editor locks IDs: pasted JSON can't add or remove records or change references. New records reach a running game only through Form view, or come with a new game.
- Update in this order: one host, checkpoint, note the revision, build on a copy, test, validate, save, count, publish, watch.

**Read more:** [Saving and publishing safely through the API](safe-saves.md), [Building and saving a world through the Creator API](save-a-world.md), [Before you publish: a checklist](publish-checklist.md), [Working with the v38 entity format](v38-entities.md), [Reading your world's analytics](world-analytics.md), [Studio AI Playtests](ai-playtests.md).
