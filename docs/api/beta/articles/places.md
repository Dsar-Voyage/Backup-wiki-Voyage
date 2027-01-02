---
title: "Places: hidden, discovered and moving"
section: guides
branches: [prod, beta, alpha]
verified: 2027-01-02
evidence:
  - "POST /validate on alpha (v39, compatibility revision 28), draft and publish, 2026-12-21: locationSettings.imageVariants, Location and Area outdoor and imageVariants, the two location-image-variant effects, every condition type inside a variant, and each length and count limit; prod and beta answer the setting with an unknown-field warning"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 21, 2026)"
  - "POST /validate on prod, beta and alpha, 2026-12-15 (prod and beta at v39 compatibility revision 9, alpha at revision 11), inside the full starter world: the v39 hidden location with its reveal trigger, the location alone, the known-entity condition and the two location-move triggers were valid with 0 errors and 0 warnings at draft and publish on all three (24 runs); the v38 location failed at draft on all three (6 errors: Expecting LocationRole, Location requires Place); 30 effect, condition and Discovery probes at draft gave the same answers on all three branches (Discovery.hidden outside a Location and Discovery on an Area or NPC failed with game-state.invariant.spatial-edit unless the world listed a mod; NPC.initialKnown validated); nothing was saved"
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
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), area records in Studio (first area is the arrival point, deleting a location deletes its areas), paths to a specific area, starting elevation, moving places on the Studio map; Beta (Dec 9) and Alpha (Dec 7 and Dec 9) list the same"
  - "POST /validate on the starter world, draft, 2026-12-21 (prod at v39 revision 14, beta at 24, alpha at 28; nothing saved): a FactionPresence id and a PlacePaths id that do not exist (error on prod, warning on beta and alpha; the path case also at publish), FactionPresence on a region, an area and a realm"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 17, 2026) and Beta (Dec 21, 2026), broken faction and path links warn instead of blocking"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world of each branch, draft, 2026-12-27 (prod v39.24, beta v39.30, alpha v39.33), nothing saved: Discovery on an area, a location and a region with initialKnown and hidden, each true and false"
  - "POST /validate on prod (v39.24), beta (v39.30) and alpha (v39.33), 2026-12-27, nothing saved: locationSettings.imageVariants, outdoor and imageVariants on a location and an area, both location-image-variant effects, every condition type inside a variant and each limit; beta and alpha gave the same answers"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2027-01-02, nothing saved: location-move, location-hidden, known-entity and location-image with wrong, blank and missing values, moves far outside the region, and image links from 510 to 5,000 characters"
summary: "How realms, regions and locations start known or hidden, how triggers reveal, check and move them, and how the V39 layout, on all three branches since December 15, 2026, stores the same flags."
---
A place can be unknown to the party, hidden from the map, or on the move. Three trigger effects and one condition control this: [`known-entity`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-known-entity) (effect and [condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-known-entity)), [`location-hidden`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-hidden) and [`location-move`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-move). Two record flags set the starting state: `initialKnown` and, on locations, `hidden`.

All three branches now store places in the v39 layout: alpha and beta since December 9, 2026 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), production since December 15, when its blank world read as version 39, compatibility revision 9, like beta's (alpha's was revision 11). On December 15 every JSON example on this page validated in its v39 form at the draft and publish stages on prod, beta and alpha, with 0 errors and 0 warnings. The v38 shapes (production until December 15, 2026; beta until December 9) are kept as history and labeled; they fail on every branch now. Our in-play tests ran on production's v38 engine in early December, before the switch, and we have not repeated them on v39. Validation does not prove how a trigger plays. Where we have not tested play, we say so.

## Known and hidden are two flags

| Flag | Set in the world | Changed by a trigger | Read by a condition | Applies to |
| --- | --- | --- | --- | --- |
| Known | `Discovery.initialKnown`; on NPCs, `NPC.initialKnown` (`Discovery.initialKnown` on alpha since December 22 and on beta since December 24 (revision 30); v38: `initialKnown` on each record) | `known-entity` | `known-entity` | Realms, regions, locations, factions, NPCs |
| Hidden | `Discovery.hidden` on locations only (v38: `Location.hidden`) | `location-hidden` | none | Locations only |

