---
title: "Realms: parallel worlds and realm travel"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "POST /validate on prod, beta and alpha, 2026-12-15 (prod and beta at v39 compatibility revision 9, alpha at revision 11), inside the full starter world: the v39 second realm (realm, region, location and area) alone, with the realm-travel trigger and with the per-realm story trigger was valid with 0 errors and 0 warnings at draft and publish on all three (18 runs); the v38 second realm failed at draft on all three (25 errors, among them Expecting EmptyPlaceRole and Realm requires Place); probes at draft gave the same answers on all three: party-realm given a region id and a realm name (invalid-reference warnings), an instructions field on Realm (Expecting EmptyPlaceRole), a region with no parentRealm (place-parent warning) and with a missing parentRealm (two errors); nothing was saved"
  - "Official agent guide for each branch (component table: Realm, Region, Location, Area), fetched 2026-12-08"
  - "Validator probes of an empty Realm and Region on prod, beta and alpha, and the starter world's realm and region, fetched 2026-12-08"
  - "POST /validate on the starter world, draft and publish, 2026-12-09: a second realm with a region, location and area (prod and beta layout, and the alpha v39 layout); a realm-travel trigger with five effects and a per-realm story trigger (all three branches); party-realm given a region id and a realm name; a region with no realm and with a missing realm; an instructions field on a Realm. The alpha runs used compatibility revision 2, before alpha moved to revision 3 that day"
  - "Official alpha agent guide after compatibility revision 3 (Region.parentRealm, Region.gridPosition, Location.parentRegion, Area.parentLocation), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: the starter world's places with parents on their role components; a region with no parentRealm (warning place-parent)"
  - "Field survey of 35 realms per branch, 2026-12-08 (name, basicInfo and initialKnown on every one)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Sep 9, Oct 26, Nov 2, Nov 9, Nov 13, Nov 17, Dec 2), Beta (Jun 12, Oct 23, Oct 29, Nov 5), Alpha (Oct 21, Oct 23, Oct 28, Nov 4, Nov 13, Dec 9), 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: one story question discovered an undiscovered region and its realm; the realm list showed it as Known, heard of, not visited; npc-realm matched the realm id and never the name"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: party-realm alone changed the realm but kept the party in a region of the old realm; the party-realm condition matched the realm id"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "How realms sit above regions, how a world holds several of them, how players discover and travel between them, and what you can and cannot steer per realm."
---
A realm is the top level of a Voyage map. A world can hold several realms side by side: a mortal world and a spirit world, two planets, a city above and the tunnels below. Each realm holds its own regions, and players discover and travel between them. This page covers how realms link to the rest of the map, what the validator accepts, what the patch notes promise about realm travel, and what we have tested.

## How a realm links to the map

The map is four levels deep. The official agent guide lists each as its own component: `Realm`, `Region`, `Location` and `Area`.

| Level | v38 (production until December 15, 2026; beta until December 9) | v39 (alpha and beta since December 9, production since December 15, 2026) |
| --- | --- | --- |
| Realm | A `Realm` record | A place entity with a `Realm` role |
| Region | `Region.realm` names the realm's id | `Region.parentRealm` names the realm |
| Location | `Location.region` names the region | `Location.parentRegion` names the region |
| Area | Listed in its location's `areas` map | `Area.parentLocation` names the location |

Alpha moved to this layout with compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)). Before that, on revision 2, each alpha place named its parent in `Transform.parentId`. Beta moved to the same layout on December 9 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)); in our December 10 refresh, beta's blank world was version 39, compatibility revision 3. Production moved to it on December 15, 2026: that day its blank world read as version 39, compatibility revision 9, like beta's (alpha's was revision 11), and its validator checked v39.

A region belongs to at most one realm, and Studio can move a region to "No realm" ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). In v39, a region with no `parentRealm` validated with the warning `game-state.invariant.place-parent` ("Region "regn0001" needs a containing Realm."), on alpha (revision 3) on December 9, on beta on December 10 and on all three branches on December 15. A `parentRealm` that names a missing id is an error, not a warning: on December 15 it failed on all three branches with `game-state.entity.invariant` (`"nope0001" does not exist. Choose an existing Realm or remove this reference.`) and `game-state.invariant.place-parent` ("Region "regn0001" must have a Realm parent when placed.").

