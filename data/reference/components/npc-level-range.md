---
id: component/NPCLevelRange
kind: component
title: "NPCLevelRange"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-23
published_because: [tested, official]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# NPCLevelRange

## What it is

`NPCLevelRange` holds the minimum and maximum level of the NPCs Voyage generates in an alpha place. It is the alpha form of the prod field `Region.npcLevelRange`, and on alpha a location can carry its own range. The map shows a region's range next to its name.

## Where it lives

- `initialGameState.entities.<id>.components.NPCLevelRange`, on a region or a location.
- Survey (2 worlds via alpha): 443 records. Prod shows `npcLevelRange` on 191 regions only. The alpha component-set listing also shows `NPCLevelRange` on at least 244 locations, so alpha carries it on locations where the prod read did not.
- Optional.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `min` | number | yes | Lowest level. A whole number from 1. |
| `max` | number | yes | Highest level. A whole number, not below `min`. 1000 validated. |

Example (a region, validated on alpha at draft and publish, 0 errors, 0 warnings, 2026-12-08; a region 7-9 and a location 40-42 validated inside a revision-2 upload converted to revision 3, 2026-12-09):

```json
"NPCLevelRange": { "min": 1, "max": 5 }
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026 (random encounters off; NPCs came from the story):

- Region range 7-9: the map title read "Lanternmere Vale (Lvl 7-9)". A stranger the story introduced in a town of that region with no range of its own was created at level 7 (`hpMax` 150, tier `average`).
- Location range 40-42 inside that same region: a stranger the story introduced at that location was created at level 40 (`hpMax` 546, tier `average`). The location's range won over the region's.
- The story header shows no level range.

Not tested yet: NPCs from random encounters; whether generated levels spread over the range or sit at `min` (both cases landed on `min`); a location range shown anywhere on the map; a region range outside the party's level band.

- Tested (v38, prod, round 6, Dec 9, 2026): a region with `npcLevelRange` 40-45: the first NPC generated there (a shepherd) was level 40, tier weak, 273 health. Again the minimum.

## Pitfalls

- It is not an NPC field. NPC `level` lives in the NPC record, and authored NPCs keep their own `level`.
- 0, negative and fractional levels fail: "NPC level range must use positive whole numbers." (`game-state.invariant.npc-level-range-number`). `min` above `max` fails with `npc-level-range-order`. A missing `min` or `max` fails too. Equal values validate.
- On a realm, area or faction it fails with `spatial-edit`: "NPCLevelRange.min is managed by the game for this entity."
- A location range overrides its region's range for NPCs created there. A high range on one location puts much stronger strangers in that spot than the map's region label suggests (40 inside a "Lvl 7-9" region).

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; compatibility revision 24 on 2026-12-23): this component on regions and locations, the same answers as beta and alpha (3-7 validated on both at draft and publish). The old `Region.npcLevelRange` now fails ("Expecting RegionRole"). Live play on prod in this shape: not tested yet.
- alpha: component on regions and locations (revisions 2 and 3). prod and beta before v39: `Region.npcLevelRange` with `min` and `max`. Map headers show a region's range (Prod notes, Sep 3, 2026).

## Related

[`Region` record](region.md), [`Location` record](location.md), [`NPC` record](npc.md), [`Place` record](place.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: map title "(Lvl 7-9)"; story-introduced NPCs at level 7 (region range) and level 40 (location range), read in the State Editor.
- Wiki region-maps: alpha region with `NPCLevelRange`, validated at draft and publish, Dec 8, 2026.
- Field survey via alpha (443 records) vs prod (`npcLevelRange`, 191); prod notes Sep 3, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 5: region range 40-45 gave a level 40 NPC.
- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools); the place and faction probes of Dec 21, 2026 rerun on prod at revision 24 (`rollout_probes_1223_prod.txt`).