**Known** is discovery. Undiscovered realms and their maps stay hidden until players find them ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). Undiscovered regions show as fog with a "?" ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). The alpha notes add that images of undiscovered regions, locations and areas stay hidden in play, and that the narrator gets no details about undiscovered neighboring regions ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).

**Hidden** keeps a location out of normal discovery until a trigger reveals it ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956); [Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)). The alpha notes say the party's current location always stays visible.

In a December 2026 prod test (engine v38), a location that was known but hidden did not appear on the map or in the journal. Setting [`location-hidden`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-hidden) to false put it in the journal. Hidden wins over known.

## Setting the starting state

In v39 (all three branches since December 15, 2026), realms, regions, locations and factions keep `initialKnown` in a `Discovery` component, and NPCs keep it on the `NPC` component. Locations also keep `hidden` in `Discovery`. On December 15 the validator gave the same answers on prod, beta and alpha:

- `Discovery.initialKnown` on a realm, region, location or faction, and `NPC.initialKnown` on an NPC, validated with no warning. A string such as `"no"` failed with "Expecting boolean".
- Areas: on December 15 `Discovery` on an area failed with `game-state.invariant.spatial-edit` ("Discovery.initialKnown is managed by the game for this entity."). On December 27 `initialKnown` alone, `true` or `false`, validated on an area on all three branches; `hidden` still failed. We have not tested whether it does anything in play. `Discovery` on an NPC failed on December 15 too. That changed on alpha on December 22, 2026, and on beta since December 24 (revision 30): NPCs keep `initialKnown` in `Discovery` there too, and `NPC.initialKnown` draws an unknown-field warning ([NPC fields on alpha](npc-records.md#on-alpha-npc-fields-are-components)). `initialKnown` inside `Area` failed with "Expecting AreaRole".
- `Discovery.hidden` works on locations only. On a region, realm or faction it failed with `game-state.invariant.spatial-edit` ("Discovery.hidden is managed by the game for this entity."), even with the value `false`. A world that lists a mod skips this check; see [On alpha (V39)](#on-alpha-v39).

In v38 (production until December 15, 2026; beta until December 9), `initialKnown` was a boolean on the place record itself. The validator accepted it on `Realm`, `Region`, `Location`, `Faction` and `NPC` with no warning. On `Area` it drew `game-state.schema.unknown-field`. A string such as `"no"` failed with "Expecting boolean".

In our field survey (worlds read before the switch), every location, realm and faction carried `initialKnown`, and most regions did (582 of 765). On a test world in October 2026 we saw a draft migration rename the older `known` field to `initialKnown` on NPCs, locations, factions, regions and realms. The alpha notes name `initialKnown` as the JSON field ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)). They also say new realms and regions start with Known turned off, while new locations still start known ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)). We take Studio's Known setting to be `initialKnown`, but no source says so outright. Prod and beta have no matching note about the new defaults.

In v38, `hidden` was a boolean on `Location` only. On `Region`, `Realm`, `Faction`, `Area` and `NPC` it drew `game-state.schema.unknown-field` ("may have no effect"). Neither surveyed world uses it.

If every location in a story start is hidden, the world still validates, with this warning (`game-state.invariant.invalid-choice`; the same on prod, beta and alpha on December 15, with `Discovery.hidden` on the starter location): "Every location in Story Start … is hidden. The starting location is visible while the party is there, but becomes hidden after they leave unless a trigger reveals it." A hidden location outside the story start drew no warning.

## Revealing a place with a trigger

