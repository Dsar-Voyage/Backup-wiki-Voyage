---
id: component/Image
kind: component
title: "Image"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-26
published_because: [official, patch-note]
---
# Image

## What it is

`Image` holds the address of a record's picture. Items, NPCs and (on alpha) premade characters use it.

## Where it lives

On these entities:

| Entity | beta (revision 30) | alpha (revision 32) | Replaces |
|---|---|---|---|
| Item definition | yes | yes | `ItemDefinition.imageUrl` |
| NPC | yes | yes | `NPC.portraitUrl` |
| Premade character | no | yes | `PremadeCharacter.portraitUrl` |

Places do not use it; their pictures are in [SceneImages](scene-images.md). For an item, upload the picture first (upload target `ITEM_IMAGE`) and set `Image.url` to the address the moderation call returns.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `url` | string | yes | The address returned by the image upload. |

For an item, add `"Image": { "url": "<address from the upload>" }` to the entity. The example below without its picture, and the same item with one, both validated.

Example (validated on beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-25; it fails on prod):

```json
"item0001": {
  "id": "item0001",
  "components": {
    "ItemDefinition": { "category": "Armor", "tier": "mundane" },
    "Name": { "name": "Diver's Helm" },
    "Description": { "text": "A dented copper helm." },
    "ItemBonuses": { "bonuses": [{ "type": "skill", "variable": "athletics", "value": 1 }] },
    "Equipment": { "slot": "head" },
    "ItemImage": { "mediaContent": "A round copper diving helm." },
    "Template": {}
  }
}
```

## How it works in play

Not tested yet in this component form. What the same value did in the old field is in [`ItemDefinition` record](item-definition.md).

## Pitfalls

- The empty component fails: "Expecting string at ... Image.url but instead got: undefined". For no picture, leave the component out.
- The validator does not check the address on an item: `https://example.com/a.png` passed in a draft. An address that did not come from an upload may still fail later.
- `imageUrl` left on `ItemDefinition` is only an unknown-field warning, so an item can lose its picture without an error.
- On a trait or a location it fails with `game-state.invariant.spatial-edit`: "Scenery is managed by the game." Beta gives the same error for a premade character.

## Branch notes

- alpha: since compatibility revision 28 (December 21, 2026); the same at revision 32 on 2026-12-25.
- beta: seen at revision 30 on 2026-12-24, with no beta patch note imported. Every item answer matched alpha's on 2026-12-25.
- prod (revision 24): not on item definitions yet. The value is still a field of `ItemDefinition`. `Image` on an NPC or a premade fails there with "Scenery is managed by the game."; use the old fields.
- Rollout: item-shared-components.

## Related

[`ItemDefinition` record](item-definition.md), [`ItemImage` record](item-image.md), [`NPC` record](npc.md), [`PremadeCharacter` record](premade-character.md), [`SceneImages` record](scene-images.md), [Image model and image prompt settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/image-settings.html), [`Template` record](template.md), [Items: definitions, settings, shops and rewards](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html)

## Evidence

- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC. Beta and alpha list this component as optional for `ItemDefinition`; prod does not list it.
- Patch note: [Alpha] December 21st, 2026 (wiki changelog `alpha/changelog.html#r-manual-cf4b8226797d`): the new item property paths; existing worlds and saves are converted automatically (conversion not tested).
- `POST /validate`, Dec 26, 2026 UTC: an armor item with all the item components, rerun after the watch reported this component on beta. Valid on beta v39.30 and alpha v39.32 at draft and publish with 0 errors and 0 warnings; it still fails on prod v39.24 (`npc_probes_1226.py`, kept with the wiki tools).
