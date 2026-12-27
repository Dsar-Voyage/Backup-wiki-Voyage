---
id: component/TraitCategory
kind: component
title: "TraitCategory"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-27
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# TraitCategory

## What it is

A trait category is one step of the custom character creator: a named group of traits with a maximum number of picks. Categories appear in the order you set; a category can have collapsible subgroups.

## Where it lives

- Entity with `TraitCategory`, `Name`, an optional `Description` and `Template` (world definition). 32 surveyed. Same on all branches.
- Lists trait ids in `traits`. Order comes from the `Order` component.

## Shape

| Component | Field | Required | Notes |
|---|---|---|---|
| `TraitCategory` | `maxSelections` | yes | Number. |
| `TraitCategory` | `traits` | yes (may be empty) | Array of trait ids. Missing id = `invalid-reference` warning. |
| `TraitCategory` | `subcategories` | no (10 of 32) | Array of `{ name, description, traits }`. These keep their own `name` and `description`. |
| `Name` | `name` | yes | No limit hit at 500 characters on the old field. |
| `Description` | `text` | no | Shown above the choices (Beta Jul 27). |
| `Template` | none; write `{}` | write it | Leaving it out drew no diagnostic. |

Example (validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27):

```json
"tcat0002": {
  "id": "tcat0002",
  "components": {
    "TraitCategory": {
      "maxSelections": 1,
      "traits": [
        "trat0001"
      ]
    },
    "Name": {
      "name": "Calling"
    },
    "Description": {
      "text": "What you did before."
    },
    "Template": {}
  }
}
```

The same record with `"traits": []` and `"subcategories": [{"name": "Sea", "description": "d", "traits": ["trat0001"]}]` also validated everywhere.

## How it works in play

Live evidence is thin: a new single-player game in Oct 2026 showed a creator step per category in order. Field notes (v37): steps follow the `traitCategories` key order; every category renders a step even when empty, so traits granted only by triggers belong in no category; a `subcategories` section groups special picks without new steps.

Patch notes (not tested by us): a category with no available options is skipped (Prod Sep 28); players keep up to 40 starting traits (Alpha Jul 8).

Not tested yet: `maxSelections` enforcement for subcategories, skip of empty categories.

- Round 6 (Dec 9, 2026) did not settle it: a category with `maxSelections` 2 and subcategories Sea and Shore showed "Selected 2/2" with each subcategory "1 selected" (pre-selected); the tool's clicks were ignored, so a third pick was not tried.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `subcategories[].maxSelections` draws `schema.unknown-field` (no per-subcategory cap); empty `traits` and `subcategories` are valid.

## Pitfalls

- `name` inside `TraitCategory` fails on prod ("TraitCategory requires Name."). On beta and alpha it is only an unknown-field warning, so the title can be lost.
- `description` inside `TraitCategory` is only a warning on **every** branch, prod included. Move it to `Description.text` and read the warnings.
- Group traits with `subcategories`; the older `Trait.subcategory` field is unknown now.
- A category with all traits locked by `unlockedBy` appears only once something unlocks it.
- Keep `traits` ids exact; broken ids are warnings only.

## Branch notes

- Component layout on all branches; prod has required `Name` since December 15, 2026. Rollout: record-names-in-components.
- Only prod reports a missing `Name`.

## Related

[`Trait` record](trait.md), [`Order` record](order.md), [`Template` record](template.md), [`PremadeCharacter` record](premade-character.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)

## Evidence

- Validator: empty TraitCategory, starter world cases, Dec 8, 2026; survey 32 categories (10 with `subcategories`).
- Oct 2026 creator test (character-creation article); field notes.
- Patch notes: Beta Jul 27, Aug 3; Prod Sep 28; Alpha Jul 8, 2026.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
