# Record `Location` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-11 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Location

### What it is

A location is a named place on a region's map, such as a town, a ship or a dungeon. It holds areas (the rooms or sites inside it). Story starts, NPCs, quests and the party point at locations, and a location can start hidden, start unknown, or move. [official]

### Where it lives

- Prod and beta: entity with a `Location` component; `Location.region` (region id) links up, `Location.areas` (`{areaId: true}`) links down. [official]
- Alpha: `Location` holds only `entryAreaId` and sits on a place entity (see `Place` record); the rest is in `Name` record, `Description` record, `Location.parentRegion` (compatibility revision 3, since 2026-12-09; revision 2 used `Transform.parentId`), `Transform` record (revision 3: only `position.x`/`y` may be sent), `Discovery` record, `Secrets` record, `SceneImages` record, `DetailGeneration` record, `CircleCollider2D` record, `FactionPresence` record. [official]
- Referenced by `NPC.currentLocation`, `StoryStart.locations`, `Quest.questLocation`; effects `location-hidden`, `location-move`, `location-image`, `known-entity`, `party-location`; conditions `party-location`, `known-entity`. [official]
### Fields

- <a id="f-record-Location-entryAreaId"></a>`entryAreaId` (string; optional; seen in 324 surveyed records [survey])
- <a id="f-record-Location-parentRegion"></a>`parentRegion` (string; optional; seen in 340 surveyed records [survey])
- <a id="f-record-Location-name"></a>`name` (string; optional)
- <a id="f-record-Location-basicInfo"></a>`basicInfo` (string; optional): 4,000 at publish, 6,000 in a draft.
- <a id="f-record-Location-x"></a>`x` (number; optional): Finite numbers; local to the region.
- <a id="f-record-Location-y"></a>`y` (number; optional): Finite numbers; local to the region.
- <a id="f-record-Location-region"></a>`region` (string; optional): Region id.
- <a id="f-record-Location-areas"></a>`areas` (`{ "<areaId>": true }`; optional): An unlisted Area is an error on prod and beta.
- <a id="f-record-Location-hiddenInfo"></a>`hiddenInfo` (string; optional): 4,000 / 6,000.
- <a id="f-record-Location-initialKnown"></a>`initialKnown` (boolean; optional)
- <a id="f-record-Location-hidden"></a>`hidden` (boolean; optional): Locations only; unknown-field warning on every other record type.
- <a id="f-record-Location-factions"></a>`factions` (array of faction ids; optional): Bad id = warning.
- <a id="f-record-Location-radius"></a>`radius` (number; optional): Not explained by any source. Alpha: `CircleCollider2D.radius`.
- <a id="f-record-Location-complexityType"></a>`complexityType` (string; optional): Not explained. Alpha: `DetailGeneration`.
- <a id="f-record-Location-detailType"></a>`detailType` (string; optional): Not explained.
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

Alpha: `entryAreaId` (string, area id; survey 316 of 340). A wrong id is an error: `game-state.invariant.location-entry-area` "Entry area ... must be a direct Area child of ...". [validator 2026-12-11]

Example (the starter location, validated at draft and publish on prod and beta, 2026-12-08): [validator 2026-12-08]

```json
"loc00001": {
  "id": "loc00001",
  "components": {
    "Location": {
      "name": "Gullhaven",
      "basicInfo": "A small fishing town on stilts.",
      "hiddenInfo": "The innkeeper smuggles salt.",
      "x": 10,
      "y": 10,
      "region": "regn0001",
      "areas": { "area0001": true, "area0002": true }
    }
  }
}
```

The alpha equivalent, revision 3: `Location: {"entryAreaId": "area0001", "parentRegion": "regn0001"}`. The revision-2 form (validated on alpha, 0 errors, 0 warnings, 2026-12-08, and still converted by the server on 2026-12-09) is `Location: {"entryAreaId": "area0001"}`, `Place`, `Name`, `Description`, `Transform` with `parentId` "regn0001", `Discovery`, `Secrets`, `DetailGeneration: {"complexityType": "simple", "detailType": "basic"}`, `CircleCollider2D: {"radius": 1}`. [validator 2026-12-09]

### How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): [tested prod v38 2026-12-09]

- A location that was known but `hidden` did not appear on the map or in the journal; `location-hidden` set false put it in the journal. Hidden wins over known. [tested prod v38 2026-12-09]
- One story mention ("whether they know ...") discovered an undiscovered location; the map and journal then showed it. [tested prod v38 2026-12-09]
- `known-entity` set false on a location the party had already seen changed nothing visible. Use `location-hidden` to take a place away. [tested prod v38 2026-12-09]
- `location-move` `add` 5 to `x` moved a ship from 40 to 45 and then 50 with the party aboard; a `set` with another `region` plus new `x`, `y` moved it into that region, the party still aboard, and the map showed the new region. [tested prod v38 2026-12-09]
- `locationDiscoveryXP` (37 in the test) gave 37 XP at the opening (starting location); `known-entity` gave none. [tested prod v38 2026-12-09]