This hidden, unknown location and its reveal trigger validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with no errors or warnings. The starter world's region `regn0001` holds it. The location has no `Transform` and no area; the server manages `Transform` (see [On alpha (V39)](#on-alpha-v39)).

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
},
"plcs0001": {
  "id": "plcs0001",
  "components": {
    "TriggerDefinition": {
      "recurring": false,
      "conditions": [
        { "type": "story", "query": "Someone tells the party where the smugglers hide their boats." }
      ],
      "effects": [
        { "type": "location-hidden", "location": "loc00002", "operator": "set", "value": false },
        { "type": "known-entity", "entity": "loc00002", "operator": "set", "value": true }
      ]
    },
    "Name": { "name": "Reveal the cove" },
    "Template": {}
  }
}
```

**v38 layout (production until December 15, 2026; beta until December 9): the same location**
In v38 the location carried its own name, text, coordinates, region and flags. This record, with the same trigger, validated at the draft and publish stages on prod and beta on December 8, 2026. On December 15 it failed at draft on prod, beta and alpha with `game-state.schema.invalid-value` ("Expecting LocationRole …") and `game-state.entity.invariant` errors such as "Location requires Place." Keep it only to read old files.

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
}
```

The trigger is the same in both layouts.

### The two effects

| Effect | Fields | Notes from our probes |
| --- | --- | --- |
| `location-hidden` | `location`, `operator` (`set` or `toggle`), optional `value` (boolean) | `toggle` with no `value` validated. A region or area id drew `game-state.invariant.invalid-reference` ("references missing locations"). |
| `known-entity` | `entity`, `operator` (`set` or `toggle`), optional `value` (boolean) | Accepts NPC, faction, realm, region and location ids. An area id drew `game-state.invariant.invalid-reference` ("references missing known NPCs, factions, realms, regions, or locations"). |

Both bad-id cases are warnings, not errors: the world still validated. Check your warnings, because the effect points at nothing. These probes gave the same answers on prod, beta and alpha on December 15, 2026.

There is no `region-hidden`, `realm-hidden` or `area-hidden` effect, and no `location-hidden` condition. All of them failed as unknown types on every branch (on December 15 we re-ran `region-hidden` and the `location-hidden` condition: both failed with `game-state.schema.invalid-value` on all three). For realms and regions, `known-entity` is the only trigger control. In round 6 (December 2026, prod, engine v38), `known-entity` `set` true made a faction and an NPC known, `toggle` made an unknown location known, and `toggle` on a known, visited location left it known. Conditions in the same turn still saw the old value. In an earlier December 2026 prod test, `known-entity` `set` false on a location the party had already seen changed nothing visible: it stayed in the journal. To take a location away, use `location-hidden` instead.

### Checking discovery

The `known-entity` condition takes `entity`, `operator` (`equals` or `notEquals`) and a boolean `value`. It accepts the same ids as the effect. This condition, in a trigger, validated at the draft and publish stages on all three branches on December 15, 2026:

```json
{ "type": "known-entity", "entity": "regn0001", "operator": "equals", "value": true }
```

### Discovery without a trigger

The notes describe other ways a place becomes known. A December 2026 prod test (engine v38) checked mentions, one question each:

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

`location-move` moves a location around the map or into another region, for example a traveling ship ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). The alpha notes add that its areas stay attached and that parties and NPCs inside move with it ([Alpha, November 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1568712418807382127)). In a round 6 prod test (engine v38), an NPC who was not in the party stayed assigned to a ship's location and area after `add` moved the ship from 40, 40 to 47, 37; its region did not change. In a December 2026 prod test, `add` 5 to `x` moved a ship from x 40 to 45, and again to 50 with the party aboard; the party stayed aboard. A `set` with another `region` and new `x` and `y` moved the ship into that region with the party still aboard, and the map then showed the new region. Coordinates are local to the region. In v38 the validator warned `invalid-map` when a location's `x` or `y` was more than 50 units from the region's center; in v39, on December 15, a location at `Transform.position` 400, 400 drew the same code on all three branches ("x 400 is outside the containing region's bounds.").

The validator's own description of the effect is cut short, so we probed it field by field:

| Field | Required | What the validator accepted |
| --- | --- | --- |
| `location` | yes | A location id. A region or area id drew the "references missing locations" warning. |
| `operator` | yes | `set` (absolute position, per the notes) or `add` (offset). `subtract` failed. |
| `x`, `y` | at least one of `x`, `y`, `region` | Numbers. `"5"` as a string failed. |
| `region` | (see above) | A region id. A missing region drew "references missing regions" as a warning. |

