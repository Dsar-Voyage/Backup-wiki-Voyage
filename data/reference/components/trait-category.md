---
id: component/TraitCategory
kind: component
title: "TraitCategory"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# TraitCategory

## What it is

A trait category is one step of the custom character creator: a named group of traits with a maximum number of picks. Categories appear in the order you set; a category can have collapsible subgroups.

## Where it lives

- Entity with a `TraitCategory` component plus `Template` (world definition). 32 surveyed. Same on all branches.
- Lists trait ids in `traits`. Order comes from the `Order` component.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | No limit hit at 500 characters. |
| `maxSelections` | number | yes | |
| `traits` | array of trait ids | yes (may be empty) | Missing id = `invalid-reference` warning. |
| `description` | string | no (32) | Shown above the choices (Beta Jul 27). |
| `subcategories` | array of `{ name, description, traits }` | no (10 of 32) | Validated without warnings. |

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"tcat0001": {
  "id": "tcat0001",
  "components": {
    "TraitCategory": { "name": "Upbringing", "maxSelections": 1, "traits": ["trat0001"] },
    "Template": {}
  }
}
```

## How it works in play

Live evidence is thin: a new single-player game in Oct 2026 showed a creator step per category in order. Field notes (v37): steps follow the `traitCategories` key order; every category renders a step even when empty, so traits granted only by triggers belong in no category; a `subcategories` section groups special picks without new steps.

Patch notes (not tested by us): a category with no available options is skipped (Prod Sep 28); players keep up to 40 starting traits (Alpha Jul 8).

Not tested yet: `maxSelections` enforcement for subcategories, skip of empty categories.

- Round 6 (Dec 9, 2026) did not settle it: a category with `maxSelections` 2 and subcategories Sea and Shore showed "Selected 2/2" with each subcategory "1 selected" (pre-selected); the tool's clicks were ignored, so a third pick was not tried.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `subcategories[].maxSelections` draws `schema.unknown-field` (no per-subcategory cap); empty `traits` and `subcategories` are valid.

## Pitfalls

- Group traits with `subcategories`; the older `Trait.subcategory` field is unknown now.
- A category with all traits locked by `unlockedBy` appears only once something unlocks it.
- Keep `traits` ids exact; broken ids are warnings only.

## Branch notes

- Same on all branches.

## Related

[`Trait` record](trait.md), [`Order` record](order.md), [`Template` record](template.md), [`PremadeCharacter` record](premade-character.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)

## Evidence

- Validator: empty TraitCategory, starter world cases, Dec 8, 2026; survey 32 categories (10 with `subcategories`).
- Oct 2026 creator test (character-creation article); field notes.
- Patch notes: Beta Jul 27, Aug 3; Prod Sep 28; Alpha Jul 8, 2026.