In v38 (production until December 15, 2026; beta until December 9), a region with no `realm` field validated with no diagnostic, and a `realm` that pointed at a missing id drew only `game-state.invariant.invalid-reference`, a warning. In v39 the same mistake is an error, so check realm ids before you save.

The v39 layout is covered in [Region maps: on alpha (v39)](region-maps.md#on-alpha-v39). The examples on this page are in the v39 layout and validated on prod, beta and alpha on December 15, 2026. The v38 versions are kept, labeled, for older files.

## What a realm holds

In v39 (all three branches since December 15, 2026), a realm is a place entity built from components:

| Component | Holds | Notes |
| --- | --- | --- |
| `Realm` | nothing | The role. It takes no fields: on December 15 an `instructions` field in it failed on all three branches with `game-state.schema.invalid-value` ("Expecting EmptyPlaceRole …") plus an unknown-field warning. |
| `Place` | nothing | Marks the entity as a place. "Realm requires Place." without it. |
| `Name` | `name` | Required (agent guide). |
| `Description` | `text` | Required (agent guide). The realm's description. The notes say players can switch realms on the map to read their descriptions ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)). |
| `Discovery` | `initialKnown` | Optional. Whether players know the realm from the start. `Discovery.hidden` on a realm is an error ([Places](places.md#setting-the-starting-state)). |

There is no field for realm-specific instructions and no realm-hidden flag.

In v38 (production until December 15, 2026; beta until December 9), a [`Realm`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Realm.html) record had three fields:

| Field | Type | Notes |
| --- | --- | --- |
| `name` | string | Required. |
| `basicInfo` | string | Required. The realm's description. We hit no length limit at 10,000 characters. |
| `initialKnown` | boolean | Whether players know the realm from the start. All 35 surveyed realms set it. |

In v38 an `instructions` field on a `Realm` drew only `game-state.schema.unknown-field` ("may have no effect") on prod and beta, and so did a `hidden` field ([Places](places.md)).

## A second realm

This adds a realm the players don't know yet, with one region, one location and one area. With the starter world's records it validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings:

```json
"realm002": {
  "id": "realm002",
  "components": {
    "Realm": {},
    "Place": {},
    "Name": { "name": "The Far Reach" },
    "Description": { "text": "Glowing caverns under the sea cliffs." },
    "Discovery": { "initialKnown": false }
  }
},
"regn0002": {
  "id": "regn0002",
  "components": {
    "Region": { "parentRealm": "realm002", "gridPosition": { "x": 1, "y": 0 } },
    "Place": {},
    "Name": { "name": "Glimmerdeep" },
    "Description": { "text": "Caverns lit by glowing moss." },
    "Discovery": { "initialKnown": false }
  }
},
"loc00002": {
  "id": "loc00002",
  "components": {
    "Location": { "parentRegion": "regn0002", "entryAreaId": "area0003" },
    "Place": {},
    "Name": { "name": "Glowmarket" },
    "Description": { "text": "A market in a lit cavern." },
    "Discovery": { "initialKnown": false }
  }
},
"area0003": {
  "id": "area0003",
  "components": {
    "Area": { "parentLocation": "loc00002" },
    "Place": {},
    "Name": { "name": "Moss Stalls" },
    "Description": { "text": "Stalls under glowing moss." },
    "PlacePaths": { "placeIds": [] }
  }
}
```

The location has no `Transform`; the server manages it ([Region maps](region-maps.md#on-alpha-v39)). Each region takes its own cell in its realm's grid.

**v38 layout (production until December 15, 2026; beta until December 9): the same four places**
In v38 each place was its own record type with its fields inside. These records validated at the draft and publish stages on prod and beta on December 9, 2026. On December 15 they failed at draft on prod, beta and alpha with 25 errors, among them "Expecting EmptyPlaceRole …", "Expecting RegionRole …" and "Realm requires Place." Keep them only to read old files.

```json
"realm002": {
  "id": "realm002",
  "components": {
    "Realm": { "name": "The Far Reach", "basicInfo": "Glowing caverns under the sea cliffs.", "initialKnown": false }
  }
},
"regn0002": {
  "id": "regn0002",
  "components": {
    "Region": { "name": "Glimmerdeep", "basicInfo": "Caverns lit by glowing moss.", "x": 1, "y": 0, "realm": "realm002", "initialKnown": false }
  }
},
"loc00002": {
  "id": "loc00002",
  "components": {
    "Location": { "name": "Glowmarket", "basicInfo": "A market in a lit cavern.", "x": 10, "y": 10, "region": "regn0002", "areas": { "area0003": true }, "initialKnown": false }
  }
},
"area0003": {
  "id": "area0003",
  "components": {
    "Area": { "name": "Moss Stalls", "description": "Stalls under glowing moss.", "paths": [] }
  }
}
```

On alpha's compatibility revision 2 (December 9, before revision 3), the same four places with a `Transform` naming each parent validated at both stages; that layout no longer validates.

Realms, regions and the rest can grow to 1.5 times their authored limits during play; what you publish must fit the normal limits ([Prod, September 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1547326052966080523)).

## Discovery

An undiscovered realm and its map stay hidden until players find it. Once a realm is known, players can pick it by typing `@`, and regions show which realm they belong to ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). The realm picker shows how many realms the player hasn't explored ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). On alpha, new realms and regions start with Known turned off in Studio ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)), so set `Discovery.initialKnown` deliberately.

There are two ways a realm becomes known:

- **The story mentions it.** Regions and their realms are discovered when the narrator mentions them ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). In a December 2026 prod test (engine v38), one question naming an undiscovered region discovered the region and its realm. The realm list then showed the realm as known, heard of and not visited.
- **A trigger reveals it.** The [`known-entity` effect](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-known-entity) accepts a realm id. There is no `realm-hidden` effect. See [Places](places.md).

Mentions work both ways: a realm you meant to keep secret is discovered the first time the narrator names one of its regions. Keep secret realms out of lore and descriptions the narrator reads early.

## Travel between realms

The notes describe realm travel from the player's side:

- The game map shows realms and their **travel points**. Players can switch realms to read descriptions and see where a travel point leads. At a travel point, "Use travel point" sets up the travel action. Looking at another realm's map does not move the party ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)).
- Asking to travel to a whole realm prompts for a specific destination ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). On alpha, naming a known realm without a destination keeps the party in place ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)).
- Travel suggestions between realms can include locations the party knows about but hasn't visited ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).
- After the party moves to a region with no realm, the map no longer keeps showing the previous realm ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)).

