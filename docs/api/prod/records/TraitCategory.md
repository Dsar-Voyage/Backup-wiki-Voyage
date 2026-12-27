# Record `TraitCategory` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-27 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## TraitCategory

### What it is

A trait category is one step of the custom character creator: a named group of traits with a maximum number of picks. Categories appear in the order you set; a category can have collapsible subgroups. [official]

### Where it lives

- Entity with `TraitCategory`, `Name`, an optional `Description` and `Template` (world definition). 32 surveyed. Same on all branches. [survey]
- Lists trait ids in `traits`. Order comes from the `Order` component. [official]
### Fields

- <a id="f-record-TraitCategory-maxSelections"></a>`maxSelections` (number; required [validator]; seen in 32 surveyed records [survey])
- <a id="f-record-TraitCategory-traits"></a>`traits` (array; required [validator]; seen in 32 surveyed records [survey])
- <a id="f-record-TraitCategory-subcategories"></a>`subcategories` (array; optional; seen in 10 surveyed records [survey])
- <a id="f-record-TraitCategory-TraitCategory"></a>`TraitCategory` (type not recorded; optional): Field: `maxSelections`; Number.
- <a id="f-record-TraitCategory-Name"></a>`Name` (type not recorded; optional): Field: `name`; No limit hit at 500 characters on the old field.
- <a id="f-record-TraitCategory-Description"></a>`Description` (type not recorded; optional): Field: `text`; Shown above the choices (Beta Jul 27).
- <a id="f-record-TraitCategory-Template"></a>`Template` (type not recorded; optional): Field: none; write `{}`; Leaving it out drew no diagnostic.
- Required companion components: TraitCategory requires Name. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "tcat0001": {
  "id": "tcat0001",
  "components": {
   "TraitCategory": {
    "maxSelections": 1,
    "traits": [
     "trat0001"
    ]
   },
   "Template": {},
   "Name": {
    "name": "Upbringing"
   }
  }
 }
}
```

### Shape

Example (validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27): [validator 2026-12-27]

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

The same record with `"traits": []` and `"subcategories": [{"name": "Sea", "description": "d", "traits": ["trat0001"]}]` also validated everywhere. [validator 2026-12-27]

### How it works in play

Live evidence is thin: a new single-player game in Oct 2026 showed a creator step per category in order. Field notes (v37): steps follow the `traitCategories` key order; every category renders a step even when empty, so traits granted only by triggers belong in no category; a `subcategories` section groups special picks without new steps. [tested v37 2026-10] [retest due]

Patch notes (not tested by us): a category with no available options is skipped (Prod Sep 28); players keep up to 40 starting traits (Alpha Jul 8). [patch note, untested]

Not tested yet: `maxSelections` enforcement for subcategories, skip of empty categories. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: a category with `maxSelections` 2 and subcategories Sea and Shore showed "Selected 2/2" with each subcategory "1 selected" (pre-selected); the tool's clicks were ignored, so a third pick was not tried. [tested 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `subcategories[].maxSelections` draws `schema.unknown-field` (no per-subcategory cap); empty `traits` and `subcategories` are valid. [validator 2026-12-09]

### Pitfalls

- `name` inside `TraitCategory` fails on prod ("TraitCategory requires Name."). On beta and alpha it is only an unknown-field warning, so the title can be lost. [validator 2026-12-27]
- `description` inside `TraitCategory` is only a warning on **every** branch, prod included. Move it to `Description.text` and read the warnings. [validator 2026-12-27]
- Group traits with `subcategories`; the older `Trait.subcategory` field is unknown now. [validator 2026-12-27]
- A category with all traits locked by `unlockedBy` appears only once something unlocks it. [not yet tested]
- Keep `traits` ids exact; broken ids are warnings only. [not yet tested]

### Branch notes

- Component layout on all branches; prod has required `Name` since December 15, 2026. Rollout: record-names-in-components. [validator 2026-12-15]
- Only prod reports a missing `Name`. [validator 2026-12-27]

Evidence:
- Validator: empty TraitCategory, starter world cases, Dec 8, 2026; survey 32 categories (10 with `subcategories`).
- Oct 2026 creator test (character-creation article); field notes.
- Patch notes: Beta Jul 27, Aug 3; Prod Sep 28; Alpha Jul 8, 2026.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, prod, 2026-12-27). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
