---
id: component/Location
kind: component
title: "Location"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# Location

## What it is

A location is a named place on a region's map, such as a town, a ship or a dungeon. It holds areas (the rooms or sites inside it). Story starts, NPCs, quests and the party point at locations, and a location can start hidden, start unknown, or move.

## Where it lives

- Prod and beta: entity with a `Location` component; `Location.region` (region id) links up, `Location.areas` (`{areaId: true}`) links down.
- Alpha: `Location` holds only `entryAreaId` and sits on a place entity (see [`Place` record](place.md)); the rest is in [`Name` record](name.md), [`Description` record](description.md), `Location.parentRegion` (compatibility revision 3, since 2026-12-09; revision 2 used `Transform.parentId`), [`Transform` record](transform.md) (revision 3: only `position.x`/`y` may be sent), [`Discovery` record](discovery.md), [`Secrets` record](secrets.md), [`SceneImages` record](scene-images.md), [`DetailGeneration` record](detail-generation.md), [`CircleCollider2D` record](circle-collider2d.md), [`FactionPresence` record](faction-presence.md).
- Referenced by `NPC.currentLocation`, `StoryStart.locations`, `Quest.questLocation`; effects `location-hidden`, `location-move`, `location-image`, `known-entity`, `party-location`; conditions `party-location`, `known-entity`.

## Shape

Prod and beta (empty-record probe, survey of 340 locations):

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `basicInfo` | string | yes | 4,000 at publish, 6,000 in a draft. |
| `x`, `y` | number | yes | Finite numbers; local to the region. |
| `region` | string | yes | Region id. |
| `areas` | `{ "<areaId>": true }` | in practice yes (set on all 340) | An unlisted Area is an error on prod and beta. |
| `hiddenInfo` | string | no (340) | 4,000 / 6,000. |
| `initialKnown` | boolean | no (340) | |
| `hidden` | boolean | no | Locations only; unknown-field warning on every other record type. |
| `factions` | array of faction ids | no (316) | Bad id = warning. |
| `images.establishingShot` | `{imageUrl, crop}` | no (316) | |
| `radius` | number | surveyed (340) | Not explained by any source. Alpha: `CircleCollider2D.radius`. |
| `complexityType` | string | surveyed (340): `complex` 310, `simple` 30 | Not explained. Alpha: `DetailGeneration`. |
| `detailType` | string | surveyed (340) | Not explained. |

Alpha: `entryAreaId` (string, area id; survey 316 of 340). A wrong id is an error: `game-state.invariant.location-entry-area` "Entry area ... must be a direct Area child of ...".

Example (the starter location, validated at draft and publish on prod and beta, 2026-12-08):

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

The alpha equivalent, revision 3: `Location: {"entryAreaId": "area0001", "parentRegion": "regn0001"}`. The revision-2 form (validated on alpha, 0 errors, 0 warnings, 2026-12-08, and still converted by the server on 2026-12-09) is `Location: {"entryAreaId": "area0001"}`, `Place`, `Name`, `Description`, `Transform` with `parentId` "regn0001", `Discovery`, `Secrets`, `DetailGeneration: {"complexityType": "simple", "detailType": "basic"}`, `CircleCollider2D: {"radius": 1}`.

## How it works in play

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

- Probe (POST /validate, prod, round 6, Dec 9, 2026): `radius` 2.5 is valid; 0 and -1 are valid with warning `game-state.invariant.invalid-map` ("radius must be a positive finite number"); "5" and null are errors. `complexityType` is one of `simple`, `complex`, `wilderness`; `detailType` one of `basic`, `detailed`; `entryAreaId` on prod draws `schema.unknown-field` (alpha only).
- Tested (v38, prod, round 6, Dec 9, 2026): `Location.factions` discovered its faction when the party arrived (card "Faction Update: You've discovered the faction").
- Tested (v38, prod, round 6, Dec 9, 2026): `location-image` with a short `uploads/<uid>/<file>` value showed as the location's card and background (stored as the full link).

Not tested yet: `Location.radius` in play, what `complexityType` and `detailType` change (one indirect alpha observation in [`DetailGeneration` record](detail-generation.md)), travel into a non-entry area of another location.

## Pitfalls

- If every location in a story start is hidden the world validates with `game-state.invariant.invalid-choice` ("Every location in Story Start ... is hidden ..."): the start becomes hidden after the party leaves unless a trigger reveals it.
- `location-move` needs `location`, `operator` (`set` or `add`) and at least one of `x`, `y`, `region`; with none it fails `game-state.schema.invalid-value`. Use the id, not the name. `z` is unknown.
- Wrong ids in `location-hidden`, `known-entity`, `location-move` are warnings (`invalid-reference`), so check warnings.
- Area names must be unique across the world (field notes v37).
- Prod `region` required: a missing one fails at the schema level; on alpha (revision 2) a missing parent is a warning ("needs a containing Region").
- Alpha revision 3 and beta revision 4: a new or read-back location with a `Transform` position fails `POST /validate` with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."), unless the world lists a mod, which skips the check (probes of 2026-12-10). Validate has no stored world to compare with, so with `mods` emptied it flags existing placed locations too, even in the server's own upgraded copy of a world. A beta `PUT` that kept existing locations' positions unchanged was accepted (2026-12-09) and read back identical. See [`Transform` record](transform.md).

## Branch notes

- prod (v38), and beta before 2026-12-09: fields above. beta (v39, compatibility revision 4, since 2026-12-09): the same as alpha revision 3 in every probe. alpha (v39): `Location: {entryAreaId}` plus shared components (revision 2), `Location: {entryAreaId, parentRegion}` (revision 3, seen 2026-12-09). `location-hidden`, `location-move`, `known-entity`, `location-image` shapes and results are identical on all branches.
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
