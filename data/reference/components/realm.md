---
id: component/Realm
kind: component
title: "Realm"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Realm

## What it is

A realm is the top level of the map: a large area that holds regions. A world needs at least one. Players discover realms, and a realm's map stays hidden until the party finds it.

## Where it lives

- Prod and beta: entity with a `Realm` component. A region links up to it with `Region.realm` (realm id).
- Alpha: `Realm` is an empty role component on a place entity (see [`Place` record](place.md)); the realm's text and position live in [`Name` record](name.md), [`Description` record](description.md), [`Transform` record](transform.md) and [`Discovery` record](discovery.md). A region names its realm in `Region.parentRealm` (compatibility revision 3, since 2026-12-09); on revision 2 it was the region's `Transform.parentId`.
- Triggers: `known-entity` (effect and condition) accepts a realm id; `party-realm` effect and condition track the party's realm; `npc-realm` condition matches an NPC's realm by id.

## Shape

Prod and beta (fields from the validator's empty-record probe and the field survey of 35 realms):

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `basicInfo` | string | yes | No length limit hit at 10,000 characters. |
| `initialKnown` | boolean | no | Set on all 35 surveyed. A string like `"no"` fails: "Expecting boolean". `hidden` on a Realm draws an unknown-field warning. |

Example (the starter realm, validated at draft and publish on prod, beta and alpha layouts, 2026-12-08; prod and beta shape shown):

```json
"realm001": {
  "id": "realm001",
  "components": {
    "Realm": {
      "name": "The Known Lands",
      "basicInfo": "The only realm in this starter world."
    }
  }
}
```

Alpha shape of the same realm, revision 3: `{"Realm": {}, "Place": {}, "Name": {"name": ...}, "Description": {"text": ...}, "Discovery": {"initialKnown": true}}`, with no `Transform` (a realm `Transform` fails at import on revision 3). Revision 2 added `"Transform": {position, rotation, scale}` (validated on alpha 2026-12-08).

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): one story mention of an undiscovered region and its realm discovered both; the realm list then showed the realm as "Known, Heard of, not visited". `known-entity` gave no XP (`locationDiscoveryXP` applies to locations).

Patch notes (not tested by us): undiscovered realms and their maps stay hidden until players find them (Prod Oct 26, Beta Oct 23, Alpha Oct 21, 2026); a realm is discovered when the narrator mentions it in the latest story message even if its region was already known (Alpha Oct 28).

- Tested (v38, prod, round 6, Dec 9, 2026): `party-realm` set to another realm changed the party's realm but not its region: the party stayed in a region of the old realm, at a location of that region ("Sea-gate" area). The `party-realm` condition matched the new realm's id, never its name.

Not tested yet: realm-level travel points, realm art, moving into an unknown realm.

## Pitfalls

- No `realm-hidden` effect exists; `known-entity` is the only trigger control for realms.
- On alpha, new realms start with Known off in Studio (Alpha Oct 28). Set `Discovery.initialKnown` deliberately.
- A realm without a region has nothing to explore; check the world map after adding one.

## Branch notes

- prod and beta (v38): `Realm` record with `name`, `basicInfo`, `initialKnown`.
- alpha (v39): place entity, see Shape. Same trigger shapes and results. Live play on alpha (Dec 9, 2026) showed the realm name in the map's realm selector ("Choose realm, currently viewing ...").

## Related

[`Region` record](region.md), [`Location` record](location.md), [`Discovery` record](discovery.md), [`Place` record](place.md), [`known-entity` effect](../effects/known-entity.md), [`party-realm` effect](../effects/party-realm.md), [`npc-realm` condition](../conditions/npc-realm.md), [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Validator probe of empty Realm on each branch (`docs/api/<branch>/records/Realm.json`), Dec 8, 2026; starter world validated draft and publish on all three branches.
- Field survey: 35 realms on each branch (`initialKnown` 35, `basicInfo` 35).
- Live play, private production test world, engine v38, Dec 8-9, 2026 (places and region-maps articles).
- Patch notes: Prod Oct 26, Beta Oct 23, Alpha Oct 21 and Oct 28, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 6: party-realm alone does not move the region.
