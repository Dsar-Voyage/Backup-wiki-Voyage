---
title: "Places: hidden, discovered and moving"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-12
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 11, 2026), area order sets the entry point, entry area field removed"
  - "Validator effect and condition lists for each branch (known-entity, location-hidden, location-image, location-move), 2026-12-08"
  - "POST /validate on each branch's starter world, draft and publish stages, prod, beta and alpha, 2026-12-08: location-move with and without x, y and region; location-hidden, known-entity and location-image with right and wrong ids; initialKnown and hidden on each place record (prod, beta) and in Discovery (alpha); a hidden location revealed by a trigger; a moving location"
  - "Validator probes of empty place components and the alpha starter world (document V39, Discovery, PlacePaths), 2026-12-08"
  - "Official alpha agent guide after compatibility revision 3 (Location.parentRegion, Transform server-managed, Location.entryAreaId), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: the starter world with Place on every place and no Transform (valid); a new location with Transform.position (spatial-edit error); a location with no parentRegion, with a missing parentRegion, and with no entryAreaId"
  - "Field survey of 2 real worlds read through each host: initialKnown on Realm, Region, Location and Faction (prod, beta), Discovery.initialKnown (alpha), 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: hidden locations (Alpha Oct 14, Beta Oct 16, Prod Oct 19), hidden realms (Alpha Oct 21, Beta Oct 23, Prod Oct 26), region discovery (Alpha Oct 28, Beta Oct 29, Prod Nov 2), location-move (Alpha Nov 7, Beta Nov 9, Prod Nov 13), Studio region reveal (Alpha Nov 20, Beta Nov 30, Prod Dec 2), compatibility revision 3 place links (Alpha Dec 9), 2026"
  - "Draft migration seen on a test world, Oct 26, 2026: known became initialKnown on NPCs, locations, factions, regions and realms"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: a known but hidden location stayed off map and journal until location-hidden false; one story mention discovered a location, a region and its realm; location-move add and set moved a ship with the party aboard"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: known-entity set false on a known location changed nothing visible"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: party-area to another location's area moved the party; party-region landed in Wilderness; party-realm changed the realm but not the region; hiding the current location was skipped; area paths gated walks; known-entity set and toggle worked next turn; a short uploads/ image link displayed; an NPC stayed assigned to a moved ship; party conditions matched ids only"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "POST /validate on beta and alpha, draft and publish, 2026-12-10: the starter world with any entry in mods, even an id that does not exist, validated a new Location with Transform.position, a Location far outside its region (warnings only), two regions in one cell and an Area with CircleCollider2D, all game-state.invariant.spatial-edit errors without it; a faction with a Transform was still refused before validation"
  - "Refresh of 2026-12-11 (UTC), after the Alpha December 10, 2026 notes: alpha's blank world is version 39, compatibility revision 4 (was 3), like beta; the agent guide did not change; the v39 starter world validated on alpha at draft and publish with 0 errors and 0 warnings; feature examples, link probes and trigger probes gave the same results as at revision 3"
summary: "How realms, regions and locations start known or hidden, how triggers reveal, check and move them, and how the V39 layout on alpha and beta stores the same flags."
---
A place can be unknown to the party, hidden from the map, or on the move. Three trigger effects and one condition control this: [`known-entity`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-known-entity) (effect and [condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-known-entity)), [`location-hidden`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-hidden) and [`location-move`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-move). Two record flags set the starting state: `initialKnown` and, on locations, `hidden`.

All shapes on this page validated at the draft and publish stages on prod, beta and alpha on December 8, 2026. Alpha changed its place layout on December 9 (compatibility revision 3), and beta moved to the same v39 layout that day ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)). The December 8 beta results are from beta's earlier v38 layout. The v39 section below says which results are from which revision and branch. Production still uses v38. Validation does not prove how a trigger plays. Where we have not tested play, we say so.

## Known and hidden are two flags

| Flag | Set in the world | Changed by a trigger | Read by a condition | Applies to |
| --- | --- | --- | --- | --- |
| Known | `initialKnown` | `known-entity` | `known-entity` | Realms, regions, locations, factions, NPCs |
| Hidden | `hidden` (locations only) | `location-hidden` | none | Locations only |

