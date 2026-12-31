# Record `Location` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-31 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Location

### What it is

A location is a named place on a region's map, such as a town, a ship or a dungeon. It holds areas (the rooms or sites inside it). Story starts, NPCs, quests and the party point at locations, and a location can start hidden, start unknown, or move. [official]

### Where it lives

- Entity with `Location`, `Place`, `Name` and `Description` (same on all branches). `Location.parentRegion` links up. Areas link to it with `Area.parentLocation`; there is no `areas` list any more. [official]
- Referenced by the NPC's `currentLocation`, `StoryStart.locations`, `Quest.destination` and the older `Quest.questLocation`; effects `location-hidden`, `location-move`, `location-image`, `known-entity`, `party-location`; conditions `party-location`, `known-entity`. [official]
### Fields

- <a id="f-record-Location-entryAreaId"></a>`entryAreaId` (string; optional; seen in 325 surveyed records [survey])
- <a id="f-record-Location-parentRegion"></a>`parentRegion` (string; optional; seen in 341 surveyed records [survey])
- <a id="f-record-Location-Location"></a>`Location` (type not recorded; optional): Field: `parentRegion`; Region id. Missing: "needs a containing Region." An id that does not exist is an error.
- <a id="f-record-Location-Place"></a>`Place` (type not recorded; optional): Field: none; write `{}`
- <a id="f-record-Location-Name"></a>`Name` (type not recorded; optional): Field: `name`, `text`; The old `name` and `basicInfo`.
- <a id="f-record-Location-Description"></a>`Description` (type not recorded; optional): Field: `name`, `text`; The old `name` and `basicInfo`.
- <a id="f-record-Location-Transform"></a>`Transform` (type not recorded; optional): Field: `position.x`, `.y`; Position inside the region. Send only these two numbers.
- <a id="f-record-Location-Discovery"></a>`Discovery` (type not recorded; optional): Field: `initialKnown`, `hidden`; `hidden` works on locations only.
- <a id="f-record-Location-Secrets"></a>`Secrets` (type not recorded; optional): Field: `text`; The old `hiddenInfo`.
- <a id="f-record-Location-DetailGeneration"></a>`DetailGeneration` (type not recorded; optional): Field: `complexityType`, `detailType`; `simple`, `complex` or `wilderness`; `basic` or `detailed`.
- <a id="f-record-Location-CircleCollider2D"></a>`CircleCollider2D` (type not recorded; optional): Field: `radius`; The old `radius`.
- <a id="f-record-Location-FactionPresence"></a>`FactionPresence` (type not recorded; optional): Field: `factionIds`; The old `factions`. A bad id is a warning.
- <a id="f-record-Location-SceneImages"></a>`SceneImages` (type not recorded; optional): Field: `establishingShot: {imageUrl, crop}`
- Required companion components: Location requires Place.; Location requires Name.; Location requires Description.; Location requires Transform. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "loc00001": {
  "id": "loc00001",
  "components": {
   "Location": {
    "parentRegion": "regn0001",
    "entryAreaId": "area0001"
   },
   "Place": {},
   "Name": {
    "name": "Gullhaven"
   },
   "Description": {
    "text": "A small fishing town on stilts."
   },
   "Discovery": {
    "initialKnown": true
   },
   "Secrets": {
    "text": "The innkeeper smuggles salt."
   },
   "DetailGeneration": {
    "complexityType": "simple",
    "detailType": "basic"
   },
   "CircleCollider2D": {
    "radius": 1
   },
   "FactionPresence": {
    "factionIds": [
     "fact0001"
    ]
   }
  }
 }
}
```

### Shape

Prod requires `Place`, `Name` and `Description`: leaving one out is an error such as "Location requires Place." The agent guides call them required on beta and alpha too, but there the validator says nothing about `Name` or `Description`. Without `Place`, its areas fail there with `area-location-required`. A location with no areas and no `entryAreaId` validates. Description and secret text limits (4,000 characters at publish, 6,000 in a draft) were measured on the old fields on December 8. [validator 2026-12-27]

Example (needs the area `area0009` with `"parentLocation": "loc00009"`; validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27): [validator 2026-12-27]

```json
"loc00009": {
  "id": "loc00009",
  "components": {
    "Location": {
      "parentRegion": "regn0001",
      "entryAreaId": "area0009"
    },
    "Place": {},
    "Name": {
      "name": "Saltglass Cave"
    },
    "Description": {
      "text": "A sea cave."
    },
    "Discovery": {
      "initialKnown": false
    },
    "DetailGeneration": {
      "complexityType": "simple",
      "detailType": "basic"
    },
    "CircleCollider2D": {
      "radius": 1
    },
    "Transform": {
      "position": {
        "x": 10,
        "y": 5
      }
    }
  }
}
```

### How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it. [tested prod]

Live play on a private production test world (v38, Dec 8-9, 2026): [tested prod v38 2026-12-09] [retest due]

- A location that was known but `hidden` did not appear on the map or in the journal; `location-hidden` set false put it in the journal. Hidden wins over known. [tested prod v38 2026-12-09] [retest due]
- One story mention ("whether they know ...") discovered an undiscovered location; the map and journal then showed it. [tested prod v38 2026-12-09] [retest due]
- `known-entity` set false on a location the party had already seen changed nothing visible. Use `location-hidden` to take a place away. [tested prod v38 2026-12-09] [retest due]
- `location-move` `add` 5 to `x` moved a ship from 40 to 45 and then 50 with the party aboard; a `set` with another `region` plus new `x`, `y` moved it into that region, the party still aboard, and the map showed the new region. [tested prod v38 2026-12-09] [retest due]
- `locationDiscoveryXP` (37 in the test) gave 37 XP at the opening (starting location); `known-entity` gave none. [tested prod v38 2026-12-09] [retest due]

Field notes (v37, 2026-10-19): a hidden place could not be reached by name; the engine moves the party only on an exact location name; set hidden state with typed triggers on the first turn rather than in the location data so a start there never begins hidden. [tested v37 2026-10-19] [retest due]

Tester runs (Nov 2026, default display): players saw the location's image, not the area's. [tested 2026-11] [retest due]

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (alpha place components, see `Place` record, `Discovery` record): [tested alpha v39 2026-12-09] [retest due]

- The same rules held on alpha: an unknown location and a known-but-hidden one were off the map; `known-entity` and `location-hidden` revealed them after the turn; a hide set while the party stood in the location showed only after the party left. [tested alpha]
- A trip by location name ("I travel to Saltglass Cave.") ended in that location's entry area. Both such trips went to one-area locations, so this does not yet show `entryAreaId` winning over other areas. [tested prod v38 2026-12-09] [retest due]
- `location-move` wrote the location's `Transform.position` and `Location.parentRegion` in the save. [tested prod v38 2026-12-09] [retest due]
- `CircleCollider2D` radius 1 and 3 drew the same dot; the location's `NPCLevelRange` set the level of NPCs created there; its `Description` reached the narrator and its `Secrets` surfaced as clues. [tested prod v38 2026-12-09] [retest due]
- The server added `Order` and an empty `MemoryEmbedding` component to each location in the save. [tested prod v38 2026-12-09] [retest due]
- Probe of the old flat fields (POST /validate, prod v38, round 6, Dec 9, 2026): `radius` 2.5 is valid; 0 and -1 are valid with warning `game-state.invariant.invalid-map` ("radius must be a positive finite number"); "5" and null are errors. `complexityType` is one of `simple`, `complex`, `wilderness`; `detailType` one of `basic`, `detailed`; `entryAreaId` on prod draws `schema.unknown-field` (alpha only). [validator 2026-12-09]
- Tested (v38, prod, round 6, Dec 9, 2026): `Location.factions` discovered its faction when the party arrived (card "Faction Update: You've discovered the faction"). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `location-image` with a short `uploads/<uid>/<file>` value showed as the location's card and background (stored as the full link). [tested prod v38 2026-12-09] [retest due]

Not tested yet: `Location.radius` in play, what `complexityType` and `detailType` change (one indirect alpha observation in `DetailGeneration` record), travel into a non-entry area of another location. [not yet tested]

### Pitfalls

- The old flat record (`name`, `basicInfo`, `x`, `y`, `region`, `areas` inside `Location`) fails on all three branches: "Expecting LocationRole". `Location.hidden` fails the same way; use `Discovery.hidden`. [validator 2026-12-27]
- A `Transform` that also carried `position.z`, `rotation` and `scale` failed with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). `position.x` and `.y` alone validated on all branches (December 27); the failures of December 9 and 10 are gone. [validator 2026-12-27]
- A position too far from the region's center (x 80 in the probe) is only a warning: "is outside the containing region's bounds." [validator 2026-12-27]
- If every location in a story start is hidden the world validates with `game-state.invariant.invalid-choice` ("Every location in Story Start ... is hidden ..."): the start becomes hidden after the party leaves unless a trigger reveals it. [validator 2026-12-27]
- `location-move` needs `location`, `operator` (`set` or `add`) and at least one of `x`, `y`, `region`; with none it fails `game-state.schema.invalid-value`. Use the id, not the name. `z` is unknown. [validator 2026-12-27]
- Wrong ids in `location-hidden`, `known-entity`, `location-move` are warnings (`invalid-reference`), so check warnings. [validator 2026-12-27]
- Keep area names unique across the world (field notes v37; see `Area` record for the alpha result). [tested alpha v37] [retest due]

### Branch notes

- Component layout: alpha and beta since December 9, 2026, prod since December 15. Rollouts: place-parents-v39, faction-presence. [validator 2026-12-09]
- Same shape on all branches; only prod reports a missing `Name` or `Description`. [validator 2026-12-27]
- `location-hidden`, `location-move`, `known-entity`, `location-image` shapes are identical on all branches. [validator 2026-12-27]
- Patch notes: hidden locations Alpha Oct 14, Beta Oct 16, Prod Oct 19; `location-move` Alpha Nov 7, Beta Nov 9, Prod Nov 13, 2026. [patch note, untested]

Evidence:
- Validator probe of empty Location (prod, beta, alpha), Dec 8, 2026; starter worlds validated at draft and publish; alpha link probes (`entryAreaId`).
- Field survey, 340 locations per branch.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (places article); tester runs Nov 2026.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: discovery, hide, reveal, `location-move`, arrival in the entry area, State Editor reads of location components.
- Test-world build notes, alpha, Dec 9, 2026: `parentRegion`, `spatial-edit` on positions.
- Patch notes, see Branch notes. Field notes, "Names and records".
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 3 and 14, probes P01/P02.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).
