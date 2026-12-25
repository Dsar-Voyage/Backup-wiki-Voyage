---
title: "Building and saving a world through the Creator API"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-25
evidence:
  - "Latitude's agent guide for each branch, fetched 2026-12-08 (sections on world editing, conditional saves and ordering)"
  - "Official agent guide for each branch, sections Discover the contract, Playtests and Mutation and failure rules (keys, owner-only access, 409 studio_version_mismatch), fetched 2026-12-08"
  - "Missing arcId link in a quest drew no diagnostic, recorded in Quests and story arcs, 2026-12-08"
  - "Starter worlds sent to POST /validate on prod, beta and alpha at the draft and publish stages, 2026-12-08"
  - "Each id field in the starter worlds pointed at a missing id and the validator's answer recorded, 2026-12-08"
  - "A trait added by PUT to two copies of the same world got a different generated id in each, and a script that named it did nothing, 2026-12-05"
  - "A test world read through the alpha host came back in the v39 layout and was still v38 when read through production afterwards, 2026-12-08"
  - "Official alpha agent guide after compatibility revision 3 (parents on Region.parentRealm, Location.parentRegion and Area.parentLocation; Transform server-managed; createWorldEntity with data and components), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: every place needs Place; a new location with Transform.position fails with spatial-edit; a Transform on another entity is refused before validation; leaving Transform out validates"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 9, 2026)"
  - "Official OpenAPI contract, 428 revision_required for a missing If-Match, as recorded in API errors, retries and access, 2026-12-08"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "POST /validate on beta and alpha, draft and publish, 2026-12-10: the starter world with any entry in mods, even an id that does not exist, validated a new Location with Transform.position, a Location far outside its region (warnings only), two regions in one cell and an Area with CircleCollider2D, all game-state.invariant.spatial-edit errors without it; a faction with a Transform was still refused before validation"
  - "Daily refresh and POST /validate, 2026-12-15: production's blank world is v39 revision 9 and its agent guide and OpenAPI contract match beta's; the starter world validated at draft and publish on prod, beta and alpha only with lore, voice and trait-category names and text in Name and Description (otherwise \"WorldLore requires Description.\", \"WorldVoice requires Name.\", \"TraitCategory requires Name.\", game-state.entity.invariant, plus game-state.schema.unknown-field warnings for the old fields); alpha (revision 11) also required Name and Description on NPCType and StoryStart, with DamageAffinities and StartingItems components; Beta patch notes of December 14, 2026 (2.67.0)"
  - "GET /worlds/{shortId} on production, 2026-12-15: a test world read twice about a minute apart came back once complete and once without Place, Transform, CircleCollider2D, PlacePaths, FactionPresence, NPCLevelRange and WorldLore; the sparse copy failed POST /validate (Region requires Place), the complete one passed 0/0. A later run of 12 reads of two test worlds about 30 seconds apart was complete every time and validated 0/0"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), world files use the version 39 layout"
  - "Official alpha agent guide and OpenAPI description, fetched 2026-12-16 UTC, alpha blank world at v39 compatibility revision 14 (revision 11 the day before): the components list adds GameMode (required Name, Description), Quest (required Name) and Arc (optional Name), and the game modes section puts a mode's display name in components.Name.name and its summary in components.Description.text"
  - "Daily refresh and POST /validate, 2026-12-16 UTC: alpha's blank world moved to v39 compatibility revision 14; the alpha starter world validated at draft and publish with 0 errors and 0 warnings only with GameMode name and description in Name and Description and the quest name in Name (otherwise \"GameMode requires Name.\", \"GameMode requires Description.\", \"Quest requires Name.\", plus unknown-field warnings); prod and beta stayed at revision 9 and their starter worlds were unchanged"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, 2026-12-25 UTC, nothing saved, at draft (the main records also at publish), prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32): starter trigger, trait, ability, story start, NPC type and game mode in the old layout and with no Name"
summary: "The Creator API lets you create, edit, validate, and save Voyage worlds."
---
The Creator API lets you create, edit, validate, and save Voyage worlds. Following its host, `ETag`, and validation rules helps you avoid errors and accidental upgrades.

## Access

Every request except the two documentation endpoints (`openapi.json` and `agent-guide.md`) needs a player API key in the `Authorization: Bearer <key>` header. Keys start with an identifiable prefix, so a leaked key is easy to spot; the official agent guide shows the format. Do not send an `Origin` header: requests that come from a browser origin are rejected, because this is a server-to-server API. A key works only while it exists, has the required scope, and belongs to an active account that has Creator Studio and Creator API rollout access (or is a developer account). World operations are owner-only, even for developers. For hosted playtests, the guide adds that non-owners get 404 and accounts outside the playtest pilot get 403 (see [Studio AI Playtests](ai-playtests.md)).

## Before you start: a key and a world