**Known** is discovery. Undiscovered realms and their maps stay hidden until players find them ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). Undiscovered regions show as fog with a "?" ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). The alpha notes add that images of undiscovered regions, locations and areas stay hidden in play, and that the narrator gets no details about undiscovered neighboring regions ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).

**Hidden** keeps a location out of normal discovery until a trigger reveals it ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956); [Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)). The alpha notes say the party's current location always stays visible.

In a December 2026 prod test, a location that was known but hidden did not appear on the map or in the journal. Setting [`location-hidden`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-hidden) to false put it in the journal. Hidden wins over known.

## Setting the starting state

On prod, and on beta before December 9, `initialKnown` is a boolean on the place record itself. The validator accepted it on `Realm`, `Region`, `Location`, `Faction` and `NPC` with no warning. On `Area` it drew `game-state.schema.unknown-field`, so areas have no known flag of their own. A string such as `"no"` failed with "Expecting boolean".

In our field survey, every location, realm and faction carried `initialKnown`, and most regions did (582 of 765). On a test world in October 2026 we saw a draft migration rename the older `known` field to `initialKnown` on NPCs, locations, factions, regions and realms. The alpha notes name `initialKnown` as the JSON field ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)). They also say new realms and regions start with Known turned off, while new locations still start known ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)). We take Studio's Known setting to be `initialKnown`, but no source says so outright. Prod and beta have no matching note about the new defaults.

`hidden` is a boolean on `Location` only. On `Region`, `Realm`, `Faction`, `Area` and `NPC` it drew `game-state.schema.unknown-field` ("may have no effect"). Neither surveyed world uses it.

If every location in a story start is hidden, the world still validates, with this warning (`game-state.invariant.invalid-choice`): "Every location in Story Start … is hidden. The starting location is visible while the party is there, but becomes hidden after they leave unless a trigger reveals it." A hidden location outside the story start drew no warning.

## Revealing a place with a trigger

This hidden, unknown location and its reveal trigger validated at the draft and publish stages on prod and beta, with no errors or warnings. The starter world's region `regn0001` holds it.

```json
"loc00002": {
  "id": "loc00002",
  "components": {
    "Location": {
      "name": "Smugglers' Cove",
      "basicInfo": "A sea cave reached only at low tide.",
      "x": 30,
      "y": 30,
      "region": "regn0001",
      "areas": {},
      "hidden": true,
      "initialKnown": false
    }
  }
},
"plcs0001": {
  "id": "plcs0001",
  "components": {
    "TriggerDefinition": {
      "name": "Reveal the cove",
      "recurring": false,
      "conditions": [
        { "type": "story", "query": "Someone tells the party where the smugglers hide their boats." }
      ],
      "effects": [
        { "type": "location-hidden", "location": "loc00002", "operator": "set", "value": false },
        { "type": "known-entity", "entity": "loc00002", "operator": "set", "value": true }
      ]
    },
    "Template": {}
  }
}
```

The v39 version of the same location, for alpha and beta, is under [On alpha (V39)](#on-alpha-v39). The trigger is the same on all three branches.

### The two effects

| Effect | Fields | Notes from our probes |
| --- | --- | --- |
| `location-hidden` | `location`, `operator` (`set` or `toggle`), optional `value` (boolean) | `toggle` with no `value` validated. A region or area id drew `game-state.invariant.invalid-reference` ("references missing locations"). |
| `known-entity` | `entity`, `operator` (`set` or `toggle`), optional `value` (boolean) | Accepts NPC, faction, realm, region and location ids. An area id drew `game-state.invariant.invalid-reference` ("references missing known NPCs, factions, realms, regions, or locations"). |

Both bad-id cases are warnings, not errors: the world still validated. Check your warnings, because the effect points at nothing.

There is no `region-hidden`, `realm-hidden` or `area-hidden` effect, and no `location-hidden` condition. All of them failed as unknown types on every branch. For realms and regions, `known-entity` is the only trigger control. In round 6 (December 2026, prod), `known-entity` `set` true made a faction and an NPC known, `toggle` made an unknown location known, and `toggle` on a known, visited location left it known. Conditions in the same turn still saw the old value. In an earlier December 2026 prod test, `known-entity` `set` false on a location the party had already seen changed nothing visible: it stayed in the journal. To take a location away, use `location-hidden` instead.

### Checking discovery

The `known-entity` condition takes `entity`, `operator` (`equals` or `notEquals`) and a boolean `value`. It accepts the same ids as the effect. This condition validated on all three branches:

```json
{ "type": "known-entity", "entity": "regn0001", "operator": "equals", "value": true }
```

### Discovery without a trigger

The notes describe other ways a place becomes known. A December 2026 prod test checked mentions, one question each:

- An undiscovered location named in the story ("whether they know Fellwatch Cairn", and the crew confirmed it) appeared on the map and in the journal.
- An undiscovered region and its realm named in the story were discovered. The realm list then showed the realm as "Known, Heard of, not visited".
- A location the story never named, inside a region that had just been discovered, stayed undiscovered.
- Moving a location into an undiscovered region (the party was aboard) made that region known.

What the notes say:

- Regions and their realms are discovered when the narrator mentions them in the story ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). On alpha it is the latest story message, and the realm is discovered even when the region was already known ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).
- In-game Studio can reveal an undiscovered region on the party map ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). The alpha note adds that this does not reveal the region's locations or move the party ([Alpha, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615)).
- The notes do not say that mentioning a location discovers it. For a location you want found at a story beat, a trigger is the documented route.

