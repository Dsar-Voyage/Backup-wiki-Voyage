---
id: component/Location
kind: component
title: "Location"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-27
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# Location

## What it is

A location is a named place on a region's map, such as a town, a ship or a dungeon. It holds areas (the rooms or sites inside it). Story starts, NPCs, quests and the party point at locations, and a location can start hidden, start unknown, or move.

## Where it lives

- Entity with `Location`, `Place`, `Name` and `Description` (same on all branches). `Location.parentRegion` links up. Areas link to it with `Area.parentLocation`; there is no `areas` list any more.
- Referenced by the NPC's `currentLocation`, `StoryStart.locations`, `Quest.destination` and the older `Quest.questLocation`; effects `location-hidden`, `location-move`, `location-image`, `known-entity`, `party-location`; conditions `party-location`, `known-entity`.

## Shape

| Component | Field | Required | Notes |
|---|---|---|---|
| `Location` | `parentRegion` | warning if missing | Region id. Missing: "needs a containing Region." An id that does not exist is an **error**. |
| `Location` | `entryAreaId` | no | Must be an area whose `parentLocation` is this location, otherwise `game-state.invariant.location-entry-area`. Set on 316 of 340 surveyed. |
| `Place` | none; write `{}` | yes | |
| `Name`, `Description` | `name`, `text` | yes | The old `name` and `basicInfo`. |
| [`Transform`](transform.md) | `position.x`, `.y` | no | Position inside the region. Send only these two numbers. |
| [`Discovery`](discovery.md) | `initialKnown`, `hidden` | no | `hidden` works on locations only. |
| [`Secrets`](secrets.md) | `text` | no | The old `hiddenInfo`. |
| [`DetailGeneration`](detail-generation.md) | `complexityType`, `detailType` | no | `simple`, `complex` or `wilderness`; `basic` or `detailed`. |
| [`CircleCollider2D`](circle-collider2d.md) | `radius` | no | The old `radius`. |
| [`FactionPresence`](faction-presence.md) | `factionIds` | no | The old `factions`. A bad id is a warning. |
| [`SceneImages`](scene-images.md) | `establishingShot: {imageUrl, crop}` | no | |

Prod requires `Place`, `Name` and `Description`: leaving one out is an error such as "Location requires Place." The agent guides call them required on beta and alpha too, but there the validator says nothing about `Name` or `Description`. Without `Place`, its areas fail there with `area-location-required`. A location with no areas and no `entryAreaId` validates. Description and secret text limits (4,000 characters at publish, 6,000 in a draft) were measured on the old fields on December 8.

Example (needs the area `area0009` with `"parentLocation": "loc00009"`; validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27):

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

## How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it.

Live play on a private production test world (v38, Dec 8-9, 2026):
- A location that was known but `hidden` did not appear on the map or in the journal; `location-hidden` set false put it in the journal. Hidden wins over known.
- One story mention ("whether they know ...") discovered an undiscovered location; the map and journal then showed it.
- `known-entity` set false on a location the party had already seen changed nothing visible. Use `location-hidden` to take a place away.
- `location-move` `add` 5 to `x` moved a ship from 40 to 45 and then 50 with the party aboard; a `set` with another `region` plus new `x`, `y` moved it into that region, the party still aboard, and the map showed the new region.
- `locationDiscoveryXP` (37 in the test) gave 37 XP at the opening (starting location); `known-entity` gave none.

Field notes (v37, 2026-10-19): a hidden place could not be reached by name; the engine moves the party only on an exact location name; set hidden state with typed triggers on the first turn rather than in the location data so a start there never begins hidden.

Tester runs (Nov 2026, default display): players saw the location's image, not the area's.

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (alpha place components, see [`Place` record](place.md), [`Discovery` record](discovery.md)):
- The same rules held on alpha: an unknown location and a known-but-hidden one were off the map; `known-entity` and `location-hidden` revealed them after the turn; a hide set while the party stood in the location showed only after the party left.
- A trip by location name ("I travel to Saltglass Cave.") ended in that location's entry area. Both such trips went to one-area locations, so this does not yet show `entryAreaId` winning over other areas.
- `location-move` wrote the location's `Transform.position` and `Location.parentRegion` in the save.
- `CircleCollider2D` radius 1 and 3 drew the same dot; the location's `NPCLevelRange` set the level of NPCs created there; its `Description` reached the narrator and its `Secrets` surfaced as clues.
- The server added `Order` and an empty `MemoryEmbedding` component to each location in the save.

- Probe of the old flat fields (POST /validate, prod v38, round 6, Dec 9, 2026): `radius` 2.5 is valid; 0 and -1 are valid with warning `game-state.invariant.invalid-map` ("radius must be a positive finite number"); "5" and null are errors. `complexityType` is one of `simple`, `complex`, `wilderness`; `detailType` one of `basic`, `detailed`; `entryAreaId` on prod draws `schema.unknown-field` (alpha only).
- Tested (v38, prod, round 6, Dec 9, 2026): `Location.factions` discovered its faction when the party arrived (card "Faction Update: You've discovered the faction").
- Tested (v38, prod, round 6, Dec 9, 2026): `location-image` with a short `uploads/<uid>/<file>` value showed as the location's card and background (stored as the full link).

Not tested yet: `Location.radius` in play, what `complexityType` and `detailType` change (one indirect alpha observation in [`DetailGeneration` record](detail-generation.md)), travel into a non-entry area of another location.

## Pitfalls

- The old flat record (`name`, `basicInfo`, `x`, `y`, `region`, `areas` inside `Location`) fails on all three branches: "Expecting LocationRole". `Location.hidden` fails the same way; use `Discovery.hidden`.
- A `Transform` that also carried `position.z`, `rotation` and `scale` failed with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). `position.x` and `.y` alone validated on all branches (December 27); the failures of December 9 and 10 are gone.
- A position too far from the region's center (x 80 in the probe) is only a warning: "is outside the containing region's bounds."
- If every location in a story start is hidden the world validates with `game-state.invariant.invalid-choice` ("Every location in Story Start ... is hidden ..."): the start becomes hidden after the party leaves unless a trigger reveals it.
- `location-move` needs `location`, `operator` (`set` or `add`) and at least one of `x`, `y`, `region`; with none it fails `game-state.schema.invalid-value`. Use the id, not the name. `z` is unknown.
- Wrong ids in `location-hidden`, `known-entity`, `location-move` are warnings (`invalid-reference`), so check warnings.
- Keep area names unique across the world (field notes v37; see [`Area` record](area.md) for the alpha result).

## Branch notes

- Component layout: alpha and beta since December 9, 2026, prod since December 15. Rollouts: place-parents-v39, faction-presence.
- Same shape on all branches; only prod reports a missing `Name` or `Description`.
- `location-hidden`, `location-move`, `known-entity`, `location-image` shapes are identical on all branches.
- Patch notes: hidden locations Alpha Oct 14, Beta Oct 16, Prod Oct 19; `location-move` Alpha Nov 7, Beta Nov 9, Prod Nov 13, 2026.

## Related

[`Region` record](region.md), [`Area` record](area.md), [`Realm` record](realm.md), [`Discovery` record](discovery.md), [`Place` record](place.md), [`StoryStart` record](story-start.md), [`NPC` record](npc.md), [`location-hidden` effect](../effects/location-hidden.md), [`location-move` effect](../effects/location-move.md), [`location-image` effect](../effects/location-image.md), [`known-entity` effect](../effects/known-entity.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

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
