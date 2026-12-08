---
title: "Building and saving a world through the Creator API"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Latitude's agent guide for each branch, fetched 2026-12-08 (sections on world editing, conditional saves and ordering)"
  - "Starter worlds sent to POST /validate on prod, beta and alpha at the draft and publish stages, 2026-12-08"
  - "Each id field in the starter worlds pointed at a missing id and the validator's answer recorded, 2026-12-08"
  - "A trait added by PUT to two copies of the same world got a different generated id in each, and a script that named it did nothing, 2026-12-05"
  - "A test world read through the alpha host came back in the v39 layout and was still v38 when read through production afterwards, 2026-12-08"
summary: "The Creator API lets you create, edit, validate, and save Voyage worlds."
---
The Creator API lets you create, edit, validate, and save Voyage worlds. Following its host, `ETag`, and validation rules helps you avoid errors and accidental upgrades.

## Branch hosts

Each branch has its own Creator API host. The official guide says to use production unless the creator chose another environment, and to create, edit, validate, and publish through the same host. Alpha and beta can upgrade a shared draft beyond what production supports, and a draft upgraded there may not open or publish on production until production catches up. Never change version fields to get past a compatibility check, and never retry a change against another host.

| Branch | Host |
| --- | --- |
| Production | `https://api.aidungeon.com/creator/v1` |
| Beta | `https://api-beta.aidungeon.com/creator/v1` |
| Alpha | `https://api-alpha.aidungeon.com/creator/v1` |

## Read and check the version first

Start every edit with `GET /worlds/{shortId}`. Keep a copy of the download as a checkpoint and keep its `ETag` header.

The response also carries `data.savedVersion` and, when an upgrade needs approval, `data.pendingVersionUpgrade` with `sourceVersion` and `targetVersion`. These sit next to `data.world`; they are not world fields. Outside production, a world saved with an older engine opens read-only. Upgrading saves the world at the newer version, and once it is published, older engines can no longer play it. Explain that to the creator and upgrade only with their explicit approval: call `POST /worlds/{shortId}/version-upgrade` with both versions and an `Idempotency-Key`, then read the world again for a fresh `ETag`. Production updates older worlds automatically when they open.

## Add records or save full documents

- **Single record:** Call `POST /worlds/{shortId}/entities` once per record with `If-Match` (the current `ETag`), a fresh `Idempotency-Key` header, and the record's fields. On every branch, an `Area` also needs the owning `Location`'s `locationId`. The response returns the eight-character id in `data.id` and a fresh `ETag`. Retry interrupted requests with the original body and headers.
- **Full document:** Start from a fresh download, keeping `shortId`, the complete `initialGameState`, and every existing id, including old name-like keys. Validate with `POST /validate`, then save with `PUT /worlds/{shortId}` and `If-Match`.

Full-document uploads keep valid keys (eight ASCII letters, digits, underscores, or hyphens). Other keys get generated ids mapped in `data.entityIds`, and references update. Generated ids differ from world to world. In testing, a trait added by `PUT` to two copies of the same world got different ids: typed trigger conditions and effects updated, while a trigger script naming it in a string did not and silently did nothing. Add, remove, or check new records through typed triggers, or give them your own valid eight-character ids.

## Validate before saving

`POST /validate` takes `{"stage": "draft"}` or `{"stage": "publish"}` with the world. `publish` is the stronger check. Validation only checks; it never saves.

- **Include `"Template": {}`:** Downloaded worlds carry `Template` on every world definition (items, NPC types, skills, abilities, story starts, game modes, traits, trait categories, premade characters, quests, triggers, voices, and more). In testing, a `Trait` or `Quest` without `"Template": {}` failed with `"Entity ... is not a world record or listed by any owner."` Adding `"Template": {}` passed both stages.
- **Check links and categories:** In our starter world, most links pointed at a missing id drew only a warning, so the validator still called the world valid. For `PremadeCharacter.traits`, `Quest.questSource`, and `Quest.questLocation`, no diagnostic mentioning the missing id was recorded in that probe, so check those links yourself. These probes do not show what a save would do. `ItemDefinition.category` checks the world's item categories by exact id; lower-case `"weapon"` drew a warning listing `Armor`, `Consumable`, `Currency`, `Tool`, and `Weapon`.

## Errors and branch layouts

- **`412 revision_conflict`:** Your `If-Match` is stale. Read the world again, redo your change on the fresh copy, and retry. Never resend an old full document blindly.
- **`400`:** A current-format document with an old top-level list (such as `npcs`) is rejected; the error names each list and the component its records belong under. Older-format uploads convert only if they keep their original `heroesVersion` and `compatibilityRevision`.
- **`409 studio_version_upgrade_required`:** The world needs an upgrade before this change; both versions are in `error.details`. Follow the upgrade steps above, with the creator's explicit approval.
- **`409 world_changed`:** The world changed since it opened and nothing was written. Read it again and confirm the current version pair with the creator before retrying.

On production and beta, a `Location` lists areas as `"areas": {"<areaId>": true}`, and an unlisted `Area` is an error. On alpha (`v39`), an `Area` names its `Location` in `Transform.parentId`. Each alpha place is one entity with a role component (`Realm`, `Region`, `Location`, or `Area`; in our starter world only `Location` had a field, `entryAreaId`), an empty `Place`, `Name` `{"name"}`, `Description` `{"text"}`, and `Transform` (`position`, `rotation`, and `scale`, each `{x, y, z}`, plus `parentId`; the top `Realm` has no parent).

> **Warning** Reading a world (`GET`) through the alpha host returns the `v39` layout without saving, so it still reads as `v38` on production. Saving through alpha can upgrade the world beyond production, and publishing on production does not downgrade it.

## Summary

- Use production unless the creator chose another branch, use one host per world, and start every edit with `GET /worlds/{shortId}`: keep a checkpoint and the `ETag`, and check `data.pendingVersionUpgrade`.
- Add records with `POST /worlds/{shortId}/entities` or save full documents with `PUT /worlds/{shortId}`, using valid eight-character ids if scripts reference new records.
- Run `POST /validate`, include `"Template": {}`, and check `PremadeCharacter.traits`, `Quest.questSource`, and `Quest.questLocation` yourself.
- Upgrade only with the creator's explicit approval, then read again. Re-read on `412 revision_conflict` and `409 world_changed`, and note that alpha saves are not downgraded by production.
