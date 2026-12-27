---
id: component/Discovery
kind: component
title: "Discovery"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-27
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# Discovery

## What it is

`Discovery` holds the starting visibility of a place or faction: whether the party already knows it (`initialKnown`) and, for locations, whether it is kept off the map (`hidden`). All three branches use it. Before v39 these were plain fields on each record.

## Where it lives

- `initialGameState.entities.<id>.components.Discovery`.
- The alpha starter world puts it on the realm, region, location and faction. It is optional: a location and a region validated without it.
- Changed in play by the `known-entity` effect and `location-hidden` effect; read by the `known-entity` condition (no condition reads `hidden`). Same trigger shapes on all branches.
- It is a starting value. In live play the `known-entity` effect did not rewrite `Discovery.initialKnown` in the save (see How it works in play).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `initialKnown` | boolean | no | Field survey: present on 1,091 records (35 realms + 582 regions + 340 locations + 134 factions on prod counts). |
| `hidden` | boolean | no | Locations only. On a realm, region, area or faction it fails (see below). Not seen in the surveyed worlds. |

- `hidden` on a realm, region, area or faction fails on all branches (2026-12-24): `game-state.invariant.spatial-edit`, "Discovery.hidden is managed by the game for this entity." Early alpha (revision 2) had accepted it.
- `Discovery` with only `initialKnown` on an area validates on all branches (2026-12-27, true and false). Earlier probes had it failing ("Discovery.initialKnown is managed by the game for this entity.", wiki places article). No test shows that it does anything there.
- There is no `Hidden` component ("Unknown component: Hidden").

Example (a known but hidden location in the native revision-3 form; the same `Discovery` validated on alpha at draft and publish inside a revision-2 upload, 0 errors, 0 warnings, 2026-12-09):

```json
"zqloc003": {
  "id": "zqloc003",
  "components": {
    "Location": { "entryAreaId": "zqare031", "parentRegion": "zqreg001" },
    "Place": {},
    "Name": { "name": "Saltglass Cave" },
    "Description": { "text": "A sea-green cave whose walls are crusted with salt crystals." },
    "Discovery": { "initialKnown": true, "hidden": true }
  }
}
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:

- `initialKnown` false on a location: its name was not on the map at the start (an "Unknown" pin instead), and a `known-entity` condition read false.
- `initialKnown` true with `hidden` true on a location: not on the map at the start, while the `known-entity` condition read true on every turn. Hidden wins over known on alpha too.
- `location-hidden` set false on that location: the map named it after the turn and the party could travel there by name in one turn. The save then showed `Discovery` `{initialKnown: true, hidden: false}`.
- `known-entity` set true on the unknown location: the map named it after the turn, with no discovery card or notice. The save still showed `Discovery.initialKnown` false; the live known state is stored somewhere else.
- `location-hidden` set true on a location while the party stood in it: the map still listed it that turn; it was gone from the map after the party traveled away. The save never showed `hidden: true` on that location's `Discovery`, before or after. Its `known-entity` condition stayed true.
- `initialKnown` false on a region: it stayed unknown (condition false, not on the map) for the whole run, including after a location was moved into it with `location-move` while the party was not aboard.
- `initialKnown` true on a faction: it was listed in the journal's Factions list from the start.

Earlier live play on a private production test world (v38, Dec 8-9, 2026, prod fields): a story mention discovered an undiscovered location, region and the region's realm; `known-entity` set false on a seen location changed nothing visible; a faction with `initialKnown` false stayed out of the journal until the story named it ("Faction Update" card).

Not tested yet on alpha: discovery by story mention; `known-entity` set false; where the live known and hidden state is saved.

## Pitfalls

- Putting `initialKnown` inside `Location` fails on every branch: "Expecting LocationRole", plus an unknown-field warning. Move it to `Discovery`.
- If every location in a story start is hidden, the world validates with warning `game-state.invariant.invalid-choice` ("Every location in Story Start ... is hidden ..."). The start location is visible while the party is there and hidden after they leave unless a trigger reveals it.
- Alpha notes say new realms and regions start with Known off in Studio, while new locations start known (Alpha, Oct 28). Check the value you save.
- Do not read `Discovery` in a save (State Editor) to learn whether a place is known now. It kept the starting value after a `known-entity` reveal. Use the `known-entity` condition.

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; revision 24 on 2026-12-24): the same answers as beta and alpha to every place and faction probe. Survey through prod: 1,094 records.
- NPCs: on prod the starting flag is `NPC.initialKnown`. On beta (revision 30) and alpha it is `Discovery.initialKnown`, and `Discovery.hidden` on an NPC fails. Rollout: npc-shared-components.
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): this component, as on alpha; the beta starter world sets `Discovery.initialKnown` on its realm, region, location and faction. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: this component (compatibility revisions 2 and 3).
- prod before 2026-12-15, and beta before 2026-12-09: `initialKnown` on Realm, Region, Location, Faction, NPC; `hidden` on Location. The `known-entity`, `location-hidden`, `location-move`, `location-image` effects behave the same on all three branches.
- Patch notes: hidden locations (Alpha Oct 14, Beta Oct 16, Prod Oct 19, 2026); hidden realms (Oct 21 / 23 / 26); region discovery (Oct 28 / 29, Nov 2).

## Related

[`Place` record](place.md), [`Location` record](location.md), [`Region` record](region.md), [`Realm` record](realm.md), [`Faction` record](faction.md), [`known-entity` effect](../effects/known-entity.md), [`location-hidden` effect](../effects/location-hidden.md), [`known-entity` condition](../conditions/known-entity.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: unknown location and unknown region off the map; known-but-hidden location off the map with the condition true; unhide and reveal named them on the map; `Discovery` in the save unchanged by `known-entity` and by `location-hidden` set true; faction listed in the journal.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (via the places article).
- Wiki article places (evidence list): alpha starter world and validator probes of empty place components, Dec 8, 2026; field survey `Discovery.initialKnown` (1,091 records); alpha patch notes.
- Alpha starter world validated, draft and publish, Dec 8, 2026.
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).