With none of `x`, `y` and `region`, the effect failed with `game-state.schema.invalid-value`. `x` alone, `y` alone, `region` alone and all three together each validated, with `set` or `add`. `z` is not a field: it drew `game-state.schema.unknown-field`. The notes do not say what `add` does with a `region`. The validator does not check where a move ends: `x` 400 and even 1,000,000 passed the publish stage with no message (January 2, 2027, production and alpha), although a location record placed at 400 draws `invalid-map`. Work out the region's bounds yourself. On December 15, 2026 the missing-field, `subtract`, string, `z` and bad-id probes gave the same answers on prod, beta and alpha.

These two triggers validated at the draft and publish stages on all three branches on December 8 and again on December 15, 2026, with no warnings. The first nudges the starter location one unit east each time it fires. The second docks it in a region at a fixed point once that region is known.

```json
"plcs0002": {
  "id": "plcs0002",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "story", "query": "The ship weighs anchor and sails on." }
      ],
      "effects": [
        { "type": "location-move", "location": "loc00001", "operator": "add", "x": 1 }
      ]
    },
    "Name": { "name": "The ship sails east" },
    "Template": {}
  }
},
"plcs0003": {
  "id": "plcs0003",
  "components": {
    "TriggerDefinition": {
      "recurring": false,
      "conditions": [
        { "type": "known-entity", "entity": "regn0001", "operator": "equals", "value": true },
        { "type": "story", "query": "The ship reaches the Saltmarsh Coast." }
      ],
      "effects": [
        { "type": "location-move", "location": "loc00001", "operator": "set", "region": "regn0001", "x": 5, "y": 5 }
      ]
    },
    "Name": { "name": "The ship docks at the coast" },
    "Template": {}
  }
}
```

The alpha note's example names the location by its display name. A `location` value that is not a location id drew the "references missing locations" warning in our probes, so use the id.

There is no `region-move` or `area-move` effect. Both failed as unknown types (`region-move` again on all three branches on December 15). To move NPCs onto the scene strip, use `npc-placement`; see [The scene strip and NPC placement](scene-strip.md).

## Moving the party with triggers

Round 6 tests on prod (December 2026, engine v38) tried each party effect alone:

| Effect | What happened |
| --- | --- |
| `party-area` set to an area of another location | The party traveled there with a travel card. A party member came along, and the scene cast changed. |
| `party-region` | The party landed in the region with location and area both shown as "Wilderness". |
| `party-realm` | The realm changed, but the region did not: the party stayed in a region of the old realm, at one of its locations. Set the region, location and area too. |
| `party-location`, with `party-area` | The header switched to the new place at once. In one case it did so during a travel encounter while the story stayed on the road. Party members followed and an NPC outside the party stayed behind. |
| `location-hidden` `toggle` on the location the party stood in | Skipped, with the log line "skipped hiding the party's current location". The party stayed. |

Inside a location, a walk to an area its paths list worked. A walk to an area no path listed did not: the area stayed the same, and the story said the door was locked. The `party-location`, `party-area`, `party-region` and `party-realm` conditions matched ids in every case and never names; the names also warn at validation.

## Changing a place's image

