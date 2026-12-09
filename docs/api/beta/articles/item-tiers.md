---
title: "Item tiers are required"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Validator errors and field probes, Nov 2026 (Voyage 2.54.7)"
  - "Blank-world itemSettings.tiers on prod, beta and alpha, fetched 2026-12-08"
  - "POST /validate of the starter world, draft and publish, prod, beta and alpha, 2026-12-08: an item with an unknown tier (valid, 1 warning item-tier), itemSettings without tiers and with empty tiers (errors item-tier), no itemSettings (schema errors)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Nov 2, Dec 2), Beta (Oct 29, Nov 30), Alpha (Oct 28, Nov 20, 2026)"
summary: "Since Voyage 2.54.7, your world must define item tiers under `itemSettings.tiers`."
---
Since Voyage 2.54.7, your world must define item tiers under `itemSettings.tiers`. Without them, the validator returns errors and your world fails validation. Existing worlds were migrated with 4 default tiers. If you rebuild a world from an older download, it lacks those tiers and fails until tiers are added.

Creators can set their own tiers in Studio, with their own names, colors and estimated values, and players can filter their inventory by tier ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246); [Beta, October 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1565491686082216067)). The alpha notes add value ranges and bonus limits to the Studio editor ([Alpha, October 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).

## Validator errors

When a world does not include `itemSettings.tiers`, the validator errors in order:

- `"Item tiers must be an object"`
- `"Configure between 1 and 10 item tiers"`

Your world must configure between 1 and 10 item tiers under `itemSettings.tiers`. On 2026-12-08, this still held on prod, beta and alpha at the draft and publish stages:

| What the world has | Result |
| --- | --- |
| `itemSettings` with no `tiers` | Invalid. Error code `item-tier`: "Item tiers must be an object." |
| `"tiers": {}` | Invalid. Error code `item-tier`: "Configure between 1 and 10 item tiers." |
| No `itemSettings` at all | Invalid. Two `game-state.schema.invalid-value` errors on `$.itemSettings`. |

> **Warning**: A world rebuilt from an older download does not have the migrated default tiers. It fails validation until you add tiers.

## Unknown tiers only warn

An item whose `tier` names a tier the world does not define no longer blocks anything. On 2026-12-08, an item with `"tier": "mythril"` validated at draft and publish on prod, beta and alpha with one warning:

```text
item-tier: This tier is not configured. The item is treated as unclassified until the tier is restored.
```

The notes match. Items with an unknown tier no longer block publishing or starting a game ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)), and creators get a warning instead ([Beta, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614)). On alpha, items keep their bonuses and value if their tier is missing ([Alpha, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615)).

An item with no `tier` field at all draws no warning. The starter world's item has none and validates clean.

## Default migrated tiers

Existing worlds were migrated with 4 default tiers, and the blank world on all three branches has the same 4. Each tier defines a key, display name, hex color, value range, generation setting and bonus policy:

| Tier key | Display name | Color | Value range | Generation | `bonusPolicy.initialMaximumPicks` |
| --- | --- | --- | --- | --- | --- |
| `mundane` | Mundane | `#bcbcbc` | 1-100 | Allowed | 1 |
| `artisan` | Artisan | `#2fb6ff` | 30-500 | Allowed | 2 |
| `special` | Special | `#ce85ff` | 300-3000 | Allowed | 3 |
| `legendary` | Legendary | `#ff7865` | 3000-10000 | Not allowed | 4 |

In this default set, `mundane`, `artisan`, and `special` have generation allowed. Only `legendary` has generation not allowed.

## Tier fields and item assignment

You store each tier under its tier key inside `itemSettings.tiers`. You set an item's tier with its `tier` field, using that tier key. The rest of the item record is in [Items](items.md).

The following tier fields and limits are probed values:

- `displayName`: 0-48 characters.
- `color`: six-digit hex.
- `description`: 1-2000 characters.
- `rarityGuidance`: 1-2000 characters.
- `generationAllowed`: boolean.
- `valueRange`: `{min, max}` in world currency.
- `bonusPolicy.initialMaximumPicks`: optional.

Here is the structure of the `mundane` tier using its migrated default values and the probed fields:

```json
{
  "itemSettings": {
    "tiers": {
      "mundane": {
        "displayName": "Mundane",
        "color": "#bcbcbc",
        "description": "<1-2000 characters>",
        "rarityGuidance": "<1-2000 characters>",
        "generationAllowed": true,
        "valueRange": {
          "min": 1,
          "max": 100
        }
      }
    }
  }
}
```

For item records, tier-based item art, how the AI picks a tier and value for new items, and reward caps, see [Items](items.md).

## Unknown field warnings in Voyage 2.54.7

In the same release, three fields became `"unknown field"` warnings:

- `itemSettings.itemValueVariation`
- `lootValueMultiplier`
- `lootValueVariability`

If your world still includes any of these fields, they produce `"unknown field"` warnings.

## Summary

- A world without `itemSettings.tiers` fails with the validator errors `"Item tiers must be an object"` and then `"Configure between 1 and 10 item tiers"`. This still held on all three branches on 2026-12-08.
- An item whose `tier` is not configured is only a warning (`item-tier`) since the late-November notes; an item with no `tier` draws nothing.
- Existing worlds were migrated with 4 default tiers (`mundane`, `artisan`, `special`, and `legendary`), the same as the blank world, while worlds rebuilt from older downloads lack them and fail until tiers are added.
- Probed tier fields are `displayName` (0-48 characters), `color` (six-digit hex), `description` (1-2000 characters), `rarityGuidance` (1-2000 characters), `generationAllowed` (boolean), `valueRange` (`{min, max}` in world currency), and optional `bonusPolicy.initialMaximumPicks`.
- You set an item's tier with its `tier` field using the tier key. Studio has a tier editor.
- In Voyage 2.54.7, `itemSettings.itemValueVariation`, `lootValueMultiplier`, and `lootValueVariability` became `"unknown field"` warnings.

**Read more:** [Items](items.md), [Limits](limits.md), [itemSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/itemSettings.html).
