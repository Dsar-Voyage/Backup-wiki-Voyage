---
id: component/Realm
kind: component
title: "Realm"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-27
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Realm

## What it is

A realm is the top level of the map: a large area that holds regions. A world needs at least one. Players discover realms, and a realm's map stays hidden until the party finds it.

## Where it lives

- Entity with an empty `Realm` component plus `Place`, `Name` and `Description` (same on all branches). Text and visibility are separate components: [`Name` record](name.md), [`Description` record](description.md), [`Discovery` record](discovery.md), optional [`Secrets` record](secrets.md).
- A region names its realm in `Region.parentRealm`.
- Triggers: `known-entity` (effect and condition) accepts a realm id; `party-realm` effect and condition track the party's realm; `npc-realm` condition matches an NPC's realm by id.

## Shape

| Component | Field | Required | Notes |
|---|---|---|---|
| `Realm` | none; write `{}` | yes | Any field in it is an error. |
| `Place` | none; write `{}` | yes | Marks the entity as a place. |
| `Name` | `name` | yes | |
| `Description` | `text` | yes | The old `basicInfo`. No length limit hit at 10,000 characters on the old field. |
| `Discovery` | `initialKnown` | no | Set on all 35 surveyed realms. `hidden` fails on a realm. |
| `Secrets` | `text` | no | Validates; not in the old layout. |

Prod requires `Place`, `Name` and `Description`: leaving one out is an error such as "Realm requires Place." The agent guides call them required on beta and alpha too, but there the validator says nothing.

Example (a second realm, validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27):

```json
"realm002": {
  "id": "realm002",
  "components": {
    "Realm": {},
    "Place": {},
    "Name": {
      "name": "The Drowned Lands"
    },
    "Description": {
      "text": "A sunken realm."
    },
    "Discovery": {
      "initialKnown": false
    }
  }
}
```

## How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it.

Live play on a private production test world (v38, Dec 8-9, 2026): one story mention of an undiscovered region and its realm discovered both; the realm list then showed the realm as "Known, Heard of, not visited". `known-entity` gave no XP (`locationDiscoveryXP` applies to locations).

Patch notes (not tested by us): undiscovered realms and their maps stay hidden until players find them (Prod Oct 26, Beta Oct 23, Alpha Oct 21, 2026); a realm is discovered when the narrator mentions it in the latest story message even if its region was already known (Alpha Oct 28).

- Tested (v38, prod, round 6, Dec 9, 2026): `party-realm` set to another realm changed the party's realm but not its region: the party stayed in a region of the old realm, at a location of that region ("Sea-gate" area). The `party-realm` condition matched the new realm's id, never its name.

Not tested yet: realm-level travel points, realm art, moving into an unknown realm.

## Pitfalls

- The old flat record (`name`, `basicInfo`, `initialKnown` inside `Realm`) fails on all three branches: "Expecting EmptyPlaceRole".
- No `realm-hidden` effect exists; `known-entity` is the only trigger control for realms.
- New realms start with Known off in Studio (Alpha Oct 28). Set `Discovery.initialKnown` deliberately.
- A realm without a region has nothing to explore; check the world map after adding one.
- Leave `Transform` out. A position such as (10, 5) fails on all three branches with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). Position (0, 0) validates, so a clean result there proves nothing.

## Branch notes

- Component layout: alpha and beta since December 9, 2026, prod since December 15. Rollouts: place-parents-v39, faction-presence.
- Same shape on all branches; only prod reports a missing companion component.
- Live play on alpha (v39, Dec 9, 2026) showed the realm name in the map's realm selector ("Choose realm, currently viewing ...").

## Related

[`Region` record](region.md), [`Location` record](location.md), [`Discovery` record](discovery.md), [`Place` record](place.md), [`known-entity` effect](../effects/known-entity.md), [`party-realm` effect](../effects/party-realm.md), [`npc-realm` condition](../conditions/npc-realm.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Validator probe of empty Realm on each branch (`docs/api/<branch>/records/Realm.json`), Dec 8, 2026; starter world validated draft and publish on all three branches.
- Field survey: 35 realms on each branch (`initialKnown` 35, `basicInfo` 35).
- Live play, private production test world, engine v38, Dec 8-9, 2026 (places and region-maps articles).
- Patch notes: Prod Oct 26, Beta Oct 23, Alpha Oct 21 and Oct 28, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 6: party-realm alone does not move the region.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).
