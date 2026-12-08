---
title: "Scene objects and the story header"
section: reference
branches: [alpha]
verified: 2026-12-08
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 7, 2026); story header notes on Production (Aug 25, 2026), Beta (Aug 25, 2026) and Alpha (Aug 20, 2026)"
  - "Official agent guide for alpha, entity component table, fetched 2026-12-08"
  - "Official OpenAPI contract for each branch, searched for scene fields, fetched 2026-12-08"
  - "Alpha starter world, link probes and field survey of Transform and SceneImages fields, 2026-12-08"
summary: "What the December 2026 Alpha patch notes say about sceneObjects and scene in Studio files, and what the official sources do and do not show yet."
---
**Alpha only.** As of December 8, 2026, scene objects appear only in the Alpha patch notes. The published API contract has no schema for them yet.

## What the patch notes say

The Alpha patch notes for December 7, 2026 add two things you can use in Studio files: `sceneObjects` and `scene`. With them you can put images, text labels and static 3D models in the story header.

A world can hold more than one scene set. Players see the most specific one for the party's current location.

The notes say nothing more. They do not give the field names inside a scene object or a scene, how "most specific" is decided, or limits on size or count.

The story header is the panel at the top of the story. Since August 2026, on all three branches, it collapses as you scroll away from the latest turn and comes back at the live edge.

## What the official sources show

We searched every official source checked into this wiki for `sceneObjects` and `scene`:

- **API contract:** None of the three branches' OpenAPI files has a `sceneObjects` or `scene` field.
- **Agent guide:** Only the alpha guide mentions `sceneObjects`. Its component table lists `Transform` as the entity component that replaces an older list named `sceneObjects`. `Transform` is creator-editable and is not a world definition.
- **Validator probes and starter worlds:** No probe or starter world has a `sceneObjects` or `scene` record.

The guide does not say whether that older list is the same thing as the Studio-file `sceneObjects` in the patch notes. Don't assume they match.

## The Transform component on alpha

What the sources do show is the `Transform` component itself. In the alpha starter world, the realm, region, location, areas and faction each carry one:

```json
"Transform": {
  "position": { "x": 0, "y": 0, "z": 0 },
  "rotation": { "x": 0, "y": 0, "z": 0 },
  "scale": { "x": 1, "y": 1, "z": 1 }
}
```

Most real records also carry a `parentId`. The alpha guide says an Area's `Transform.parentId` holds its Location's entity ID. The alpha link probes show the same for a Region under a Realm and a Location under a Region.

A `parentId` that points at an entity without a `Transform` fails validation at both stages. The error code is `game-state.entity.invariant`.

None of this proves how a header scene object is built. It shows only the component the alpha guide maps to the old `sceneObjects` list.

## Don't confuse these

- **Location images:** The alpha field survey shows a `SceneImages` component on places. It holds an `establishingShot` and a `map`, each with an `imageUrl` and a crop. No source links it to story-header scene objects.
- **The scene strip:** The row of NPC portraits in a scene is a separate system. See [The scene strip and NPC placement (v38)](../engine/scene-strip.md).

## Until the schema is published

Build scene objects in Studio, where the feature was announced. Don't hand-write `sceneObjects` or `scene` into a world you save through the Creator API yet. Run the validator on a copy first if you try. The wiki will add field details here once the schema is published.

## Summary

- Since December 7, 2026 on alpha, `sceneObjects` and `scene` in Studio files can add images, text labels and static 3D models to the story header.
- Players see the most specific scene set for the party's current location.
- No published API contract, probe or starter world has a schema for them yet.
- The alpha agent guide maps an older `sceneObjects` list to the `Transform` component (position, rotation, scale, and usually `parentId`), but it does not say this is the header feature.

**Read more:** [Working with the v38 entity format](../guides/v38-entities.md), [Images, uploads and approval](../engine/images-uploads.md), [The scene strip and NPC placement (v38)](../engine/scene-strip.md).
