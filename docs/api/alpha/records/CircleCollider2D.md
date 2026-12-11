# Companion component `CircleCollider2D` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-11 UTC.

## What it is

`CircleCollider2D` gives an alpha location a circular footprint on the map through one number, `radius`. On prod and beta the same number is `Location.radius`. The component name is a standard 2D-physics name; no official source says how Voyage uses it, but it matches `radius` by field name and count. [official]

## Where it lives

- `initialGameState.entities.<locationId>.components.CircleCollider2D`, on locations only. [official]
- Survey (2 worlds via alpha): 340 records, one per location. Prod `Location.radius`: 340. [survey]
- The starter location carries it with `radius` 1; the prod starter location has no `radius`. [official]

## Shape

Example (validated on alpha at draft and publish, 2026-12-08; again inside the revision-2 upload converted to revision 3, 2026-12-09): [validator 2026-12-09]

```json
"CircleCollider2D": { "radius": 1 }
```

Default seen on revision 3: a converted prod world read through the alpha host showed `radius` 10 on locations that had none. In the test world's save (State Editor), locations authored without the component showed none. [validator 2026-12-11]

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: two locations with `radius` 1 and `radius` 3 drew as the same plain dot on the map; only the party's location was drawn bigger, as the "You" marker. The save kept the authored values. No difference in travel was seen: trips between locations took one turn each. [tested alpha v39 2026-12-09] [retest due]

Not tested yet: large radii (10 and more), overlap of two circles, and any effect on travel distance or on what counts as "inside" a location. [not yet tested]

## Pitfalls

- Do not assume this is a scene collider. The scene components (`Scene`, `Camera`, `Label`, `Image`, mesh) are a different feature (see Scene objects and the story header). [tested alpha v39 2026-12-09] [retest due]
- Do not expect a bigger pin from a small radius change: 1 and 3 looked the same. [tested alpha v39 2026-12-09] [retest due]
- Keep the units in line with surveyed worlds; copy a real location's value instead of guessing. [survey]

## Branch notes

- alpha: separate component (revisions 2 and 3). prod and beta: `radius` on `Location`. [validator 2026-12-11]

Evidence:
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: radius 1 and radius 3 locations drawn as the same plain dot; values kept in the save.
- Alpha read-back of a converted prod world, Dec 9, 2026 (test-world build notes): default `radius` 10.
- Alpha starter world validated, Dec 8, 2026.
- Field survey via alpha (340 records) and prod (`Location.radius`, 340).
