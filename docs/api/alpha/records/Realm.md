# Record `Realm` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Realm

### What it is

A realm is the top level of the map: a large area that holds regions. A world needs at least one. Players discover realms, and a realm's map stays hidden until the party finds it. [official]

### Where it lives

- Prod and beta: entity with a `Realm` component. A region links up to it with `Region.realm` (realm id). [official]
- Alpha: `Realm` is an empty role component on a place entity (see `Place` record); the realm's text and position live in `Name` record, `Description` record, `Transform` record and `Discovery` record. A region names its realm in `Region.parentRealm` (compatibility revision 3, since 2026-12-09); on revision 2 it was the region's `Transform.parentId`. [official]
- Triggers: `known-entity` (effect and condition) accepts a realm id; `party-realm` effect and condition track the party's realm; `npc-realm` condition matches an NPC's realm by id. [official]
### Fields

- <a id="f-record-Realm-name"></a>`name` (string; optional)
- <a id="f-record-Realm-basicInfo"></a>`basicInfo` (string; optional): No length limit hit at 10,000 characters.
- <a id="f-record-Realm-initialKnown"></a>`initialKnown` (boolean; optional): Set on all 35 surveyed. A string like `"no"` fails: "Expecting boolean". `hidden` on a Realm draws an unknown-field warning.
- Required companion components: Realm requires Place.; Realm requires Name.; Realm requires Description.; Realm requires Transform. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "realm001": {
  "id": "realm001",
  "components": {
   "Realm": {},
   "Place": {},
   "Name": {
    "name": "The Known Lands"
   },
   "Description": {
    "text": "The only realm in this starter world."
   },
   "Discovery": {
    "initialKnown": true
   }
  }
 }
}
```

### Shape

Example (the starter realm, validated at draft and publish on prod, beta and alpha layouts, 2026-12-08; prod and beta shape shown): [validator 2026-12-08]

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

Alpha shape of the same realm, revision 3: `{"Realm": {}, "Place": {}, "Name": {"name": ...}, "Description": {"text": ...}, "Discovery": {"initialKnown": true}}`, with no `Transform` (a realm `Transform` fails at import on revision 3). Revision 2 added `"Transform": {position, rotation, scale}` (validated on alpha 2026-12-08). [validator 2026-12-08]

### How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): one story mention of an undiscovered region and its realm discovered both; the realm list then showed the realm as "Known, Heard of, not visited". `known-entity` gave no XP (`locationDiscoveryXP` applies to locations). [tested prod v38 2026-12-09] [retest due]

Patch notes (not tested by us): undiscovered realms and their maps stay hidden until players find them (Prod Oct 26, Beta Oct 23, Alpha Oct 21, 2026); a realm is discovered when the narrator mentions it in the latest story message even if its region was already known (Alpha Oct 28). [patch note, untested]

- Tested (v38, prod, round 6, Dec 9, 2026): `party-realm` set to another realm changed the party's realm but not its region: the party stayed in a region of the old realm, at a location of that region ("Sea-gate" area). The `party-realm` condition matched the new realm's id, never its name. [tested prod v38 2026-12-09] [retest due]

Not tested yet: realm-level travel points, realm art, moving into an unknown realm. [not yet tested]

### Pitfalls

- No `realm-hidden` effect exists; `known-entity` is the only trigger control for realms. [tested prod v38 2026-12-09] [retest due]
- On alpha, new realms start with Known off in Studio (Alpha Oct 28). Set `Discovery.initialKnown` deliberately. [tested alpha]
- A realm without a region has nothing to explore; check the world map after adding one. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- prod and beta (v38): `Realm` record with `name`, `basicInfo`, `initialKnown`. [validator 2026-12-22]
- alpha (v39): place entity, see Shape. Same trigger shapes and results. Live play on alpha (Dec 9, 2026) showed the realm name in the map's realm selector ("Choose realm, currently viewing ..."). [tested alpha v39 2026-12-09] [retest due]

Evidence:
- Validator probe of empty Realm on each branch (`docs/api/<branch>/records/Realm.json`), Dec 8, 2026; starter world validated draft and publish on all three branches.
- Field survey: 35 realms on each branch (`initialKnown` 35, `basicInfo` 35).
- Live play, private production test world, engine v38, Dec 8-9, 2026 (places and region-maps articles).
- Patch notes: Prod Oct 26, Beta Oct 23, Alpha Oct 21 and Oct 28, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 6: party-realm alone does not move the region.