`location-image` sets a location's image, or an area's with the optional `area` field: `location`, `operator: "set"`, `value`. Link rules and display settings are in [Region maps](region-maps.md#location-and-area-art-in-play), and a night-image example is in [Time and the clock](time-and-clock.md#example-triggers). Our probes added these cases; on December 15, 2026 the empty, off-site, short-link and wrong-area cases gave the same answers on prod, beta and alpha at the draft stage:

- An empty or off-site `value` failed with `game-state.invariant.trigger-location-image-url`: "location-image must use an official Latitude image-hosting URL."
- A short `uploads/<uid>/<file>` value validated. In a round 6 prod test (engine v38) it was stored as the full `https://images.aidungeon.com/user_content/...` link and showed as the location's card and background image.
- An `area` that is empty or not in that location failed with `game-state.invariant.trigger-location-image-area` ("Area … not found in location …"). A region id as `location` drew the "references missing locations" warning.
- A very long link fails only at publish. The limit is in [Limits](limits.md).

### Location art that changes (alpha and beta)

Alpha can switch a place's picture with the time of day and the story ([Alpha, December 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-cf4b8226797d)). In Studio this is Location Settings > Image Variants. Beta's validator accepts the same fields and effects since at least December 27, 2026, with no beta patch note. Production does not have it yet: there both trigger effects fail, and `imageVariants` in `locationSettings` drew the warning "Unknown field 'imageVariants' is not defined by the current GameState schema and may have no effect."

`day` and `night` are built in. Define any others in `locationSettings.imageVariants`, a list of at most 12:

| Field | Value |
| --- | --- |
| `key` | Required. Lowercase letters, numbers, `-` or `_`, at most 40 characters, used once |
| `name` | Required, at most 60 characters |
| `enabled` | `true` or `false` |
| `scope` | `outdoor` or `all` |
| `match` | `all` or `any` |
| `timeOfDay` | A list of `dawn`, `morning`, `noon`, `afternoon`, `evening`, `night`, `midnight` |
| `conditions` | At most 8 trigger conditions, from the short list below |
| `description` | At most 240 characters; at most 6 enabled variants can have one |
| `promptGuidance` | At most 500 characters |

A `Location` and an `Area` each take two optional fields: `outdoor` (true or false), and `imageVariants`, keyed by variant. Each entry can hold `mode` (`auto`, `manual` or `disabled`), `imageUrl`, and a `promptGuidance` of at most 300 characters. The notes call the three modes Auto, Custom image and Off.

This validated on alpha, and on December 27 on beta too, at draft and publish with no errors or warnings. In `locationSettings`:

```json
"imageVariants": [
  { "key": "storm", "name": "Storm", "scope": "outdoor", "match": "any",
    "description": "Heavy rain and dark clouds.",
    "promptGuidance": "Rain-soaked stone, lightning, low light." }
]
```

on the location:

```json
"outdoor": true,
"imageVariants": {
  "storm": { "mode": "auto", "promptGuidance": "Waves over the harbor wall." },
  "night": { "mode": "disabled" }
}
```

and as a trigger effect:

```json
{ "type": "location-image-variant-set", "variantKey": "storm" }
```

`location-image-variant-clear` takes no other field.

What the validator checks:

- **Rules read the shared world only.** `conditions` accepts `day`, `game-tick`, `time-of-day`, `party-area`, `party-location`, `party-region`, `party-realm`, `quest-status`, `story-start`, `read-array`, `read-boolean`, `read-number` and `read-string`. `narrative-event-status` was refused only because our test had no such event. The other 24 types, including `story`, `action` and every NPC and player condition, failed with "rules read the shared world, not story text, AI judgement or one player. Use the variant's description instead."
- A variant with no rules and no description draws a warning: it "shows only while a trigger sets it."
- `mode: "manual"` with no `imageUrl` is an error: "Choose an image, or set this variant back to Auto."
- A custom `imageUrl` must be hosted by Voyage: "Upload the image to Studio; only images hosted by Voyage can be shown."
- A trigger that sets an undefined variant is an error. The same key on a location is only a warning, and the setting is ignored.

Per the notes, making new variant pictures during play is a separate, experimental host setting (Usage and AI > Locations). It is off by default, costs Usage or Credits, and is limited to 12 new images per game and 30 per host each day. Existing and creator-provided pictures are free. We have not tested any of this in play.

## On alpha (V39)

This section now applies to all three branches. Alpha and beta moved to the v39 layout on December 9, 2026 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), and production followed on December 15: that day its blank world read as version 39, compatibility revision 9, like beta's (alpha's was revision 11), its agent guide and OpenAPI contract matched beta's, and its validator checked v39. On December 15 the examples and probes below gave the same answers on prod, beta and alpha. If your world lists a mod, the validator skips some place checks; see [Region maps](region-maps.md#on-alpha-v39). Earlier results say which revision and branch they come from: in our December 10 refreshes beta's blank world moved from compatibility revision 3 to revision 4 (alpha's followed on December 11, UTC), and the place mistakes gave the same answers on beta (revision 4) as on alpha (revision 3).

Every branch's blank world is now document version 39 (`heroesVersion` 39). It stores each place as one entity built from shared components. Since compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), a location names its region in `Location.parentRegion`, and the agent guide marks `Transform` as server-managed. The component table and a full region example are in [Region maps: On alpha (v39)](region-maps.md#on-alpha-v39). Alpha's validator also knows scene components (`Scene`, `Camera`, `Image` and others); see [Scene objects](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html). For this page, two components matter:

- **`Discovery`** holds `initialKnown` and `hidden`, both booleans. The starter world of each branch puts `Discovery` on the realm, region, location and faction. It is optional: on revision 2, the location and region validated without it. On an area only `initialKnown` validates (December 27, 2026); NPCs differ by branch (see [Setting the starting state](#setting-the-starting-state)).
- **`PlacePaths`** holds `placeIds`, the places an area connects to. On December 15, on all three branches, an empty `PlacePaths` component failed ("Expecting Array<string> … but instead got: undefined"), and an NPC id in `placeIds` failed with `game-state.entity.invariant` (`"npc00001" is not a Place. Choose an existing Place or remove this reference.`). On revision 2 (December 8) that second message read "Expected … to reference an entity with Place". An id that does not exist is only a warning on all three branches at draft and publish (checked December 23; production still gave an error before its December 22 release): `"nope0001" does not exist. Choose an existing Place or remove this reference.` The notes say broken path links no longer block playtesting or publishing ([Alpha, December 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-354e77f5d0e0); [Beta, December 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-e41416524e65)).

The reveal example at the top of the page is in this shape. Leave `Transform` out of a new location: the agent guide marks it server-managed and lists it as required on a Location, yet a new location without it validated with 0 errors and 0 warnings, alone and with the reveal trigger, at draft and publish on all three branches on December 15. A location with no `entryAreaId` validated too. On revision 3 (December 9), a new location carrying `Transform.position` failed with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). On December 15 the same probe validated on all three branches; see [Region maps](region-maps.md#on-alpha-v39). On revision 2 (December 8), the location with a `Transform` naming its region in `parentId` validated with the reveal trigger at the draft and publish stages.

Per the [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369) notes (not tested by us yet), the order of a location's areas decides where players enter it, and the Studio JSON editor no longer has a separate entry area field. A world needs a Location before you can add an Area, in Studio and in the live State Editor.

Studio now gives areas their own records. The notes say the first area of a location is where the party arrives, so put that area first, and that deleting a location also deletes its areas ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Paths that lead to a specific area take the party straight there, and a new game starts at the elevation set for its starting area ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). We have not tested these in play.

What the validator said about the flags on December 15, 2026, the same on prod, beta and alpha at the draft stage:

- `Discovery.hidden` on a region, realm or faction failed with `game-state.invariant.spatial-edit` ("Discovery.hidden is managed by the game for this entity.") at draft and publish; the value `false` failed too. On alpha's revision 2 (December 8) it had validated with no warning.
- `Discovery` on an area or an NPC failed the same way ("Discovery.initialKnown is managed by the game for this entity."). Since at least December 27, `initialKnown` alone validates on an area. On revision 2 it had validated. NPCs keep `initialKnown` on the `NPC` component.
- With any entry in `mods`, `Discovery.hidden` on a region and `Discovery` on an area validated with no diagnostic. A 0-error result for such a world does not show that a save keeps them.
- `Discovery.hidden: true` on the story start's only location drew the `invalid-choice` warning quoted above.
- Putting the old `initialKnown` inside `Location` failed: "Expecting LocationRole", plus an unknown-field warning. Move it to `Discovery`.
- There is no `Hidden` component ("Unknown component: Hidden"), and `hidden` on `Place` is an unknown field (a warning).

On December 15, the trigger effects and the condition had the same shapes, the same warnings and the same errors on all three branches. The agent guide says locations expose `Transform.position.x` and `.y`, and the notes say moving a location on the Studio map updates its settings ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Neither says whether `location-move` in v39 writes `Transform.position` or `Location.parentRegion`; we have not checked a save.

## Branch differences

All three branches use the v39 layout since December 15, 2026. The layout rows compare it with v38:

| | v38 (production until December 15, 2026; beta until December 9) | v39 (alpha and beta since December 9, production since December 15) |
| --- | --- | --- |
| Document version | 38 | 39: compatibility revision 9 on prod and beta, 11 on alpha (December 15) |
| Starting known flag | `initialKnown` on Realm, Region, Location, Faction, NPC | `Discovery.initialKnown` on realms, regions, locations and factions; `NPC.initialKnown` on NPCs |
| Starting hidden flag | `Location.hidden` | `Discovery.hidden`, on locations only |
| Known flag on an Area | unknown-field warning | `Discovery.initialKnown` validates since at least December 27, 2026 (effect in play not tested); `initialKnown` in `Area` fails |
| `known-entity`, `location-hidden`, `location-move`, `location-image` | Same shapes and messages on prod, beta and alpha (December 8) | Same shapes and messages on prod, beta and alpha (December 15) |

The announcements reached each branch on different days:

| | Production | Beta | Alpha |
| --- | --- | --- | --- |
| Hidden locations announced | [October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956) | [October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1560754365873127505) | [October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803) |
| Undiscovered realms stay hidden | [October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067) | [October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1563307165496770641) | [October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700) |
| Regions discovered by mention | [November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246) | [October 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1565491686082216067) | [October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375) |
| `location-move` announced | [November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936) | [November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1569501425837285398) | [November 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1568712418807382127) |
| Studio reveals a region | [December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) | [November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614) | [November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615) |
| Paths to a specific area; start at the area's elevation | [December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388) | [December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456) | [December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462) |
| Studio area records; first area is the arrival point | [December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388) | [December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456) | [December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219) |
| New realms and regions start unknown | no note | no note | [October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375) |

## Don't confuse these

- **`hiddenInfo` and `Secrets`** are hidden text about a place, not visibility. On alpha, a player's first visit to a basic location no longer replaces the Secrets or area descriptions you wrote; text that was already overwritten is not restored ([Alpha, December 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-30ff0cc5c118)). We have not tested this, and no production note names the fix yet. See [Region maps](region-maps.md#what-a-region-holds).
- **`Archived`** is a server-managed marker the agent guide gives for hidden entities. The guide does not link it to hidden locations. See [Working with the v38 entity format](v38-entities.md#entity-structure).
- **The party's location** changes with `party-location`, `party-region`, `party-realm` and `party-area` effects. Moving a location moves the place itself. See [Moving the party with triggers](#moving-the-party-with-triggers).

## Summary

- Known (discovery) and hidden (kept off the map) are separate flags. `known-entity` sets and checks known on realms, regions, locations, factions and NPCs. `location-hidden` sets hidden on locations only, and no condition reads it.
- In v39, on all three branches since December 15, 2026, realms, regions, locations and factions store the starting flags in a `Discovery` component (`hidden` on locations only; elsewhere it is an error), and NPCs keep `initialKnown` on the `NPC` component. On an area `Discovery.initialKnown` validates since at least December 27, but we have not seen it do anything. The v38 layout kept `initialKnown` on each record and `hidden` on `Location`.
- A story start whose locations are all hidden validates with a warning: the start location becomes hidden once the party leaves unless a trigger reveals it.
- `location-move` needs `location`, `operator` (`set` or `add`) and at least one of `x`, `y` or `region`. The notes say areas, parties and NPCs move with the location.
- Wrong ids in these effects are warnings, not errors, so read the validator's warnings.
- In play (production, engine v38, before the switch), one story mention discovered an undiscovered location, region and realm. A hidden location stays off the map and journal even when known. A moved location carries a party that is aboard.
- `location-hidden` will not hide the location the party is in. `party-realm` alone does not move the party into that realm's regions. Party conditions match ids only.

**Read more:** [Realms: parallel worlds and realm travel](realms.md), [Region maps and world maps](region-maps.md), [The scene strip and NPC placement](scene-strip.md), [Working with the v38 entity format](v38-entities.md), [Building and saving a world through the Creator API](save-a-world.md), [Time and the clock](time-and-clock.md), [Scene objects and the story header](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html), [Trigger recipes](trigger-recipes.md), [Areas without a location](orphan-areas.md).
