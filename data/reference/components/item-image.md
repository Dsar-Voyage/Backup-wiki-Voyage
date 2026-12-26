---
id: component/ItemImage
kind: component
title: "ItemImage"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-26
published_because: [official, patch-note]
---
# ItemImage

## What it is

`ItemImage` holds the item's `mediaContent` text. It is not the picture itself; the picture's address is in [Image](image.md).

## Where it lives

On an item definition entity, beside `ItemDefinition`. It replaces the old `ItemDefinition.mediaContent`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `mediaContent` | string | no | 4,000 characters at publish, 6,000 in a draft (`game-state.limit.item-media-content`). |

An empty component validates.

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

- Do not put the picture address here. It goes in `Image.url`.
- `mediaContent` left on `ItemDefinition` is only an unknown-field warning.
- Over the limit: "Item "Gutting Knife" media content exceeds the 4,000 character limit by 1 character".
- An unknown field in the component fails with `game-state.invariant.spatial-edit`, and so does the component on an NPC, a trait or a location ("ItemImage.mediaContent is managed by the game for this entity.").
- In the old field the text did not show on the item card in play (prod v38, December 9, 2026); it was only in the game state.

## Branch notes

- alpha: since compatibility revision 28 (December 21, 2026); the same at revision 32 on 2026-12-25.
- beta: seen at revision 30 on 2026-12-24, with no beta patch note imported. Every item answer matched alpha's on 2026-12-25.
- prod (revision 24): not on item definitions yet. The value is still a field of `ItemDefinition`. On prod the validator knows the name only as a part of a game-made item: on an NPC, trait or location it fails with "ItemImage requires Item."
- Rollout: item-shared-components.

## Related

[`ItemDefinition` record](item-definition.md), [`Image` record](image.md), [Image model and image prompt settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/image-settings.html), [`Template` record](template.md), [Items: definitions, settings, shops and rewards](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/items.html)

## Evidence

- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC. Beta and alpha list this component as optional for `ItemDefinition`; prod does not list it.
- Patch note: [Alpha] December 21st, 2026 (wiki changelog `alpha/changelog.html#r-manual-cf4b8226797d`): the new item property paths; existing worlds and saves are converted automatically (conversion not tested).
- `POST /validate`, Dec 26, 2026 UTC: an armor item with all the item components, rerun after the watch reported this component on beta. Valid on beta v39.30 and alpha v39.32 at draft and publish with 0 errors and 0 warnings; it still fails on prod v39.24 (`npc_probes_1226.py`, kept with the wiki tools).
