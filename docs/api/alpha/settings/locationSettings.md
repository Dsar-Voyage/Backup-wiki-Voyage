# World setting `locationSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## locationSettings

### What it is

`locationSettings` sets world-map and travel numbers: region size, how many locations a generated region holds, travel distances, whether the engine may generate new regions, whether travel can be interrupted by encounters, and whether region map images fade at their edges. [official]

### Where it lives

`initialGameState.locationSettings`, a top-level world setting. Location and region coordinates are checked against `regionSize`. `encountersEnabled` works with `encounterElements` and the `generateEncounters` task (`encounterElements` setting, `aiInstructions` setting). [official]

### Fields

- <a id="f-setting-locationSettings-regionSize"></a>`regionSize` (number): Blank-World Default: `100`
- <a id="f-setting-locationSettings-simpleRadius"></a>`simpleRadius` (number): Blank-World Default: `2`
- <a id="f-setting-locationSettings-complexRadius"></a>`complexRadius` (number): Blank-World Default: `5`
- <a id="f-setting-locationSettings-regionLocationCount"></a>`regionLocationCount` (number): Blank-World Default: `8`
- <a id="f-setting-locationSettings-avgTravelDistance"></a>`avgTravelDistance` (number): Blank-World Default: `20`
- <a id="f-setting-locationSettings-minTravelDistance"></a>`minTravelDistance` (number): Blank-World Default: `5`
- <a id="f-setting-locationSettings-newRegionGenerationEnabled"></a>`newRegionGenerationEnabled` (boolean): Blank-World Default: `true`
- <a id="f-setting-locationSettings-regionMapBorderFeatheringEnabled"></a>`regionMapBorderFeatheringEnabled` (boolean): Blank-World Default: `false`
- <a id="f-setting-locationSettings-encountersEnabled"></a>`encountersEnabled` (boolean): Blank-World Default: `false`

Official default [official]:

```json
{
 "regionSize": 100,
 "simpleRadius": 2,
 "complexRadius": 5,
 "regionLocationCount": 8,
 "avgTravelDistance": 20,
 "minTravelDistance": 5,
 "newRegionGenerationEnabled": true,
 "regionMapBorderFeatheringEnabled": false,
 "encountersEnabled": false
}
```

### Shape

- The validator checks types, not ranges: zero and negative values validate, and so does `minTravelDistance` above `avgTravelDistance`. [validator 2026-12-21]
- With `regionSize` 0, the starter location at x 10 drew the warning `game-state.invariant.invalid-map` (outside the local region bounds); with -1 the message gave -0.5 as the bound (half of `regionSize`). On alpha the warning points at `Transform.position` and says "outside the containing region's bounds". [validator 2026-12-21]
- An unknown field is a `game-state.schema.unknown-field` warning. [validator 2026-12-21]
- Survey: both worlds per branch have every field. No source describes `simpleRadius`, `complexRadius`, `regionLocationCount`, `minTravelDistance` or `newRegionGenerationEnabled` beyond their names. [survey]

```json
"locationSettings": {
  "regionSize": 100, "simpleRadius": 2, "complexRadius": 5, "regionLocationCount": 8,
  "avgTravelDistance": 20, "minTravelDistance": 5,
  "newRegionGenerationEnabled": true,
  "regionMapBorderFeatheringEnabled": false,
  "encountersEnabled": false
}
```

Blank-world value; validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

From field notes live tests (Heroes engine v36 beta, Sept 2026; v37 later) and a Sept 2026 test world: [tested beta v36 2026-09] [retest due]

- Distance is the straight-line pin distance in km; `regionSize` is the region's width in km, and the figure reaches the narration. `avgTravelDistance` is not the leg length: a higher value made a turn of map travel cover more ground but did not cap one turn. A journey leg ran until the engine interrupted it or the party arrived. [tested prod v38 2026-12-09] [retest due]
- With `regionSize` 500, nearby places were far enough apart that short errands became journeys with travel encounters. [tested prod v38 2026-12-09] [retest due]
- `encountersEnabled` was the only setting that reliably stopped travel encounters; the engine decided when travel was interrupted and world text only shaped what happened. [tested prod v38 2026-12-09] [retest due]
- The engine moves the party only on an exact location name (field notes). [tested prod v38 2026-12-09] [retest due]

Conflict on feathering: see Branch notes. [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): `encountersEnabled` true on v38: travel encounters happened (a named traveler, and bandits on another road). [tested prod v38 2026-12-09] [retest due]

Not tested yet: `simpleRadius`, `complexRadius`, `regionLocationCount`, `minTravelDistance`, `newRegionGenerationEnabled`. [not yet tested]

### Pitfalls

- **Feathering on in old worlds.** `regionMapBorderFeatheringEnabled: true` fades each region image's edges, so neighboring maps do not join. Set it `false` when region art is painted to line up (house setting). [tested prod v38 2026-12-09] [retest due]
- **Locations outside the region.** A `regionSize` smaller than your coordinates gives `game-state.invariant.invalid-map`. [validator 2026-12-21]
- **Expecting `avgTravelDistance` to set a leg length or a per-turn cap.** It did not. [validator 2026-12-21]
- **`encountersEnabled`** is the switch; changing encounter text alone does not stop interruptions. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same defaults, types and probes on prod, beta and alpha (wiki field diff, 2026-12-08), except the alpha `invalid-map` message wording above. Conflict: the wiki and its 2026-12-08 blank worlds show `regionMapBorderFeatheringEnabled` `false` (and say production has crisp borders since Sept 2026), while the field notes (v37, Oct 2026) recorded it as defaulting to `true` on new worlds. The blank worlds from 2026-12-08 are newer; older worlds may still carry `true`, so check. [tested v37 2026-12-08] [retest due]

Evidence:
- Blank-world `locationSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/locationSettings.json`).
- `POST /validate` probes Dec 8, 2026: `regionSize` 0 and -1 (wiki ai-instructions).
- Field survey, 2 real worlds per branch.
- Live play, Sept 2026 test world (wiki ai-instructions: travel and encounter tests); field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 and M8 step 4.