Step 0 of every build. The official sources say:

- **A key.** The official guide and OpenAPI do not say where keys are made. Voyage's patch notes say creators make them in Studio under Settings > API keys ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). Keep the key in a file or a secret store, never in a chat or a repository.
- **Prove the key without a world.** `GET /worlds` lists the worlds your key's account owns. A `200` proves the key works.
- **A world.** Use one you made in Voyage Studio (its shortId is the code in its link), or create one with `POST /worlds` and a fresh `Idempotency-Key`, sending `{"world": {"title": "...", "visibility": "private"}}`. The `201` response body is not documented; find the new shortId with `GET /worlds`. An AI agent should create a world only with the creator's explicit go.
- **Or start offline.** Take this branch's [blank world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/skeleton.html), add your records and send it to `POST /validate`. Validation needs no shortId and saves nothing, so you can get a world to 0 errors before it exists. [Your first world](first-world.md) walks through exactly that.

## Branch hosts

Each branch has its own Creator API host. The official guide says to use production unless the creator chose another environment, and to create, edit, validate, and publish through the same host. Alpha and beta can upgrade a shared draft beyond what production supports, and a draft upgraded there may not open or publish on production until production catches up. Never change version fields to get past a compatibility check, and never retry a change against another host.

| Branch | Host |
| --- | --- |
| Production | `https://api.aidungeon.com/creator/v1` |
| Beta | `https://api-beta.aidungeon.com/creator/v1` |
| Alpha | `https://api-alpha.aidungeon.com/creator/v1` |

