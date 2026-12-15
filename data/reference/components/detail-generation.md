---
id: component/DetailGeneration
kind: component
title: "DetailGeneration"
branches: [prod, beta, alpha]
status: recheck
tested: 2026-12-09 alpha v39 (rev 3), indirect only
updated: 2026-12-09
published_because: [tested, official]
---
# DetailGeneration

## What it is

`DetailGeneration` stores two settings that govern how much detail Voyage generates for an alpha location: `complexityType` and `detailType`. On prod and beta the same two names are plain fields on `Location`. No official source explains what they change in play.

## Where it lives

- `initialGameState.entities.<locationId>.components.DetailGeneration`, on Location entities only.
- Survey (2 worlds via alpha): 340 records, equal to the number of locations. Prod's `Location` survey shows `complexityType` and `detailType` on the same 340. The match is by name and count; no source states the mapping outright.
- The alpha starter location carries it; the prod starter location does not.

## Shape

| Field | Type | Values seen |
|---|---|---|
| `complexityType` | string | `complex` (310 records), `simple` (30). The starter uses `simple`. |
| `detailType` | string | The starter uses `basic`; a converted world read through alpha showed `detailed`. The full value set is not probed. |

Example (starter location component, validated on alpha at draft and publish, 2026-12-08; `complex` / `basic` validated too, 2026-12-09):

```json
"DetailGeneration": { "complexityType": "simple", "detailType": "basic" }
```

- Optional: three of the test world's five locations had no `DetailGeneration` and the world validated with 0 warnings (2026-12-09).
- Default seen on revision 3: a converted prod world read through the alpha host showed `complexityType` `complex` and `detailType` `detailed` on locations that had none. In the test world's save (State Editor), locations authored without the component showed none.

## How it works in play

Observed, not a controlled test. Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:

- Brightwater (`simple`, `basic`): after 9 turns there, its area list held only the three authored areas.
- Heron Ferry (`complex`, `basic`): after 3 turns there, it had a fourth area the engine created in play ("The Millrace Path", random 8-character id, parent Heron Ferry). In another run, the Party's `nearbyPaths` at Heron Ferry's landing also held an unknown 8-character id on the first turn there.
- The created area's name matched a detail of Brightwater (its millrace), not of Heron Ferry.
- An NPC that the story introduced at Heron Ferry had `needsDetailGeneration` true; one introduced at Brightwater had it false.

This fits "`simple` makes no new areas, `complex` does", but one location of each kind is not proof; the turns, actions and locations differed.

Not tested yet: a controlled test (two identical locations, one `simple` and one `complex`, same actions, count new areas and their text); what `detailType` changes; the allowed values (send wrong values to the validator).

## Pitfalls

- Do not copy the old `detailType` onto a faction: the alpha notes call it obsolete (Alpha, Sep 21) and on alpha it is an error on `Faction`; on prod and beta it is an unknown-field warning.
- `Quest.detailType` is a different field (`basic` or `detailed`, required on every quest). Do not mix the two value sets.
- A `complex` location may grow areas you did not write, with names borrowed from nearby places. If a location must keep only its authored areas, try `simple` and check the area list after a few turns.

## Branch notes

- alpha: separate component (revisions 2 and 3). prod and beta: `complexityType` and `detailType` directly on `Location`.

## Related

[`Location` record](location.md), [`Area` record](area.md), [`CircleCollider2D` record](circle-collider2d.md), [`Quest` record](quest.md), [`Faction` record](faction.md), [`Place` record](place.md), [Factions, NPC types, lore and relationships](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: State Editor area list (one engine-made area under the `complex` location, none under the `simple` one); Party `nearbyPaths`; NPC `needsDetailGeneration` values.
- Alpha read-back of a converted prod world, Dec 9, 2026 (test-world build notes): defaults `complex` / `detailed`.
- Alpha starter world validated, Dec 8, 2026 (`sources/alpha/examples/starter.json`).
- Field survey via alpha: 340 records; `complexityType` complex 310 / simple 30. Prod survey of `Location`: same counts.
- Wiki factions-and-lore ("Remove `detailType`"): alpha notes Sep 21, 2026.
