---
id: component/CircleCollider2D
kind: component
title: "CircleCollider2D"
branches: [beta, alpha]
status: recheck
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-09
published_because: [tested, official]
---
# CircleCollider2D

## What it is

`CircleCollider2D` gives an alpha location a circular footprint on the map through one number, `radius`. On prod and beta the same number is `Location.radius`. The component name is a standard 2D-physics name; no official source says how Voyage uses it, but it matches `radius` by field name and count.

## Where it lives

- `initialGameState.entities.<locationId>.components.CircleCollider2D`, on locations only.
- Survey (2 worlds via alpha): 340 records, one per location. Prod `Location.radius`: 340.
- The starter location carries it with `radius` 1; the prod starter location has no `radius`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `radius` | number | yes inside the component (set on all 340) | Starter uses 1. Units and allowed range are not documented. |

Example (validated on alpha at draft and publish, 2026-12-08; again inside the revision-2 upload converted to revision 3, 2026-12-09):

```json
"CircleCollider2D": { "radius": 1 }
```

Default seen on revision 3: a converted prod world read through the alpha host showed `radius` 10 on locations that had none. In the test world's save (State Editor), locations authored without the component showed none.

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: two locations with `radius` 1 and `radius` 3 drew as the same plain dot on the map; only the party's location was drawn bigger, as the "You" marker. The save kept the authored values. No difference in travel was seen: trips between locations took one turn each.

Not tested yet: large radii (10 and more), overlap of two circles, and any effect on travel distance or on what counts as "inside" a location.

## Pitfalls

- Do not assume this is a scene collider. The scene components (`Scene`, `Camera`, `Label`, `Image`, mesh) are a different feature (see [Scene objects and the story header](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html)).
- Do not expect a bigger pin from a small radius change: 1 and 3 looked the same.
- Keep the units in line with surveyed worlds; copy a real location's value instead of guessing.

## Branch notes

- alpha: separate component (revisions 2 and 3). prod and beta: `radius` on `Location`.

## Related

[`Location` record](location.md), [`Transform` record](transform.md), [`DetailGeneration` record](detail-generation.md), [`Place` record](place.md)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: radius 1 and radius 3 locations drawn as the same plain dot; values kept in the save.
- Alpha read-back of a converted prod world, Dec 9, 2026 (test-world build notes): default `radius` 10.
- Alpha starter world validated, Dec 8, 2026.
- Field survey via alpha (340 records) and prod (`Location.radius`, 340).
