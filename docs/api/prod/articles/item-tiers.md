---
title: "Item tiers are required"
section: reference
branches: [prod, beta]
verified: 2026-11-02
evidence:
  - "Validator errors and field probes, Nov 2026 (Voyage 2.54.7)"
summary: "Since Voyage 2.54.7, your world must define item tiers under `itemSettings.tiers`."
---
Since Voyage 2.54.7, your world must define item tiers under `itemSettings.tiers`. Without them, the validator returns errors and your world fails validation. Existing worlds were migrated with 4 default tiers. If you rebuild a world from an older download, it lacks those tiers and fails until tiers are added.

## Validator errors

When a world does not include `itemSettings.tiers`, the validator errors in order:

- `"Item tiers must be an object"`
- `"Configure between 1 and 10 item tiers"`

Your world must configure between 1 and 10 item tiers under `itemSettings.tiers`.

> **Warning**: A world rebuilt from an older download does not have the migrated default tiers. It fails validation until you add tiers.

## Default migrated tiers

Existing worlds were migrated with 4 default tiers. Each tier defines a key, display name, hex color, value range, and generation setting:

| Tier key | Display name | Color | Value range | Generation |
| --- | --- | --- | --- | --- |
| `mundane` | Mundane | `#bcbcbc` | 1-100 | Allowed |
| `artisan` | Artisan | `#2fb6ff` | 30-500 | Allowed |
| `special` | Special | `#ce85ff` | 300-3000 | Allowed |
| `legendary` | Legendary | `#ff7865` | 3000-10000 | Not allowed |

In this default set, `mundane`, `artisan`, and `special` have generation allowed. Only `legendary` has generation not allowed.

## Tier fields and item assignment

You store each tier under its tier key inside `itemSettings.tiers`. You set an item's tier with its `tier` field, using that tier key.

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

## Unknown field warnings in Voyage 2.54.7

In the same release, three fields became `"unknown field"` warnings:

- `itemSettings.itemValueVariation`
- `lootValueMultiplier`
- `lootValueVariability`

If your world still includes any of these fields, they produce `"unknown field"` warnings.

## Summary

- Since Voyage 2.54.7, a world without `itemSettings.tiers` fails with the validator errors `"Item tiers must be an object"` and then `"Configure between 1 and 10 item tiers"`.
- Existing worlds were migrated with 4 default tiers (`mundane`, `artisan`, `special`, and `legendary`), while worlds rebuilt from older downloads lack them and fail until tiers are added.
- Probed tier fields are `displayName` (0-48 characters), `color` (six-digit hex), `description` (1-2000 characters), `rarityGuidance` (1-2000 characters), `generationAllowed` (boolean), `valueRange` (`{min, max}` in world currency), and optional `bonusPolicy.initialMaximumPicks`.
- You set an item's tier with its `tier` field using the tier key.
- In Voyage 2.54.7, `itemSettings.itemValueVariation`, `lootValueMultiplier`, and `lootValueVariability` became `"unknown field"` warnings.