What we could not find: how a travel point is defined in the world file. No field in the Creator API contract, the validator's answers or the field survey is named for travel points. The alpha notes mention Studio warnings about "invalid cross-realm travel destinations and travel triggers that share the same starting location" ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)), and alpha's in-Studio creator guides gained examples of realm travel "without triggers" ([Alpha, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1563344169684967454)). Those guides are not in our sources. Until we test it, treat Studio as the way to set up travel points.

### Moving the party with a trigger

Triggers can move the party with [`party-realm`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-party-realm) (`set` only, a realm id) together with `party-region`, `party-location` and `party-area`. This trigger, with the v39 second realm above, validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings. On December 9 it had validated with the v38 realm on prod and beta, and on alpha with the revision 2 place layout:

```json
"trig0201": {
  "id": "trig0201",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "party-location", "operator": "equals", "value": "loc00001" },
        { "type": "action-text", "operator": "contains", "value": "sea door" }
      ],
      "effects": [
        { "type": "known-entity", "entity": "realm002", "operator": "set", "value": true },
        { "type": "party-realm", "operator": "set", "value": "realm002" },
        { "type": "party-region", "operator": "set", "value": "regn0002" },
        { "type": "party-location", "operator": "set", "value": "loc00002" },
        { "type": "party-area", "operator": "set", "value": "area0003" }
      ]
    },
    "Name": { "name": "Through the sea door" },
    "Template": {}
  }
}
```