For NPCs: premade NPCs that begin undiscovered appear in the journal after their first encounter ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)), and in our live play unknown NPCs were revealed when the party met them. Quests no longer mention factions the party has not discovered ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)).

How undiscovered regions look on the map is covered in [Region maps](region-maps.md#undiscovered-regions).

## Moving a location

`location-move` moves a location around the map or into another region, for example a traveling ship ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). The alpha notes add that its areas stay attached and that parties and NPCs inside move with it ([Alpha, November 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1568712418807382127)). In a round 6 prod test, an NPC who was not in the party stayed assigned to a ship's location and area after `add` moved the ship from 40, 40 to 47, 37; its region did not change. In a December 2026 prod test, `add` 5 to `x` moved a ship from x 40 to 45, and again to 50 with the party aboard; the party stayed aboard. A `set` with another `region` and new `x` and `y` moved the ship into that region with the party still aboard, and the map then showed the new region. Coordinates are local to the region: the validator warns `invalid-map` when a location is more than 50 units from the region's center.

The validator's own description of the effect is cut short, so we probed it field by field:

| Field | Required | What the validator accepted |
| --- | --- | --- |
| `location` | yes | A location id. A region or area id drew the "references missing locations" warning. |
| `operator` | yes | `set` (absolute position, per the notes) or `add` (offset). `subtract` failed. |
| `x`, `y` | at least one of `x`, `y`, `region` | Numbers. `"5"` as a string failed. |
| `region` | (see above) | A region id. A missing region drew "references missing regions" as a warning. |

With none of `x`, `y` and `region`, the effect failed with `game-state.schema.invalid-value`. `x` alone, `y` alone, `region` alone and all three together each validated, with `set` or `add`. `z` is not a field: it drew `game-state.schema.unknown-field`. The notes do not say what `add` does with a `region`.

These two triggers validated at the draft and publish stages on all three branches, with no warnings. The first nudges the starter location one unit east each time it fires. The second docks it in a region at a fixed point once that region is known.

```json
"plcs0002": {
  "id": "plcs0002",
  "components": {
    "TriggerDefinition": {
      "name": "The ship sails east",
      "recurring": true,
      "conditions": [
        { "type": "story", "query": "The ship weighs anchor and sails on." }
      ],
      "effects": [
        { "type": "location-move", "location": "loc00001", "operator": "add", "x": 1 }
      ]
    },
    "Template": {}
  }
},
"plcs0003": {
  "id": "plcs0003",
  "components": {
    "TriggerDefinition": {
      "name": "The ship docks at the coast",
      "recurring": false,
      "conditions": [
        { "type": "known-entity", "entity": "regn0001", "operator": "equals", "value": true },
        { "type": "story", "query": "The ship reaches the Saltmarsh Coast." }
      ],
      "effects": [
        { "type": "location-move", "location": "loc00001", "operator": "set", "region": "regn0001", "x": 5, "y": 5 }
      ]
    },
    "Template": {}
  }
}
```

The alpha note's example names the location by its display name. A `location` value that is not a location id drew the "references missing locations" warning in our probes, so use the id.

There is no `region-move` or `area-move` effect. Both failed as unknown types. To move NPCs onto the scene strip, use `npc-placement`; see [The scene strip and NPC placement](scene-strip.md).

