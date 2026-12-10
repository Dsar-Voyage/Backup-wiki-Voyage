---
title: "Scene objects and the story header"
section: reference
branches: [alpha]
verified: 2026-12-10
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 7, 2026); story header notes on Production (Aug 25, 2026), Beta (Aug 25, 2026) and Alpha (Aug 20, 2026)"
  - "Official agent guide for alpha, entity component table, fetched 2026-12-08"
  - "Official OpenAPI contract for each branch, searched for scene fields, fetched 2026-12-08"
  - "Alpha starter world, link probes and field survey of Transform and SceneImages fields, 2026-12-08"
  - "Official alpha agent guide after compatibility revision 3 (Transform, which replaces the old sceneObjects list, is server-managed), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: a Transform on a faction was refused before validation (the message allows Transform.position.x and y only on a Location); scene records were not rerun"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 9, 2026), Studio no longer edits scene objects"
  - "Our own POST /validate runs, 2026-12-08 (alpha on compatibility revision 2): sceneObjects, scene, scenes and sceneSettings at the top of initialGameState (prod, beta, alpha); 43 guessed component names on alpha; Scene, Camera, Label, Image, MeshFilter and MeshRenderer sent empty or as numbers so the validator prints their types; the example on this page at draft and publish on alpha; Scene member counts 128 and 129; the same records on prod and beta"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
summary: "What the December 2026 Alpha patch notes say about sceneObjects and scene in Studio files, and the Scene, Camera, Label, Image and mesh components the alpha validator already accepts."
---
**Alpha only.** As of December 8, 2026, scene objects appear only in the Alpha patch notes. The published API contract and agent guide have no schema for them yet, but the alpha validator already knows a set of scene components. Prod and beta rejected all of them except `Image` on December 8, when beta still used the v38 layout. Beta moved to the v39 place layout on December 9 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)); we have not rerun the scene components there.

## What the patch notes say

The Alpha patch notes for December 7, 2026 add two things you can use in Studio files: `sceneObjects` and `scene`. With them you can put images, text labels and static 3D models in the story header.

A world can hold more than one scene set. Players see the most specific one for the party's current location.

The notes say nothing more. They do not give the field names, how "most specific" is decided, or limits on size or count.

The story header is the panel at the top of the story. Since August 2026, on all three branches, it collapses as you scroll away from the latest turn and comes back at the live edge.

## What the official sources show

We searched every official source checked into this wiki for `sceneObjects` and `scene`:

- **API contract:** None of the three branches' OpenAPI files has a `sceneObjects` or `scene` field.
- **Agent guide:** On December 8, only the alpha guide mentioned `sceneObjects`. Since December 9, beta's guide is the same as alpha's and mentions it too. Its component table lists `Transform` as the entity component that replaces an older list named `sceneObjects`. `Transform` is not a world definition. The guide listed it as creator-editable until compatibility revision 3 (December 9, 2026), which marks it "no, server-managed".
- **Validator probes and starter worlds:** No stored probe or starter world has a `sceneObjects` or `scene` record.

The guide does not say whether that older list is the same thing as the Studio-file `sceneObjects` in the patch notes. Don't assume they match.

## What the alpha validator accepts

`sceneObjects`, `scene`, `scenes` and `sceneSettings` placed at the top of `initialGameState` are only `game-state.schema.unknown-field` warnings ("may have no effect") on all three branches. As entity components, though, the alpha validator knows these. Each shape below is what the validator printed when we sent the component empty or as a number:

| Component | Fields the validator requires | Rules we saw |
| --- | --- | --- |
| `Scene` | `entityIds` (a list of entity ids), `cameraId` (string) | `cameraId` must name an entity with a `Camera`. Every member needs a `Transform` and must exist (`game-state.invariant.scene-member-missing`). An empty list validated. 128 members passed at draft and publish; 129 failed. |
| `Camera` | `nearClipPlane`, `farClipPlane` (numbers), plus either `projection: "perspective"` with `fieldOfView`, or `projection: "orthographic"` with `orthographicSize` | Requires a `Transform`. A `fieldOfView` of 60 passed; 0 and 180 failed. |
| `Label` | `text` (string) | Requires a `Transform`. |
| `Image` | `url` (string) | A scene image needs a `Transform` "to be drawn" (`game-state.invariant.scene-image-transform-missing`). A link on another host validated. |
| `MeshFilter` | `meshUrl` (string) | `MeshRenderer` requires it. The link "must use an official Latitude asset URL" (`game-state.invariant.scene-mesh-url`); an outside `.glb` link failed. |
| `MeshRenderer` | none (an empty object) | Requires `Transform` and `MeshFilter`. |

The other 38 names we tried, such as `SceneObject`, `SceneObjects`, `Model`, `Sprite`, `Text` and `Light`, are `game-state.entity.schema` errors ("Unknown component"). On prod and beta, `Scene`, `Camera`, `Label`, `MeshFilter`, `MeshRenderer` and `Transform` are unknown components. An `Image` with a `url` passed on prod and beta as well, but without `Scene` nothing there can use it.

A `Scene` validated both as a component on the starter location and as an entity of its own. No source says which of these the game reads, or how a scene on a location relates to "the most specific scene set". The component names fit what the notes describe (text labels, images and static 3D models), but no official source ties them to the header by name yet.