Field notes (v37, 2026-10-19): a hidden place could not be reached by name; the engine moves the party only on an exact location name; set hidden state with typed triggers on the first turn rather than in the location data so a start there never begins hidden. [tested v37 2026-10-19] [retest due]

Tester runs (Nov 2026, default display): players saw the location's image, not the area's. [tested 2026-11]

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (alpha place components, see `Place` record, `Discovery` record): [tested alpha v39 2026-12-09] [retest due]

- The same rules held on alpha: an unknown location and a known-but-hidden one were off the map; `known-entity` and `location-hidden` revealed them after the turn; a hide set while the party stood in the location showed only after the party left. [tested alpha]
- A trip by location name ("I travel to Saltglass Cave.") ended in that location's entry area. Both such trips went to one-area locations, so this does not yet show `entryAreaId` winning over other areas. [tested prod v38 2026-12-09]
- `location-move` wrote the location's `Transform.position` and `Location.parentRegion` in the save. [tested prod v38 2026-12-09]
- `CircleCollider2D` radius 1 and 3 drew the same dot; the location's `NPCLevelRange` set the level of NPCs created there; its `Description` reached the narrator and its `Secrets` surfaced as clues. [tested prod v38 2026-12-09]
- The server added `Order` and an empty `MemoryEmbedding` component to each location in the save. [tested prod v38 2026-12-09]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `radius` 2.5 is valid; 0 and -1 are valid with warning `game-state.invariant.invalid-map` ("radius must be a positive finite number"); "5" and null are errors. `complexityType` is one of `simple`, `complex`, `wilderness`; `detailType` one of `basic`, `detailed`; `entryAreaId` on prod draws `schema.unknown-field` (alpha only). [validator 2026-12-09]
- Tested (v38, prod, round 6, Dec 9, 2026): `Location.factions` discovered its faction when the party arrived (card "Faction Update: You've discovered the faction"). [tested prod v38 2026-12-09]
- Tested (v38, prod, round 6, Dec 9, 2026): `location-image` with a short `uploads/<uid>/<file>` value showed as the location's card and background (stored as the full link). [tested prod v38 2026-12-09]

Not tested yet: `Location.radius` in play, what `complexityType` and `detailType` change (one indirect alpha observation in `DetailGeneration` record), travel into a non-entry area of another location. [not yet tested]

### Pitfalls

- If every location in a story start is hidden the world validates with `game-state.invariant.invalid-choice` ("Every location in Story Start ... is hidden ..."): the start becomes hidden after the party leaves unless a trigger reveals it. [validator 2026-12-11]
- `location-move` needs `location`, `operator` (`set` or `add`) and at least one of `x`, `y`, `region`; with none it fails `game-state.schema.invalid-value`. Use the id, not the name. `z` is unknown. [validator 2026-12-11]
- Wrong ids in `location-hidden`, `known-entity`, `location-move` are warnings (`invalid-reference`), so check warnings. [validator 2026-12-11]
- Area names must be unique across the world (field notes v37). [tested v37] [retest due]
- Prod `region` required: a missing one fails at the schema level; on alpha (revision 2) a missing parent is a warning ("needs a containing Region"). [validator 2026-12-11]
- Alpha revision 3 and beta revision 4: a new or read-back location with a `Transform` position fails `POST /validate` with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."), unless the world lists a mod, which skips the check (probes of 2026-12-10). Validate has no stored world to compare with, so with `mods` emptied it flags existing placed locations too, even in the server's own upgraded copy of a world. A beta `PUT` that kept existing locations' positions unchanged was accepted (2026-12-09) and read back identical. See `Transform` record. [validator 2026-12-10]

### Branch notes

- prod (v38), and beta before 2026-12-09: fields above. beta (v39, compatibility revision 4, since 2026-12-09): the same as alpha revision 3 in every probe. alpha (v39): `Location: {entryAreaId}` plus shared components (revision 2), `Location: {entryAreaId, parentRegion}` (revision 3, seen 2026-12-09). `location-hidden`, `location-move`, `known-entity`, `location-image` shapes and results are identical on all branches. [validator 2026-12-09]
- Patch notes: hidden locations Alpha Oct 14, Beta Oct 16, Prod Oct 19; `location-move` Alpha Nov 7, Beta Nov 9, Prod Nov 13, 2026. [patch note, untested]

Evidence:
- Validator probe of empty Location (prod, beta, alpha), Dec 8, 2026; starter worlds validated at draft and publish; alpha link probes (`entryAreaId`).
- Field survey, 340 locations per branch.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (places article); tester runs Nov 2026.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: discovery, hide, reveal, `location-move`, arrival in the entry area, State Editor reads of location components.
- Test-world build notes, alpha, Dec 9, 2026: `parentRegion`, `spatial-edit` on positions.
- Patch notes, see Branch notes. Field notes, "Names and records".
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 3 and 14, probes P01/P02.