## Moving the party with triggers

Round 6 tests on prod (December 2026) tried each party effect alone:

| Effect | What happened |
| --- | --- |
| `party-area` set to an area of another location | The party traveled there with a travel card. A party member came along, and the scene cast changed. |
| `party-region` | The party landed in the region with location and area both shown as "Wilderness". |
| `party-realm` | The realm changed, but the region did not: the party stayed in a region of the old realm, at one of its locations. Set the region, location and area too. |
| `party-location`, with `party-area` | The header switched to the new place at once. In one case it did so during a travel encounter while the story stayed on the road. Party members followed and an NPC outside the party stayed behind. |
| `location-hidden` `toggle` on the location the party stood in | Skipped, with the log line "skipped hiding the party's current location". The party stayed. |

Inside a location, a walk to an area its paths list worked. A walk to an area no path listed did not: the area stayed the same, and the story said the door was locked. The `party-location`, `party-area`, `party-region` and `party-realm` conditions matched ids in every case and never names; the names also warn at validation.

## Changing a place's image

`location-image` sets a location's image, or an area's with the optional `area` field: `location`, `operator: "set"`, `value`. Link rules and display settings are in [Region maps](region-maps.md#location-and-area-art-in-play), and a night-image example is in [Time and the clock](time-and-clock.md#example-triggers). Our probes added two cases:

- An empty or off-site `value` failed with `game-state.invariant.trigger-location-image-url`: "location-image must use an official Latitude image-hosting URL."
- A short `uploads/<uid>/<file>` value validated. In a round 6 prod test it was stored as the full `https://images.aidungeon.com/user_content/...` link and showed as the location's card and background image.
- An `area` that is not in that location failed with `game-state.invariant.trigger-location-image-area` ("Area … not found in location …"). A region id as `location` drew the "references missing locations" warning.

## On alpha (V39)

This section now applies to beta too. Beta moved to the v39 layout on December 9, 2026 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)). In our December 10 refreshes, beta's blank world moved from compatibility revision 3 to revision 4 (alpha's followed in our refresh of December 11, UTC, and the v39 starter world still validated there at both stages), its agent guide matched alpha's, and the v39 starter world validated on beta at both stages. The place mistakes gave the same answers on beta (revision 4) as on alpha (revision 3). If your world lists a mod, the validator skips the place position checks; see [Region maps](region-maps.md#on-alpha-v39). The results below are from alpha unless they say beta. Production still uses the v38 layout.

Alpha's blank world is document version 39 (`heroesVersion` 39). It stores each place as one entity built from shared components. Since compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), a location names its region in `Location.parentRegion`, and the server manages `Transform`. The component table and a full region example are in [Region maps: On alpha (v39)](region-maps.md#on-alpha-v39). Alpha's validator also knows scene components (`Scene`, `Camera`, `Image` and others); see [Scene objects](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html). For this page, two components matter:

- **`Discovery`** holds `initialKnown` and `hidden`, both booleans. The alpha starter world puts `Discovery` on the realm, region, location and faction. It is optional: on revision 2, the location and region validated without it.
- **`PlacePaths`** holds `placeIds`, the places an area connects to. On revision 2 (December 8), an empty `PlacePaths` component failed ("Expecting Array<string>"), and an id that is not a place failed with `game-state.entity.invariant` ("Expected … to reference an entity with Place"). We have not rerun those two cases on revision 3.

The location from the reveal example looks like this on alpha in the revision 3 shape. Leave `Transform` out of a new location: on revision 3, a new location carrying `Transform.position` failed with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."), and leaving it out validated. A location with no `entryAreaId` validated too. We have not validated this exact record on revision 3; it follows the shape of the revision 3 starter location, which validated at the draft stage. On revision 2 (December 8), the same location with a `Transform` naming its region in `parentId` validated with the reveal trigger at the draft and publish stages.

```json
"loc00002": {
  "id": "loc00002",
  "components": {
    "Location": { "parentRegion": "regn0001" },
    "Place": {},
    "Name": { "name": "Smugglers' Cove" },
    "Description": { "text": "A sea cave reached only at low tide." },
    "Discovery": { "initialKnown": false, "hidden": true }
  }
}
```