### Example

These records, added to the alpha starter world, validated with no errors or warnings at draft and publish on alpha on 2026-12-08, on compatibility revision 2. They may no longer validate: since revision 3, a `Transform` on any entity other than a Location was refused before validation (see [The Transform component on alpha](#the-transform-component-on-alpha)). We have not rerun them. They put a label and an image in a scene on the location `loc00001`. Validation shows the shape is accepted; we have not seen it in play.

```json
"cam00001": { "id": "cam00001", "components": {
  "Camera": { "nearClipPlane": 0.1, "farClipPlane": 100, "projection": "perspective", "fieldOfView": 60 },
  "Transform": { "position": { "x": 0, "y": 0, "z": 0 }, "rotation": { "x": 0, "y": 0, "z": 0 }, "scale": { "x": 1, "y": 1, "z": 1 }, "parentId": "loc00001" }
} },
"lab00001": { "id": "lab00001", "components": {
  "Label": { "text": "Gullhaven" },
  "Transform": { "position": { "x": 1, "y": 0, "z": 0 }, "rotation": { "x": 0, "y": 0, "z": 0 }, "scale": { "x": 1, "y": 1, "z": 1 }, "parentId": "loc00001" }
} },
"img00001": { "id": "img00001", "components": {
  "Image": { "url": "https://example.com/scene/harbor-sign.png" },
  "Transform": { "position": { "x": 2, "y": 0, "z": 0 }, "rotation": { "x": 0, "y": 0, "z": 0 }, "scale": { "x": 1, "y": 1, "z": 1 }, "parentId": "loc00001" }
} }
```

And on the existing location `loc00001`, next to its other components:

```json
"Scene": { "entityIds": ["lab00001", "img00001"], "cameraId": "cam00001" }
```

An orthographic camera (`"projection": "orthographic", "orthographicSize": 5` instead of `fieldOfView`) validated too.

## The Transform component on alpha

**Since compatibility revision 3** ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), the agent guide marks `Transform` (the component that replaces the old `sceneObjects` list) as server-managed, not creator-editable. Places now name their parents on their role components (`Region.parentRealm`, `Location.parentRegion`, `Area.parentLocation`), and only Locations expose `Transform.position.x` and `.y`. A `Transform` on another entity, a faction in our probe, was refused before validation with 400 `invalid_game_state`: "Entity fact0001 can only supply components.Transform.position.x and y on a Location." The same notes say Studio no longer lets you edit scene objects, collision shapes, rotation or scale. We have not tested scene records on revision 3. Beta moved to the same place layout on December 9, and its guide marks `Transform` the same way. On beta (December 10), the same faction with a `Transform` validated with no errors or warnings, unlike alpha. The beta notes do not mention scene objects.

The rest of this section describes revision 2 (December 8). In the alpha starter world, the realm, region, location, areas and faction each carried a `Transform`:

```json
"Transform": {
  "position": { "x": 0, "y": 0, "z": 0 },
  "rotation": { "x": 0, "y": 0, "z": 0 },
  "scale": { "x": 1, "y": 1, "z": 1 }
}
```

Most real records also carried a `parentId`. The revision 2 alpha guide said an Area's `Transform.parentId` held its Location's entity ID. The alpha link probes showed the same for a Region under a Realm and a Location under a Region.

A `parentId` that pointed at an entity without a `Transform` failed validation at both stages. The error code is `game-state.entity.invariant`. Scene cameras, labels, images and meshes needed a `Transform` as well; ours used the location as `parentId`.

## Don't confuse these

- **Location images:** The alpha field survey shows a `SceneImages` component on places. It holds an `establishingShot` and a `map`, each with an `imageUrl` and a crop. No source links it to story-header scene objects, and it is a different component from `Scene` and `Image`.
- **The scene strip:** The row of NPC portraits in a scene is a separate system. See [The scene strip and NPC placement (v38)](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).

## Until the schema is published

The alpha validator accepts the components above, but neither the contract nor the agent guide documents them, and we have not seen a scene in play. Build scene objects in Studio, where the feature was announced, and compare what Studio saves with this page before you hand-write them into a world you save through the Creator API. Run the validator on a copy first. Prod and beta reject these components (all but `Image`), so don't add them to a world on those branches.

## Summary

- Since December 7, 2026 on alpha, `sceneObjects` and `scene` in Studio files can add images, text labels and static 3D models to the story header. Players see the most specific scene set for the party's current location.
- No published API contract, guide, probe or starter world has a schema for them yet.
- The alpha validator already knows `Scene` (`entityIds` up to 128, `cameraId`), `Camera`, `Label`, `Image`, `MeshFilter` and `MeshRenderer`. On revision 2 each member needed a `Transform`; since revision 3 the server manages `Transform`, and we have not rerun scene records. Mesh links must be official Latitude asset URLs. Prod and beta rejected all of them except `Image` (December 8, beta still on v38).
- Top-level `sceneObjects` or `scene` fields are only unknown-field warnings on every branch.
- The alpha agent guide maps an older `sceneObjects` list to the `Transform` component, which is server-managed since compatibility revision 3, but it does not say this is the header feature.

**Read more:** [Working with the v38 entity format](v38-entities.md), [Images, uploads and approval](images-uploads.md), [The scene strip and NPC placement (v38)](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html), [Places](places.md).