In a round 6 prod test (December 2026, engine v38), a `party-realm` effect alone changed the party's realm, but the party stayed in a region of the old realm, at one of that region's locations. That is why the example sets all four levels. The `party-realm` condition matched the realm's id the next turn, never its name. Given a region id instead of a realm id, the effect drew `invalid-reference` ("references missing realms"), a warning only; the same on all three branches on December 15.

## Different rules in each realm

A realm has no instructions field, so per-realm behavior comes from triggers and from text the narrator already reads:

- **The realm's description.** The alpha notes say storytelling and action suggestions receive information about known realms ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)). What exactly the narrator reads from `basicInfo` is not documented.
- **A story note while the party is there.** The [`party-realm` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-party-realm) checks the party's realm by id. This trigger, with the v39 second realm, validated at both stages on all three branches on December 15, 2026, with 0 errors and 0 warnings:

```json
"trig0202": {
  "id": "trig0202",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "party-realm", "operator": "equals", "value": "realm002" }
      ],
      "effects": [
        { "type": "story", "instruction": "In the Far Reach there is no sun; light comes only from glowing moss." }
      ]
    },
    "Name": { "name": "Far Reach rules" },
    "Template": {}
  }
}
```

The `party-realm` condition has not been tested in play yet. A realm name instead of its id drew `invalid-reference` on all three branches (again on December 15). For NPCs, the [`npc-realm` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-realm) did work in a December 2026 prod test (engine v38): it matched the realm id (`realm001`) and never matched the name. The NPC record has no realm field, so the engine works out an NPC's realm from its location ([Trigger phases](trigger-phases.md)).

A recurring story note fires every matching turn and counts toward the trigger budget. Getting rules followed is covered in [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html). Wording a realm switch inside your narrator instructions ("in the Far Reach, ...") is not yet tested.

## Realm art

Region maps carry the art. The region-map generator takes the realm's id and description (`regionRealm`, `realmBasicInfo`) as inputs ([Images, uploads and approval](images-uploads.md)). We have found no image field on the `Realm` record itself. The locked realm card on the map was restyled in [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964).

## Branch differences

All three branches use the v39 layout: alpha and beta since December 9, 2026, production since December 15 (compatibility revision 9 on prod and beta, 11 on alpha that day). In v39 a realm is a place entity with a `Realm` role, and since compatibility revision 3 regions name it in `Region.parentRealm` (on revision 2 it was `Transform.parentId`). In v38 (production until December 15, 2026; beta until December 9), a realm was a `Realm` record and regions named it in `realm`. On December 15 the examples, the trigger shapes and the validator's answers to `party-realm` were the same on all three branches. Discovery reached alpha first (October 21), then beta (October 23) and prod (October 26); travel points on the map reached alpha November 4, beta November 5 and prod November 9.

## Not yet tested in play

- Whether moving into an unknown realm discovers it.
- The `party-realm` condition on the turn the party arrives.
- How travel points are defined and whether they show for trigger-based travel.
- What the narrator reads from a realm's `basicInfo`.

## Summary

- Realms sit above regions. In v39, on all three branches since December 15, 2026, `Region.parentRealm` names the realm (in v38 it was `Region.realm`). A region can also have no realm (a `place-parent` warning). A `parentRealm` that names a missing id is an error in v39; in v38 it was a warning only.
- A realm is `Realm` (empty), `Place`, `Name`, `Description` and an optional `Discovery.initialKnown` (in v38: `name`, `basicInfo` and `initialKnown`). There is no instructions field and no realm-hidden effect.
- Undiscovered realms stay hidden until a trigger reveals them with `known-entity` or the story mentions one of their regions.
- The notes describe travel points on the map; how they are defined in the world file is not in our sources. Triggers can move the party with `party-realm` plus the region, location and area effects; `party-realm` alone left the party in its old region.
- For per-realm rules, gate a story note on `party-realm` by id. `npc-realm` matches ids, never names.

**Read more:** [Places: hidden, discovered and moving](places.md), [Region maps and world maps](region-maps.md), [Trigger phases and same-turn order](trigger-phases.md), [Trigger recipes](trigger-recipes.md), [Building and saving a world through the Creator API](save-a-world.md), [Limits](limits.md).