Per the [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369) notes (not tested by us yet), the order of a location's areas decides where players enter it, and the Studio JSON editor no longer has a separate entry area field. A world needs a Location before you can add an Area, in Studio and in the live State Editor.

What the alpha validator did differently on revision 2 (December 8; not rerun on revision 3):

- `Discovery.hidden` on a region, realm, area, faction or NPC validated with no warning. On prod, `hidden` is only known on `Location`. This shows the schema allows it, not that the engine uses it.
- `Discovery` on an area or an NPC validated too.
- `hidden: true` on the story start's only location drew the same `invalid-choice` warning as on prod.
- Putting the old `initialKnown` inside `Location` failed: "Expecting LocationRole", plus an unknown-field warning. Move it to `Discovery`.
- There is no `Hidden` component ("Unknown component: Hidden"), and `hidden` on `Place` is an unknown field.

On revision 2, the trigger effects and the condition had the same shapes, the same warnings and the same errors on alpha as on prod and beta. The agent guide says locations expose `Transform.position.x` and `.y`, and the December 9 notes say moving a location on the Studio map updates its settings. Neither says whether `location-move` on alpha writes `Transform.position` or `Location.parentRegion`; we have not checked a save.

## Branch differences

| | Production | Beta | Alpha |
| --- | --- | --- | --- |
| Document version | 38 | 39 since December 9 (38 before) | 39 |
| Starting known flag | `initialKnown` on Realm, Region, Location, Faction, NPC | `Discovery.initialKnown` since December 9 | `Discovery.initialKnown` |
| Starting hidden flag | `Location.hidden` | The `Discovery` component since December 9; `hidden` in it not yet probed on beta | `Discovery.hidden` |
| `initialKnown` on an Area | unknown-field warning | unknown-field warning on v38 (December 8); not rerun on v39 | `Discovery` on an Area validates |
| `known-entity`, `location-hidden`, `location-move`, `location-image` | Same shapes and messages | Same | Same |
| Hidden locations announced | [October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956) | [October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1560754365873127505) | [October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803) |
| Undiscovered realms stay hidden | [October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067) | [October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1563307165496770641) | [October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700) |
| Regions discovered by mention | [November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246) | [October 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1565491686082216067) | [October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375) |
| `location-move` announced | [November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936) | [November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1569501425837285398) | [November 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1568712418807382127) |
| Studio reveals a region | [December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) | [November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614) | [November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615) |
| New realms and regions start unknown | no note | no note | [October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375) |

## Don't confuse these

- **`hiddenInfo` and `Secrets`** are hidden text about a place, not visibility. See [Region maps](region-maps.md#what-a-region-holds).
- **`Archived`** is a server-managed marker the agent guide gives for hidden entities. The guide does not link it to hidden locations. See [Working with the v38 entity format](v38-entities.md#entity-structure).
- **The party's location** changes with `party-location`, `party-region`, `party-realm` and `party-area` effects. Moving a location moves the place itself. See [Moving the party with triggers](#moving-the-party-with-triggers).

## Summary

- Known (discovery) and hidden (kept off the map) are separate flags. `known-entity` sets and checks known on realms, regions, locations, factions and NPCs. `location-hidden` sets hidden on locations only, and no condition reads it.
- Prod stores the starting flags as `initialKnown` on each record and `hidden` on `Location`. Alpha and beta (V39) store both in a `Discovery` component.
- A story start whose locations are all hidden validates with a warning: the start location becomes hidden once the party leaves unless a trigger reveals it.
- `location-move` needs `location`, `operator` (`set` or `add`) and at least one of `x`, `y` or `region`. The notes say areas, parties and NPCs move with the location.
- Wrong ids in these effects are warnings, not errors, so read the validator's warnings.
- In play, one story mention discovered an undiscovered location, region and realm. A hidden location stays off the map and journal even when known. A moved location carries a party that is aboard.
- `location-hidden` will not hide the location the party is in. `party-realm` alone does not move the party into that realm's regions. Party conditions match ids only.

**Read more:** [Realms: parallel worlds and realm travel](realms.md), [Region maps and world maps](region-maps.md), [The scene strip and NPC placement](scene-strip.md), [Working with the v38 entity format](v38-entities.md), [Time and the clock](time-and-clock.md), [Scene objects and the story header](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html), [Trigger recipes](trigger-recipes.md), [Areas without a location](orphan-areas.md).
