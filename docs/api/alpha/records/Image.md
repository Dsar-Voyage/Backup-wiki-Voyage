# Companion component `Image` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2027-01-02 UTC.

## What it is

`Image` holds the address of a record's picture. Items, NPCs and (on alpha) premade characters use it. [official]

## Where it lives

On these entities: [official]

| Entity | beta (revision 30) | alpha (revision 32) | Replaces |
|---|---|---|---|
| Item definition | yes | yes | `ItemDefinition.imageUrl` |
| NPC | yes | yes | `NPC.portraitUrl` |
| Premade character | no | yes | `PremadeCharacter.portraitUrl` |

Places do not use it; their pictures are in SceneImages. For an item, upload the picture first (upload target `ITEM_IMAGE`) and set `Image.url` to the address the moderation call returns. [official]

## Shape

For an item, add `"Image": { "url": "<address from the upload>" }` to the entity. The example below without its picture, and the same item with one, both validated. [validator 2026-12-27]

Example (validated on beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-25; it fails on prod): [validator 2026-12-25]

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

Not tested yet in this component form. What the same value did in the old field is in `ItemDefinition` record. [not yet tested]

## Pitfalls

- The empty component fails: "Expecting string at ... Image.url but instead got: undefined". For no picture, leave the component out. [validator 2026-12-27]
- The validator does not check the address on an item: `https://example.com/a.png` passed in a draft. An address that did not come from an upload may still fail later. [validator 2026-12-27]
- `imageUrl` left on `ItemDefinition` is only an unknown-field warning, so an item can lose its picture without an error. [validator 2026-12-27]
- On a trait or a location it fails with `game-state.invariant.spatial-edit`: "Scenery is managed by the game." Beta gives the same error for a premade character. [validator 2026-12-27]

## Branch notes

- alpha: since compatibility revision 28 (December 21, 2026); the same at revision 32 on 2026-12-25. [validator 2026-12-25]
- beta: seen at revision 30 on 2026-12-24, with no beta patch note imported. Every item answer matched alpha's on 2026-12-25. [patch note, untested]
- prod (revision 24): not on item definitions yet. The value is still a field of `ItemDefinition`. `Image` on an NPC or a premade fails there with "Scenery is managed by the game."; use the old fields. [validator 2026-12-27]
- Rollout: item-shared-components. [validator 2026-12-27]

Evidence:
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC. Beta and alpha list this component as optional for `ItemDefinition`; prod does not list it.
- Patch note: [Alpha] December 21st, 2026 (wiki changelog `alpha/changelog.html#r-manual-cf4b8226797d`): the new item property paths; existing worlds and saves are converted automatically (conversion not tested).
- `POST /validate`, Dec 26, 2026 UTC: an armor item with all the item components, rerun after the watch reported this component on beta. Valid on beta v39.30 and alpha v39.32 at draft and publish with 0 errors and 0 warnings; it still fails on prod v39.24 (`npc_probes_1226.py`, kept with the wiki tools).
