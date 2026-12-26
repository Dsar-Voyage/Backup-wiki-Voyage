---
id: component/CircleCollider2D
kind: component
title: "CircleCollider2D"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-23
published_because: [tested, official, patch-note]
---
# CircleCollider2D

## What it is

`CircleCollider2D` gives an alpha location a circular footprint on the map through one number, `radius`. On prod the same number is `Location.radius`; beta uses this component since December 9, 2026. The component name is a standard 2D-physics name; no official source says how Voyage uses it, but it matches `radius` by field name and count.

## Where it lives

- `initialGameState.entities.<locationId>.components.CircleCollider2D`, on locations only.
- Survey (2 worlds via alpha): 340 records, one per location. Prod `Location.radius`: 340.
- The starter location carries it with `radius` 1; the prod starter location has no `radius`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `radius` | number | yes inside the component (set on all 340) | Starter uses 1. Must be above 0; no upper limit found (1000 validates). Units are not documented. |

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
- `CircleCollider2D` on an Area fails with `spatial-edit` ("Collision shapes are managed by the game. Creators can change a location’s radius."), alpha and beta, 2026-12-10. With any mod listed in `mods` the same Area validates; empty `mods` before you trust the result.

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; compatibility revision 24 on 2026-12-23): on a Location only, the same answers as beta. `radius` 0.5, 50 and 1000 validate; 0 and -1 fail ("Expecting PositiveNumber"); on an Area it fails with `spatial-edit`. Live play on prod in this shape: not tested yet.
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): separate component, as on alpha. The beta starter world carries `CircleCollider2D` `{radius: 1}` on its location and validates. An Area with `CircleCollider2D` fails on both branches: `game-state.invariant.spatial-edit` "Collision shapes are managed by the game. Creators can change a location’s radius." A Location with no `CircleCollider2D` validates. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: separate component (revisions 2 and 3). prod, and beta before 2026-12-09: `radius` on `Location`.

## Related

[`Location` record](location.md), [`Transform` record](transform.md), [`DetailGeneration` record](detail-generation.md), [`Place` record](place.md)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: radius 1 and radius 3 locations drawn as the same plain dot; values kept in the save.
- Alpha read-back of a converted prod world, Dec 9, 2026 (test-world build notes): default `radius` 10.
- Alpha starter world validated, Dec 8, 2026.
- Field survey via alpha (340 records) and prod (`Location.radius`, 340).
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- `POST /validate` place mistake probes on beta (revision 4) and alpha (revision 3), draft, Dec 10, 2026: identical answers; with any entry in `mods` the `spatial-edit` checks are skipped (`beta_v4_mods_1210.txt`, `alpha_v4_mods_1210.txt`).
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools); the place and faction probes of Dec 21, 2026 rerun on prod at revision 24 (`rollout_probes_1223_prod.txt`).
