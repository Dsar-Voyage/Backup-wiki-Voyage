---
title: "Item tiers are required"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-29
evidence:
  - "POST /validate on the starter world, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 34), 2026-12-29, draft and publish, nothing saved: every tier field missing, empty and at its limits, the two texts together at 2,000, 2,001, 3,000 and 3,001 characters, tier keys, repeated names, 10 and 11 tiers, texts of quotation marks, emoji and line breaks, and tier colors moved apart one step at a time; same answers on all three branches"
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
- `description`: at least 1 character.
- `rarityGuidance`: at least 1 character. Both texts together: at most 2,000 characters at publish.
- `generationAllowed`: boolean.
- `valueRange`: `{min, max}` in world currency.
- `bonusPolicy.initialMaximumPicks`: optional.

### Rules the field list does not show

Checked on December 29, 2026, with the same answers on all three branches:

| Rule | Message |
| --- | --- |
| `description` and `rarityGuidance` **together** stay within 2,000 characters at publish and 3,000 at draft | `game-state.limit.item-tier-instructions`: "Tier "Mundane" description and rarity guidance combined exceeds the 2,000 character limit by 1 character" |
| The tier key has 1 to 48 lowercase letters, numbers, underscores or hyphens and starts with a letter | `item-tier`: "Use a stable ID of 1–48 lowercase letters, numbers, underscores or hyphens, starting with a letter." |
| No two tiers share a display name; upper and lower case and outer spaces do not count as a difference | `item-tier`: "Tier display names must be distinct." |
| No two tiers have nearly the same color | `item-tier`: "Choose a visually distinct color for each tier." |
| `valueRange` uses whole numbers of 0 or more, and `min` is not above `max` | `item-tier`: "Values must be nonnegative safe whole numbers." or "Minimum value cannot exceed maximum value." |
| `initialMaximumPicks` is a whole number of 0 or more | `item-tier`: "Use a nonnegative safe whole-number pick limit." |

The text rule is the one that surprises people: two texts of 1,500 characters each pass as a draft and fail at publish. The count is plain characters, not JSON: a quotation mark counts once, and an emoji counts as two. A text of only line breaks counts as empty.

For colors, two tiers passed once their distance in red, green and blue values reached 40 (the square root of the three squared differences). Changing one channel by 40 is enough; so is changing all three by 24.

Two tiers may both have an empty display name, and their value ranges may overlap.

Here is the structure of the `mundane` tier using its migrated default values and the probed fields:

```json
{
  "itemSettings": {
    "tiers": {
      "mundane": {
        "displayName": "Mundane",
        "color": "#bcbcbc",
        "description": "<text>",
        "rarityGuidance": "<text; both texts together at most 2,000 characters>",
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
- Probed tier fields are `displayName` (0-48 characters), `color` (six-digit hex), `description` and `rarityGuidance` (both required, together at most 2,000 characters at publish), `generationAllowed` (boolean), `valueRange` (`{min, max}` in world currency), and optional `bonusPolicy.initialMaximumPicks`.
- You set an item's tier with its `tier` field using the tier key. Studio has a tier editor.
- In Voyage 2.54.7, `itemSettings.itemValueVariation`, `lootValueMultiplier`, and `lootValueVariability` became `"unknown field"` warnings.

**Read more:** [Items](items.md), [Limits](limits.md), [itemSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/itemSettings.html).
