---
title: "Areas without a location"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "POST /validate on prod, beta and alpha, 2026-12-15 (prod and beta at v39 compatibility revision 9, alpha at revision 11), inside the full starter world: the v39 area example was valid with 0 errors and 0 warnings at draft and publish on all three; the v38 location and area failed at draft on all three (15 errors, among them Expecting LocationRole and Expecting AreaRole); an area with no parentLocation (draft and publish), used as an NPC's currentArea and in a story start's locationAreas, with a missing parentLocation, with a region as parentLocation, the starter's entry area with no parentLocation and the old areas map in Location gave the same codes and messages on all three; a top-level unassignedAreas list was refused with 400 invalid_game_state on all three (the message names compatibility revision 9 on prod and beta, 11 on alpha); nothing was saved"
  - "Official agent guide for each branch in this wiki's sources, refresh of 2026-12-15: production's guide matches beta's (Area.parentLocation; Area replaces the old areas list)"
  - "Official agent guide for each branch, fetched 2026-12-08: the component table (Area replaces the old unassignedAreas list) and the rule that every Area must be listed by a location (prod, beta) or name its location in Transform.parentId (alpha, compatibility revision 2)"
  - "Official alpha agent guide after compatibility revision 3, fetched 2026-12-09: Area.parentLocation; in the component table Area now replaces the old areas list"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: an area with no parentLocation, with a parentLocation that does not exist and with a region as parentLocation; the old areas map inside Location"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 9, 2026)"
  - "Our own POST /validate runs on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: an area no location lists, the same area listed, an orphan used by an NPC and by a story start, an area listed by two locations, a location listing a missing area, an area listed as false, a location with no areas, an alpha area with no Transform, with a missing parent and with a region as parent (alpha on compatibility revision 2), and a top-level unassignedAreas list"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
summary: "Every area must belong to exactly one location. An area with none is an error that blocks saving and publishing on all three branches, and the old unassignedAreas list is no longer accepted."
---
An area is a place inside a location, such as a dock or an inn inside a town. Older world files kept areas that had no location in a separate list called `unassignedAreas`. Current worlds have no such list: every area must belong to a location. This page shows what the validator does with an area that has none, and how to fix it.

## The rule

The official agent guide states it directly: "Set the Area's `Area.parentLocation` to the Location's entity ID." That is the guide on all three branches since December 15, 2026, when production's guide came to match beta's. Alpha has said it since compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), and beta since it moved to the same layout on December 9 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)). Before that, on revision 2, the alpha guide said `Transform.parentId`. Production's v38 guide said "a save that leaves one unlisted is rejected" and listed `Area` as the component that replaced the old `unassignedAreas` list; the guides now name the old list `areas`.

How an area names its location depends on the layout:

| Layout | Where the link lives | Example |
| --- | --- | --- |
| v39 (all three branches since December 15, 2026; alpha and beta since December 9) | The area names the location: `Area.parentLocation` | `"Area": { "parentLocation": "loc00001" }` |
| v38 (production until December 15, 2026; beta until December 9) | The location lists the area: `"areas": { "<areaId>": true }` | `"areas": { "area0001": true, "area0002": true }` |