> **Warning** Voyage is retiring beta on December 28, 2026 at 00:00 UTC ([announcement](https://dsar-voyage.github.io/Backup-wiki-Voyage/changelog.html#a-beta-retiring-2026-12-28)). The post covers players and does not say what happens to the beta Creator API host. Don't start new work on the beta host. Pick production or alpha, and remember that a draft beta has upgraded may not publish on production until production catches up.

## Read and check the version first

Start every edit with `GET /worlds/{shortId}`. Keep a copy of the download as a checkpoint and keep its `ETag` header.

The response also carries `data.savedVersion` and, when an upgrade needs approval, `data.pendingVersionUpgrade` with `sourceVersion` and `targetVersion`. These sit next to `data.world`; they are not world fields. Outside production, a world saved with an older engine opens read-only. Upgrading saves the world at the newer version, and once it is published, older engines can no longer play it. Explain that to the creator and upgrade only with their explicit approval: call `POST /worlds/{shortId}/version-upgrade` with both versions and an `Idempotency-Key`, then read the world again for a fresh `ETag`. Production updates older worlds automatically when they open.

## Add records or save full documents

- **Single record:** Call `POST /worlds/{shortId}/entities` once per record with `If-Match` (the current `ETag`), a fresh `Idempotency-Key` header, and the record's fields. Since December 15, 2026 the agent guides of all three branches describe the same call (production's matched beta's that day; alpha and beta matched since compatibility revision 3): the type's fields go in `data` and its other components, such as `Name` and `Description`, in `components`, and an `Area` names its Location in `data.parentLocation` (the `locationId` field is still accepted). Each guide lists which components every type uses; see [Record names live in Name and Description](#record-names-live-in-name-and-description). Before December 15, production took the record's fields directly and an `Area` needed the owning `Location`'s `locationId`. The response returns the eight-character id in `data.id` and a fresh `ETag`. Retry interrupted requests with the original body and headers.
- **Full document:** Start from a fresh download, keeping `shortId`, the complete `initialGameState`, and every existing id, including old name-like keys. Validate with `POST /validate`, then save with `PUT /worlds/{shortId}` and `If-Match`.

Full-document uploads keep valid keys (eight ASCII letters, digits, underscores, or hyphens). Other keys get generated ids mapped in `data.entityIds`, and references update. Generated ids differ from world to world. In testing, a trait added by `PUT` to two copies of the same world got different ids: typed trigger conditions and effects updated, while a trigger script naming it in a string did not and silently did nothing. Add, remove, or check new records through typed triggers, or give them your own valid eight-character ids.

## Validate before saving

`POST /validate` takes `{"stage": "draft"}` or `{"stage": "publish"}` with the world. `publish` is the stronger check. Validation only checks; it never saves.

- **Include `"Template": {}`:** {{template-rule}} The error reads `"Entity ... is not a world record or listed by any owner."`
- **Check links and categories:** In our starter world, most links pointed at a missing id drew only a warning, so the validator still called the world valid. For `PremadeCharacter.traits`, `Quest.questSource`, and `Quest.questLocation`, no diagnostic mentioning the missing id was recorded in that probe, and a missing `Quest.arcId` drew none either (see [Quests and story arcs](quests-and-arcs.md#common-mistakes)), so check those links yourself. These probes do not show what a save would do. `ItemDefinition.category` checks the world's item categories by exact id; lower-case `"weapon"` drew a warning listing `Armor`, `Consumable`, `Currency`, `Tool`, and `Weapon`.

## Errors and branch layouts

The full list of status codes, rate limits and retry rules is in [API errors, retries and access](api-errors.md). The ones you meet most while saving:

- **`412 revision_conflict`:** Your `If-Match` is stale. Read the world again, redo your change on the fresh copy, and retry. Never resend an old full document blindly. A missing `If-Match` gets `428` instead ([ETag and If-Match](api-errors.md#etag-and-if-match)).
- **`400`:** A current-format document with an old top-level list (such as `npcs`) is rejected; the error names each list and the component its records belong under. Older-format uploads convert only if they keep their original `heroesVersion` and `compatibilityRevision`.
- **`409 studio_version_upgrade_required`:** The world needs an upgrade before this change; both versions are in `error.details`. Follow the upgrade steps above, with the creator's explicit approval.
- **`409 world_changed`:** The world changed since it opened and nothing was written. Read it again and confirm the current version pair with the creator before retrying.
- **`409 studio_version_mismatch`:** The world was saved with a different Voyage version than this environment. It is not retryable. An older world must be opened once in this environment's Creator Studio so the creator can confirm the upgrade; a newer draft needs a compatible environment that the creator chooses. Tell the creator rather than retrying.

In v38, a `Location` listed areas as `"areas": {"<areaId>": true}`, and an unlisted `Area` was an error. Production used that layout until December 15, 2026, and beta until December 9. In v39 (alpha and beta since December 9, compatibility revision 3 on alpha and 4 on beta: [Alpha](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219), [Beta](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); production since December 15 at revision 9, where its blank world, agent guide and OpenAPI contract now match beta's; production's release post of that day announced the new world file layout (version 39), said existing worlds, saves and Character Passports convert automatically and Creator API downloads use it, and warned that scripts and tools written for the old layout need updating ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388))), each place is one entity with a role component, an empty `Place`, `Name` `{"name"}` and `Description` `{"text"}`, and it names its parent on the role: `Region.parentRealm`, `Location.parentRegion` and `Area.parentLocation` (the top `Realm` has no parent). A Region also holds its map cell in `gridPosition`, and a Location its first Area in `entryAreaId`. The server manages `Transform`: leave it out. A realm without `Place` failed with "Realm requires Place." (`game-state.entity.invariant`), a new Location with `Transform.position` failed with `game-state.invariant.spatial-edit`, and a `Transform` on any other entity was refused before validation with 400 `invalid_game_state`. Beta (revision 4) gave the same answers on December 10. On December 15 the v39 starter world validated on production at draft and publish with 0 errors and 0 warnings, and the v38 starter failed there (38 errors, among them "Expecting RegionRole" and "Realm requires Place."); we have not yet repeated the place mistake probes on production. When the world lists any mod, the validator skips the Location position checks, so test your places with `mods` emptied; see [Region maps](region-maps.md#on-alpha-v39). On revision 2 (December 8), places named their parent in `Transform.parentId` instead. A full example is in [Your first world](first-world.md), and the field rules are in [Region maps: on alpha and beta](region-maps.md#on-alpha-v39).

### Record names live in Name and Description

Voyage 2.67 moved world lore, narrative events, voices, trait categories, skills and resources to "the same file format as places and factions" ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)). Production's notes for 2.67.3 put the same records in the version 39 layout ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). On December 15, 2026 the agent guides of all three branches list the components each type uses, and the validator agreed on our starter world:

| Record | Moves out of the type component | Where it goes | Branches |
| --- | --- | --- | --- |
| `WorldLore` | `name`, `text` | `Name.name`, `Description.text` | prod, beta, alpha |
| `WorldVoice` | `label` | `Name.name` | prod, beta, alpha |
| `TraitCategory` | `name` | `Name.name` (optional `Description`) | prod, beta, alpha |
| `NarrativeEvent` | `title` | `Name.name` | prod, beta, alpha |
| `Skill` | `name`, `description` | `Name.name`, `Description.text` (optional `StartingItems`) | prod, beta, alpha |
| `Resource` | `name` | `Name.name` (optional `Description`) | prod, beta, alpha |
| `NPCType` | `name`, `description`, `vulnerabilities`, `resistances`, `immunities` | `Name.name`, `Description.text`, `DamageAffinities` | prod (since December 22), beta (since December 21), alpha |
| `StoryStart` | `name`, `description`, `startingItems` | `Name.name`, `Description.text`, `StartingItems.items` | prod (since December 22), beta (since December 21), alpha |
| `GameMode` | `name`, `description` | `Name.name`, `Description.text` | prod (since December 22), beta (since December 21), alpha |
| `Quest`, `QuestTrigger`, `TriggerDefinition` | `name` | `Name.name` | prod (since December 22), beta (since December 21), alpha |
| `Trait` | `name`, `description`, `startingItems`, damage arrays | `Name.name`, `Description.text`, `StartingItems.items`, `DamageAffinities` | prod (since December 22), beta (since December 21), alpha |
| `Ability` | `name`, `description` | `Name.name`, `Description.text` | prod (since December 22), beta (since December 21), alpha |

Production's December 22 release (compatibility revision 24) says JSON in the older flat layout no longer saves ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)). On December 23 we sent every trigger, quest, trait, ability, story start, NPC type and game mode example in this wiki to all three validators: the old shape failed on prod and beta, and the new shape was accepted on all three. Alpha (revision 30) only warned about the old fields in the records we checked, so a name can be lost there without an error. Beta (revision 30) now does the same: on December 25 triggers, traits, abilities, story starts, NPC types and game modes in the old shape, or with no name at all, validated there. Prod still refuses them.

On December 16, 2026 (UTC) alpha's blank world moved from compatibility revision 11 to 14. Its agent guide and OpenAPI description added the `GameMode` and `Quest` rows above and an optional `Name` on `Arc`, which had no name field before; our alpha starter world then failed with "GameMode requires Name.", "GameMode requires Description." and "Quest requires Name." until those fields moved. Details: [Game modes](game-modes.md#example), [Quests and story arcs](quests-and-arcs.md#quest).

A record left in the old shape fails at draft and publish with an entity invariant such as "WorldLore requires Description." or "WorldVoice requires Name." (`game-state.entity.invariant`), and each old field draws a `game-state.schema.unknown-field` warning ("Unknown field 'label' is not defined by the current GameState schema and may have no effect."). On alpha the validator gave the shapes of the new components: `DamageAffinities` takes `vulnerabilities`, `resistances` and `immunities` (lists of strings), `StartingItems` takes `items` (a list of `{item, quantity}`), and `NPCType` keeps only `tags` and `successBonus`. The skill and resource rows come from the agent guides and the blank worlds, whose skills and `health` resource now carry `Name` and `Description`; our starter world has no skill or resource of its own. Downloads already use the new shape, and the 2.67 notes say existing worlds and saves convert automatically. The [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/build.html) and the [example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html) of each branch are rebuilt this way every day.

### Check that a download is complete

On December 15, 2026, while production was switching to v39 revision 9, one of our tests read the same production world twice about a minute apart: one download was complete, the other lacked `Place`, `Transform`, `CircleCollider2D`, `PlacePaths`, `FactionPresence`, `NPCLevelRange` and the `WorldLore` component, and that sparse copy failed `POST /validate` ("Region requires Place."). The complete download passed with 0 errors and 0 warnings. A later run of 12 reads of two production worlds, about 30 seconds apart, was complete every time and validated with 0 errors and 0 warnings. Before you edit or save, check that every realm, region, location and area entity in the download has a `Place` component; if one does not, read the world again rather than saving that copy. This wiki's own reads retry the same way.

> **Warning** Reading a world (`GET`) through the alpha host returns the newest alpha layout without saving. Saving through alpha can upgrade the world beyond production, and publishing on production does not downgrade it. On December 15, 2026 alpha's blank world read as v39 revision 11 against revision 9 on production and beta, and only alpha wanted `NPCType` and `StoryStart` in the new shape; since revision 14 (December 16, UTC) alpha also wants `GameMode` and `Quest` names there.

## Summary

- Use production unless the creator chose another branch, use one host per world, and start every edit with `GET /worlds/{shortId}`: keep a checkpoint and the `ETag`, and check `data.pendingVersionUpgrade`.
- Add records with `POST /worlds/{shortId}/entities` or save full documents with `PUT /worlds/{shortId}`, using valid eight-character ids if scripts reference new records.
- On v39, put place names and the 2.67 record names in `Name` and `Description`, and check that every place in a download has `Place` before you save it.
- Run `POST /validate`, include `"Template": {}`, and check `PremadeCharacter.traits`, `Quest.questSource`, `Quest.questLocation`, and `Quest.arcId` yourself.
- Upgrade only with the creator's explicit approval, then read again. Re-read on `412 revision_conflict` and `409 world_changed`, stop and tell the creator on `409 studio_version_mismatch`, and note that alpha saves are not downgraded by production.
- Send the key as `Authorization: Bearer`, never send an `Origin` header, and expect access only to worlds you own.

**Read more:** [Building a world with an AI agent](building-with-an-ai-agent.md), [Working with the v38 entity format](v38-entities.md), [Saving and publishing safely through the API](safe-saves.md), [Drafts, publishing and updating a live world](revisions-and-trash.md), [API errors, retries and access](api-errors.md), [Before you publish: a checklist](publish-checklist.md), [Quests and story arcs](quests-and-arcs.md).
