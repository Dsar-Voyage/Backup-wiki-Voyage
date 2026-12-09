---
id: component/Trait
kind: component
title: "Trait"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# Trait

## What it is

A trait is one choice in the character creator (a background, a power, a drawback). It can change skills, attributes, resources, starting items and abilities, and its narrative effects tell the narrator how the character behaves.

## Where it lives

- Entity with a `Trait` component plus `Template` (world definition). 2,910 surveyed. Same on all branches.
- Listed by `TraitCategory.traits` (or its `subcategories[].traits`), `PremadeCharacter.traits`, `progressionSettings.levelUpTraitPool`.
- Gated by `unlockedBy` and `excludedBy` (trait ids or story start ids). Read and changed by the `player-traits` condition and effect.

## Shape

All fields below are required by the validator (lists may be empty):

| Field | Shape |
|---|---|
| `name`, `description`, `traitNarrativeEffects` | strings |
| `skills` | `[{ skill, modifier }]` |
| `attributes` | `[{ attribute, modifier }]` |
| `resources` | `[{ resource, modifier }]` |
| `startingItems` | `[{ item, quantity }]` |
| `abilities` | ability ids |
| `requirements` | `{ type: "resource" \| "attribute" \| "skill" \| "trait", variable, amount }` or `{ type: "characterLevel", amount }` |
| `unlockedBy`, `excludedBy` | trait ids or story start ids |

Optional, accepted: `resistances`, `vulnerabilities` (damage types). `subcategory` and `subcategoryDescription` on a Trait are unknown-field warnings; group with `TraitCategory.subcategories`. Description plus narrative effects together: 6,000 characters at publish, 9,000 in a draft (`game-state.limit.trait-text-total`).

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"trat0001": {
  "id": "trat0001",
  "components": {
    "Trait": {
      "name": "Sea-Born",
      "description": "Raised on the water.",
      "traitNarrativeEffects": "The character knows boats and weather.",
      "skills": [], "attributes": [], "resources": [],
      "startingItems": [ { "item": "item0001", "quantity": 1 } ],
      "abilities": ["abil0001"],
      "requirements": [], "unlockedBy": [], "excludedBy": []
    },
    "Template": {}
  }
}
```

## How it works in play

Live play (Oct 2026 test world; Dec 8-9, 2026 private production test world, v38):
- The creator enforced `unlockedBy`: picking one trait hid every trait whose `unlockedBy` did not include it (Oct 2026). Field notes (v37): a gated step appears and disappears live; categories whose traits are all locked show as steps only once something unlocks them.
- Narrator reads limit: the Voyage team reported only the first 1,000 characters of `traitNarrativeEffects` are read. A Dec 2026 test placed a rule after character 1,040 of a 1,110-character text; it was still followed on 2 of 6 turns, so the cut may be looser. Round 6 saw a rule after character 1,500 followed (see below). Put the rules first anyway.
- A `player-traits` add of a trait never reached the character while a lore entry had the same name (Oct 2026, pre-v38); in the Dec 2026 v38 test it worked.
- Field notes (v37): traits added by a trigger grant no starting items; put the items on the trait the player picked.

- Tested (v38, prod, round 6, Dec 9, 2026): traits in `levelUpTraitPool` were offered under "Unlockable Traits" at level-up picks (picks came at levels 10 and 20, not 30).
- Tested (v38, prod, round 6, Dec 9, 2026): a rule after character 1,500 of one trait's narrative effects was followed on 4 of 8 turns, always together with a rule at character 480 of another trait; neither appeared after the traits were removed. This contradicts the reported 1,000-character read.
- Round 6 (Dec 9, 2026) did not settle it: a trait with a `characterLevel` 5 requirement (Veteran Pilot) ignored clicks in the creator, but every card ignored the test tool's clicks.

Not tested yet: `requirements` on traits in the creator, `resistances` and `vulnerabilities` effects.

## Pitfalls

- Link ids are warnings when broken (`invalid-reference`), not errors.
- A new trait added by a full-document save under a non-8-character key gets a generated id that differs per world; scripts that name it do nothing. Use typed triggers for new traits ([Working with the v38 entity format](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html)).
- Save traits before a premade that lists them (a save with both under temporary keys failed with 400 "Create the entity first").
- Removing a creator option strands it in old characters and premades (field notes, v37).
- `unlockedBy` and `excludedBy` accept story start ids too.

## Branch notes

- Same on all branches. 40 starting traits per character at most (Alpha Jul 8 notes; the validator errors above it).

## Related

[`TraitCategory` record](trait-category.md), [`PremadeCharacter` record](premade-character.md), [`StoryStart` record](story-start.md), [`Skill` record](skill.md), [`Ability` record](ability.md), [`Resource` record](resource.md), [`ItemDefinition` record](item-definition.md), [`WorldLore` record](world-lore.md), [`Template` record](template.md), [`player-traits` effect](../effects/player-traits.md), [`player-traits` condition](../conditions/player-traits.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html)

## Evidence

- Validator: empty Trait, subcategory probes, Dec 8, 2026, all branches; survey 2,910 traits.
- Live play: Oct 2026 creator test; private production test world, engine v38, Dec 8-9, 2026.
- Field notes and "Names and records". Platform guidance on the 1,000-character read via the wiki.
- Patch notes: Prod Sep 14, Sep 21; Alpha Jul 8, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 11, M6 step 9, M8 step 0.
