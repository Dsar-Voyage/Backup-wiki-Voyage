---
title: "Areas without a location"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-10
evidence:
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

The official agent guide states it directly. On prod, "a save that leaves one unlisted is rejected." On alpha since compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), and on beta since it moved to the same layout on December 9 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), "Set the Area's `Area.parentLocation` to the Location's entity ID." Before that, on revision 2, the alpha guide said `Transform.parentId`. The production guide lists `Area` as the component that replaced the old `unassignedAreas` list; the revision 3 guide on alpha and beta names the old list `areas`.

How an area names its location differs by branch:

| Branch | Where the link lives | Example |
| --- | --- | --- |
| prod (v38), and beta before December 9 | The location lists the area: `"areas": { "<areaId>": true }` | `"areas": { "area0001": true, "area0002": true }` |
| alpha and beta (v39; compatibility revision 3 on alpha, 4 on beta) | The area names the location: `Area.parentLocation` | `"Area": { "parentLocation": "loc00001" }` |

More on both layouts is in [Places](places.md#on-alpha-v39) and [Building with v38 entities](v38-entities.md).

## What the validator says

We added an area to the starter world in each of the ways below and sent it to `POST /validate` at the draft and publish stages. Every answer was the same at both stages and on every branch where the case applies. The rows marked alpha are from compatibility revision 3 at the draft stage (December 9); in the rows marked "all", the alpha runs were on revision 2, before that change. The beta runs on December 9 were on beta's v38 layout. Since beta moved to v39, the four alpha rows gave the same answers on beta (draft, December 10), including the orphan error.

| Case | Branches | Result |
| --- | --- | --- |
| An area no location lists | all | Error `game-state.invariant.area-location-required` |
| The same area, listed by its location | all | Valid, no warnings |
| An orphan area used as an NPC's `currentArea` | all | The same error, plus an `invalid-reference` warning on the NPC |
| An orphan area in a story start's `locationAreas` | all | The same error, plus an `invalid-reference` warning on the start |
| `"area0009": false` in a location's `areas` | prod, beta | Two errors: `game-state.schema.invalid-value` ("Expecting true") and the orphan error |
| One area listed by two locations | prod, beta | Errors (see below) |
| A location listing an area id that does not exist | prod, beta | Error `game-state.invariant.entity-reference` ("Entity reference ... has no record in GameState.entities.") |
| A location with an empty `areas` map | prod, beta | Valid, no warnings |
| An area with no `parentLocation` | alpha, beta | The orphan error, plus `game-state.invariant.location-entry-area` on its Location when it is that Location's `entryAreaId` |
| An area whose `parentLocation` names a missing id | alpha, beta | Error `game-state.entity.invariant` at `Area.parentLocation` ("... does not exist. Choose an existing Location or remove this reference.") and the orphan error |
| An area whose `parentLocation` names a region | alpha, beta | Error `game-state.entity.invariant` at `Area.parentLocation` ("... is not a Location. Choose an existing Location or remove this reference.") and the orphan error |
| The old `areas` map inside an alpha `Location` | alpha, beta | Error `game-state.schema.invalid-value` ("Expecting LocationRole ...") and an unknown-field warning for `areas` |
| A top-level `unassignedAreas` list | all | The whole request is refused (below) |

The orphan error reads:

```text
Area "area0009" has no Location. Assign it to a Location before saving or publishing.
```

It is an error, not a warning, so the world does not validate at either stage. The agent guide says a save that leaves an area unlisted is rejected. We did not send such a save ourselves: this wiki only validates.

### An area listed twice

On prod and beta, listing `area0001` under two locations did not produce a clear message. The validator reported `game-state.invariant.entity-reference` for both locations, saying the area "has no record in GameState.entities", although the record was there. It also warned everywhere the area was used: in another area's `paths` and in the story start's `locationAreas`. If you see a "has no record" error for an area that exists, look for a second location that lists it. Give each area exactly one location.

### The old `unassignedAreas` list

A world document with a top-level `unassignedAreas` key, even an empty list, was refused before validation with HTTP 400 `invalid_game_state` on all three branches:

```text
Could not import initialGameState: Unsupported V38 layout: compatibility revision 7 contains top-level entity lists (unassignedAreas -> Area). In the current format each record belongs under entities[id].components.<Type>, using the component named for its list. An older-format document is converted only when it keeps its original heroesVersion and compatibilityRevision.
```

That was prod's wording; alpha, then on compatibility revision 2, named a different compatibility revision. We have not rerun this case on alpha since revision 3. The message says an older-format document is converted only when it keeps its original `heroesVersion` and `compatibilityRevision`. We have not tested that conversion. To move an old file by hand, make each unassigned area an `Area` entity and give it a location, as above. See [API errors](api-errors.md) for the 400 family.

## How to fix an orphan area

1. Find the area id in the error path (`$.entities.<areaId>.components.Area`).
2. Decide which location it belongs to. An area that should stand alone is really a location of its own.
3. On prod, add `"<areaId>": true` to that location's `areas`. On alpha and beta, set the area's `Area.parentLocation` to the location id.
4. Check that no second location lists it (prod).
5. Validate again at both stages.

This location and area validated at draft and publish on prod and on beta while it was still v38 (December 9), 0 errors and 0 warnings, added to the starter world:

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

The v39 form for alpha and beta, in the shape alpha's revision 3 and beta's revision 4 share. Leave `Transform` out; the server manages it. This exact record has not been validated on revision 3. It matches the shape of the areas in the revision 3 starter world, which validated at the draft stage with no errors or warnings. On revision 2 (December 9, before the change), the same area with a `Transform` naming the location in `parentId` validated at draft and publish.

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

Validation shows the records are well formed. It does not show how the area plays.

## Not yet tested

- What Studio shows for an orphan area, and whether Studio can still open a world that has one.
- The automatic conversion of an older file that keeps its original `heroesVersion` and `compatibilityRevision`.
- An empty `paths` list in play: whether players can walk into an area that no path connects.

## Summary

- Every area must belong to exactly one location. An area with none fails with `game-state.invariant.area-location-required` at draft and publish on prod, beta and alpha.
- On prod the location lists the area (`true` only). On alpha and beta (v39; compatibility revision 3 on alpha, 4 on beta) the area names its location in `Area.parentLocation`, and that id must be a location.
- An area listed by two locations gives a misleading "has no record" error.
- A top-level `unassignedAreas` list is refused with 400 `invalid_game_state`; convert each entry to an `Area` entity.

**Read more:** [Places: hidden, discovered and moving](places.md), [Building with v38 entities](v38-entities.md), [Building and saving a world](save-a-world.md), [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).
