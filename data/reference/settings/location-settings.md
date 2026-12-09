---
id: setting/locationSettings
kind: setting
title: "locationSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-09-24 beta v36 (field notes; no later live test)
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# locationSettings

## What it is

`locationSettings` sets world-map and travel numbers: region size, how many locations a generated region holds, travel distances, whether the engine may generate new regions, whether travel can be interrupted by encounters, and whether region map images fade at their edges.

## Where it lives

`initialGameState.locationSettings`, a top-level world setting. Location and region coordinates are checked against `regionSize`. `encountersEnabled` works with `encounterElements` and the `generateEncounters` task ([`encounterElements` setting](encounter-elements.md), [`aiInstructions` setting](ai-instructions.md)).

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `regionSize` | number | yes | `100` |
| `simpleRadius` | number | yes | `2` |
| `complexRadius` | number | yes | `5` |
| `regionLocationCount` | number | yes | `8` |
| `avgTravelDistance` | number | yes | `20` |
| `minTravelDistance` | number | yes | `5` |
| `newRegionGenerationEnabled` | boolean | yes | `true` |
| `regionMapBorderFeatheringEnabled` | boolean | no | `false` |
| `encountersEnabled` | boolean | yes | `false` |

- The validator checks types, not ranges: zero and negative values validate, and so does `minTravelDistance` above `avgTravelDistance`.
- With `regionSize` 0, the starter location at x 10 drew the warning `game-state.invariant.invalid-map` (outside the local region bounds); with -1 the message gave -0.5 as the bound (half of `regionSize`). On alpha the warning points at `Transform.position` and says "outside the containing region's bounds".
- An unknown field is a `game-state.schema.unknown-field` warning.
- Survey: both worlds per branch have every field. No source describes `simpleRadius`, `complexRadius`, `regionLocationCount`, `minTravelDistance` or `newRegionGenerationEnabled` beyond their names.

```json
"locationSettings": {
  "regionSize": 100, "simpleRadius": 2, "complexRadius": 5, "regionLocationCount": 8,
  "avgTravelDistance": 20, "minTravelDistance": 5,
  "newRegionGenerationEnabled": true,
  "regionMapBorderFeatheringEnabled": false,
  "encountersEnabled": false
}
```

Blank-world value; validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

From field notes live tests (Heroes engine v36 beta, Sept 2026; v37 later) and a Sept 2026 test world:
- Distance is the straight-line pin distance in km; `regionSize` is the region's width in km, and the figure reaches the narration. `avgTravelDistance` is not the leg length: a higher value made a turn of map travel cover more ground but did not cap one turn. A journey leg ran until the engine interrupted it or the party arrived.
- With `regionSize` 500, nearby places were far enough apart that short errands became journeys with travel encounters.
- `encountersEnabled` was the only setting that reliably stopped travel encounters; the engine decided when travel was interrupted and world text only shaped what happened.
- The engine moves the party only on an exact location name (field notes).

Conflict on feathering: see Branch notes.

- Tested (v38, prod, round 6, Dec 9, 2026): `encountersEnabled` true on v38: travel encounters happened (a named traveler, and bandits on another road).

Not tested yet: `simpleRadius`, `complexRadius`, `regionLocationCount`, `minTravelDistance`, `newRegionGenerationEnabled`.

## Pitfalls

- **Feathering on in old worlds.** `regionMapBorderFeatheringEnabled: true` fades each region image's edges, so neighboring maps do not join. Set it `false` when region art is painted to line up (house setting).
- **Locations outside the region.** A `regionSize` smaller than your coordinates gives `game-state.invariant.invalid-map`.
- **Expecting `avgTravelDistance` to set a leg length or a per-turn cap.** It did not.
- **`encountersEnabled`** is the switch; changing encounter text alone does not stop interruptions.

## Branch notes

Same defaults, types and probes on prod, beta and alpha (wiki field diff, 2026-12-08), except the alpha `invalid-map` message wording above. Conflict: the wiki and its 2026-12-08 blank worlds show `regionMapBorderFeatheringEnabled` `false` (and say production has crisp borders since Sept 2026), while the field notes (v37, Oct 2026) recorded it as defaulting to `true` on new worlds. The blank worlds from 2026-12-08 are newer; older worlds may still carry `true`, so check.

## Related

- [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)
- [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html)
- [`encounterElements` setting](encounter-elements.md), [`aiInstructions` setting](ai-instructions.md)
- [`Region` record](../components/region.md), [`Location` record](../components/location.md)

## Evidence

- Blank-world `locationSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/locationSettings.json`).
- `POST /validate` probes Dec 8, 2026: `regionSize` 0 and -1 (wiki ai-instructions).
- Field survey, 2 real worlds per branch.
- Live play, Sept 2026 test world (wiki ai-instructions: travel and encounter tests); field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 and M8 step 4.
