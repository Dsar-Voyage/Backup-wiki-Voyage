# Companion component `NPCLevelRange` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC.

## What it is

`NPCLevelRange` holds the minimum and maximum level of the NPCs Voyage generates in an alpha place. It is the alpha form of the prod field `Region.npcLevelRange`, and on alpha a location can carry its own range. The map shows a region's range next to its name. [official]

## Where it lives

- `initialGameState.entities.<id>.components.NPCLevelRange`, on a region or a location. [official]
- Survey (2 worlds via alpha): 443 records. Prod shows `npcLevelRange` on 191 regions only. The alpha component-set listing also shows `NPCLevelRange` on at least 244 locations, so alpha carries it on locations where the prod read did not. [survey]
- Optional. [official]

## Shape

Example (a region, validated on alpha at draft and publish, 0 errors, 0 warnings, 2026-12-08; a region 7-9 and a location 40-42 validated inside a revision-2 upload converted to revision 3, 2026-12-09): [validator 2026-12-09]

```json
"NPCLevelRange": { "min": 1, "max": 5 }
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (random encounters off; NPCs came from the story): [tested alpha v39 2026-12-09] [retest due]

- Region range 7-9: the map title read "Lanternmere Vale (Lvl 7-9)". A stranger the story introduced in a town of that region with no range of its own was created at level 7 (`hpMax` 150, tier `average`). [tested alpha v39 2026-12-09] [retest due]
- Location range 40-42 inside that same region: a stranger the story introduced at that location was created at level 40 (`hpMax` 546, tier `average`). The location's range won over the region's. [tested alpha v39 2026-12-09] [retest due]
- The story header shows no level range. [tested alpha v39 2026-12-09] [retest due]

Not tested yet: NPCs from random encounters; whether generated levels spread over the range or sit at `min` (both cases landed on `min`); a location range shown anywhere on the map; a region range outside the party's level band. [not yet tested]

- Tested (v38, prod, round 6, Dec 9, 2026): a region with `npcLevelRange` 40-45: the first NPC generated there (a shepherd) was level 40, tier weak, 273 health. Again the minimum. [tested prod v38 2026-12-09] [retest due]

## Pitfalls

- It is not an NPC field. NPC `level` lives in the NPC record, and authored NPCs keep their own `level`. [tested alpha v39 2026-12-09] [retest due]
- A location range overrides its region's range for NPCs created there. A high range on one location puts much stronger strangers in that spot than the map's region label suggests (40 inside a "Lvl 7-9" region). [tested alpha v39 2026-12-09] [retest due]

## Branch notes

- alpha: component on regions and locations (revisions 2 and 3). prod and beta: `Region.npcLevelRange` with `min` and `max`. Map headers show a region's range (Prod notes, Sep 3, 2026). [validator 2026-09-03]

Evidence:
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: map title "(Lvl 7-9)"; story-introduced NPCs at level 7 (region range) and level 40 (location range), read in the State Editor.
- Wiki region-maps: alpha region with `NPCLevelRange`, validated at draft and publish, Dec 8, 2026.
- Field survey via alpha (443 records) vs prod (`npcLevelRange`, 191); prod notes Sep 3, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 5: region range 40-45 gave a level 40 NPC.