More on both layouts is in [Places](places.md#on-alpha-v39) and [Building with v38 entities](v38-entities.md).

## What the validator says

We added an area to the starter world in each of the ways below and sent it to `POST /validate`. The v38 rows come from prod and beta on December 9, while both were still v38, at the draft and publish stages. The v39 rows come from alpha (compatibility revision 3, December 9) and beta (December 10) at the draft stage, and from prod, beta and alpha on December 15, which gave the same codes and messages as each other (the orphan error at draft and publish, the rest at draft). Rows marked "both" gave the same answer in both layouts.

| Case | Layout | Result |
| --- | --- | --- |
| An area no location lists (in v39: an area with an empty `Area`, no `parentLocation`) | both | Error `game-state.invariant.area-location-required` |
| The same area, listed by its location (in v39: with `parentLocation`) | both | Valid, no warnings |
| An orphan area used as an NPC's `currentArea` | both | The same error, plus an `invalid-reference` warning on the NPC |
| An orphan area in a story start's `locationAreas` | both | The same error, plus an `invalid-reference` warning on the start |
| `"area0009": false` in a location's `areas` | v38 | Two errors: `game-state.schema.invalid-value` ("Expecting true") and the orphan error |
| One area listed by two locations | v38 | Errors (see below) |
| A location listing an area id that does not exist | v38 | Error `game-state.invariant.entity-reference` ("Entity reference ... has no record in GameState.entities.") |
| A location with an empty `areas` map | v38 | Valid, no warnings |
| An area with no `parentLocation` | v39 | The orphan error, plus `game-state.invariant.location-entry-area` on its Location when it is that Location's `entryAreaId` |
| An area whose `parentLocation` names a missing id | v39 | Error `game-state.entity.invariant` at `Area.parentLocation` ("... does not exist. Choose an existing Location or remove this reference.") and the orphan error |
| An area whose `parentLocation` names a region | v39 | Error `game-state.entity.invariant` at `Area.parentLocation` ("... is not a Location. Choose an existing Location or remove this reference.") and the orphan error |
| The old `areas` map inside a v39 `Location` | v39 | Error `game-state.schema.invalid-value` ("Expecting LocationRole ...") and an unknown-field warning for `areas` |
| A top-level `unassignedAreas` list | both | The whole request is refused (below) |

The orphan error reads:

```text
Area "area0009" has no Location. Assign it to a Location before saving or publishing.
```

It is an error, not a warning, so the world does not validate at either stage. Production's v38 agent guide said a save that leaves an area unlisted is rejected. We did not send such a save ourselves: this wiki only validates.

### An area listed twice

In v38, on prod and beta, listing `area0001` under two locations did not produce a clear message. The validator reported `game-state.invariant.entity-reference` for both locations, saying the area "has no record in GameState.entities", although the record was there. It also warned everywhere the area was used: in another area's `paths` and in the story start's `locationAreas`. If you see a "has no record" error for an area that exists, look for a second location that lists it. Give each area exactly one location.

### The old `unassignedAreas` list

A world document with a top-level `unassignedAreas` key, even an empty list, was refused before validation with HTTP 400 `invalid_game_state` on all three branches, on December 9 and again on December 15. Production's message on December 15:

```text
Could not import initialGameState: Unsupported V38 layout: compatibility revision 9 contains top-level entity lists (unassignedAreas -> Area). In the current format each record belongs under entities[id].components.<Type>, using the component named for its list. An older-format document is converted only when it keeps its original heroesVersion and compatibilityRevision.
```

Beta's message was the same. Alpha's named compatibility revision 11, and on December 9 production's named revision 7. The number has followed each branch's compatibility revision. The message says an older-format document is converted only when it keeps its original `heroesVersion` and `compatibilityRevision`. We have not tested that conversion. To move an old file by hand, make each unassigned area an `Area` entity and give it a location, as above. See [API errors](api-errors.md) for the 400 family.

## How to fix an orphan area

1. Find the area id in the error path (`$.entities.<areaId>.components.Area`).
2. Decide which location it belongs to. An area that should stand alone is really a location of its own.
3. Set the area's `Area.parentLocation` to the location id (v39, all three branches since December 15, 2026). In a v38 file, the location listed the area instead: `"<areaId>": true` in its `areas`.
4. In a v38 file, check that no second location lists it.
5. Validate again at both stages.

This area, added to the starter world, validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings. Leave `Transform` out; the server manages it. The starter location `loc00001` needs no change: the area names it.

```json
"area0009": {
  "id": "area0009",
  "components": {
    "Area": { "parentLocation": "loc00001" },
    "Place": {},
    "Name": { "name": "The Old Pier" },
    "Description": { "text": "Rotting boards over the mud." },
    "PlacePaths": { "placeIds": [] }
  }
}
```

**v38 layout (production until December 15, 2026; beta until December 9): the location lists the area**
This location and area validated at draft and publish on prod, and on beta while it was still v38 (December 9), with 0 errors and 0 warnings, added to the starter world. On December 15 they failed at draft on prod, beta and alpha with 15 errors, among them "Expecting LocationRole …" and "Expecting AreaRole …". Keep them only to read old files. On alpha's compatibility revision 2 (December 9), the area with a `Transform` naming the location in `parentId` validated at draft and publish; that layout no longer validates.

```json
"loc00001": {
  "id": "loc00001",
  "components": {
    "Location": {
      "name": "Gullhaven",
      "basicInfo": "A small fishing town on stilts.",
      "x": 10,
      "y": 10,
      "region": "regn0001",
      "areas": { "area0001": true, "area0002": true, "area0009": true }
    }
  }
},
"area0009": {
  "id": "area0009",
  "components": {
    "Area": {
      "name": "The Old Pier",
      "description": "Rotting boards over the mud.",
      "paths": []
    }
  }
}
```

Validation shows the records are well formed. It does not show how the area plays.

## Not yet tested

- What Studio shows for an orphan area, and whether Studio can still open a world that has one.
- The automatic conversion of an older file that keeps its original `heroesVersion` and `compatibilityRevision`.
- An empty `PlacePaths.placeIds` list (in v38, `paths`) in play: whether players can walk into an area that no path connects.

## Summary

- Every area must belong to exactly one location. An area with none fails with `game-state.invariant.area-location-required` at draft and publish on prod, beta and alpha.
- In v39, on all three branches since December 15, 2026, the area names its location in `Area.parentLocation`, and that id must be a location. In v38 (production until December 15; beta until December 9) the location listed the area (`true` only).
- In v38, an area listed by two locations gave a misleading "has no record" error.
- A top-level `unassignedAreas` list is refused with 400 `invalid_game_state`; convert each entry to an `Area` entity.

**Read more:** [Places: hidden, discovered and moving](places.md), [Building with v38 entities](v38-entities.md), [Building and saving a world](save-a-world.md), [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).
