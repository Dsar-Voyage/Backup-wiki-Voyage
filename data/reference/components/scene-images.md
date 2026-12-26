---
id: component/SceneImages
kind: component
title: "SceneImages"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-24
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# SceneImages

## What it is

`SceneImages` holds the artwork of a place: a `map` image for a region and an `establishingShot` for locations and areas. All three branches use it. It replaced the `images` object (`images.map`, `images.establishingShot`). It is not the story-header scene system (`Scene`, `Image`, `Label`); see [Scene objects and the story header](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html).

## Where it lives

- `initialGameState.entities.<id>.components.SceneImages`.
- Survey (2 worlds via alpha): 2,977 records, equal to prod's image counts: 764 regions + 316 locations + 1,897 areas.
- Optional on a place.

## Shape

| Field | Type | Notes |
|---|---|---|
| `map` | object | Regions. `imageUrl` (string) and `crop`. 764 records. |
| `establishingShot` | object | Locations and areas. `imageUrl` and `crop`. 2,213 records (`imageUrl` set on 2,011). |
| `<either>.crop.focus.x`, `.y` | number | Crop focus point. |
| `<either>.crop.zoom` | number | Crop zoom. |

- `imageUrl` is optional inside the object: a `SceneImages` with a `crop` and no `imageUrl` validated on alpha, compatibility revision 3 (2026-12-09).
- Field notes note (v37): a region map needs a `crop`; without it the draft failed, and `{focus: {x: 50, y: 50}, zoom: 100}` passed. The wiki example uses `{"focus": {"x": 0.5, "y": 0.5}, "zoom": 1}`. The two scales differ; which one the engine expects on alpha is unsettled (see Pitfalls).

Example (an alpha region with a map; validated at draft and publish on alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"SceneImages": {
  "map": {
    "imageUrl": "https://images.aidungeon.com/user_content/your-upload.png",
    "crop": { "focus": { "x": 0.5, "y": 0.5 }, "zoom": 1 }
  }
}
```

Image links: record image fields are stored as short `uploads/<uid>/<file>` links after compatibility revision 22; the `location-image` effect wants an official Latitude image URL (see [`location-image` effect](../effects/location-image.md)).
Each art field works only on its own place type (all branches, 2026-12-24): `map` on a region, `establishingShot` on a location or area. Anywhere else, including realms and factions, it fails: "SceneImages.map is managed by the game for this entity." (`game-state.invariant.spatial-edit`). `crop` is required inside either object ("Expecting { focus: { x: number, y: number }, zoom: number }").

## How it works in play

Not tested yet in this component form. The alpha test world of Dec 9, 2026 had no approved images (image approval is per world), so its run did not use this component. In that run's save the start location carried a `SceneImages.establishingShot` entry that the world file did not author; what the server put in it was not read.

Live observations on prod (the same art fields): in tester runs on default display settings (Nov 2026) players saw the location's image, not the area's own art; area art showed only after the player turned that display option on. In October 2026 play, region maps with feathering on showed blurred edges; with `regionMapBorderFeatheringEnabled` false neighboring maps lined up. Undiscovered regions and locations hide their images in play (alpha notes Oct 28). Not tested: any of these through `SceneImages`.

## Pitfalls

- The wiki example crop (0-1 focus, zoom 1) and the field notes note (0-100 focus, zoom 100) disagree. The validator accepts both, and also a negative focus and zoom 0 (all branches, 2026-12-24), so it cannot tell you which is right. Use values copied from a Studio-saved record.
- Do not put something a player must see only in area art.
- No effect changes region map art; `location-image` changes only location or area art.

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; revision 24 on 2026-12-24): the same answers as beta and alpha. Survey through prod: `establishingShot` 2,213, `map` 764. The old `images` object inside `Location` fails ("Expecting LocationRole").
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): `SceneImages` component, as on alpha (survey: `establishingShot` 2,213, `map` 764 on both branches). beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: `SceneImages` component (revisions 2 and 3). prod before 2026-12-15, and beta before 2026-12-09: `images` object on Region (`map`), Location and Area (`establishingShot`).

## Related

[`Region` record](region.md), [`Location` record](location.md), [`Area` record](area.md), [`Place` record](place.md), [`location-image` effect](../effects/location-image.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [Images, uploads and approval](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/images-uploads.html), [Scene objects and the story header](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-objects.html)

## Evidence

- `POST /validate` on alpha, revision 3, Dec 9, 2026 (test-world build notes): crop without `imageUrl` valid.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: State Editor listed `SceneImages.establishingShot` on the start location (not authored); no images shown or tested.
- Alpha field survey: 2,977 `SceneImages` records, `map` and `establishingShot` fields.
- Wiki region-maps: alpha region with `SceneImages.map`, validated at draft and publish, Dec 8, 2026; tester runs Nov 2026; live play Oct 2026.
- Field notes, "Locations and maps" (crop required, v37).
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
