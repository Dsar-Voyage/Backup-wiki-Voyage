# Record `Trait` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Trait

### What it is

A trait is one choice in the character creator (a background, a power, a drawback). It can change skills, attributes, resources, starting items and abilities, and its narrative effects tell the narrator how the character behaves. [official]

### Where it lives

- Entity with a `Trait` component plus `Template` (world definition). 2,910 surveyed. Same on all branches. [survey]
- Listed by `TraitCategory.traits` (or its `subcategories[].traits`), `PremadeCharacter.traits`, `progressionSettings.levelUpTraitPool`. [official]
- Gated by `unlockedBy` and `excludedBy` (trait ids or story start ids). Read and changed by the `player-traits` condition and effect. [official]
### Fields

- <a id="f-record-Trait-abilities"></a>`abilities` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: ability ids
- <a id="f-record-Trait-attributes"></a>`attributes` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: `[{ attribute, modifier }]`
- <a id="f-record-Trait-description"></a>`description` (string; required [validator]; seen in 2,910 surveyed records [survey]): Shape: strings
- <a id="f-record-Trait-excludedBy"></a>`excludedBy` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: trait ids or story start ids
- <a id="f-record-Trait-name"></a>`name` (string; required [validator]; seen in 2,910 surveyed records [survey]): Shape: strings
- <a id="f-record-Trait-requirements"></a>`requirements` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: `{ type: "resource" \| "attribute" \| "skill" \| "trait", variable, amount }` or `{ type: "characterLevel", amount }`
- <a id="f-record-Trait-resources"></a>`resources` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: `[{ resource, modifier }]`
- <a id="f-record-Trait-skills"></a>`skills` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: `[{ skill, modifier }]`
- <a id="f-record-Trait-startingItems"></a>`startingItems` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: `[{ item, quantity }]`
- <a id="f-record-Trait-traitNarrativeEffects"></a>`traitNarrativeEffects` (string; required [validator]; seen in 2,910 surveyed records [survey]): Shape: strings
- <a id="f-record-Trait-unlockedBy"></a>`unlockedBy` (array; required [validator]; seen in 2,910 surveyed records [survey]): Shape: trait ids or story start ids
- <a id="f-record-Trait-resistances"></a>`resistances` (array; optional; seen in 1,760 surveyed records [survey])
- <a id="f-record-Trait-vulnerabilities"></a>`vulnerabilities` (array; optional; seen in 1,725 surveyed records [survey])

Starter example (validated with the starter world) [validator]:

```json
{
 "trat0001": {
  "id": "trat0001",
  "components": {
   "Trait": {
    "name": "Sea-Born",
    "description": "Raised on the water.",
    "traitNarrativeEffects": "The character knows boats and weather.",
    "skills": [],
    "attributes": [],
    "resources": [],
    "startingItems": [
     {
      "item": "item0001",
      "quantity": 1
     }
    ],
    "abilities": [
     "abil0001"
    ],
    "requirements": [],
    "unlockedBy": [],
    "excludedBy": []
   },
   "Template": {}
  }
 }
}
```

### Shape

Optional, accepted: `resistances`, `vulnerabilities` (damage types). `subcategory` and `subcategoryDescription` on a Trait are unknown-field warnings; group with `TraitCategory.subcategories`. Description plus narrative effects together: 6,000 characters at publish, 9,000 in a draft (`game-state.limit.trait-text-total`). [validator 2026-12-15]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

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

### How it works in play

Live play (Oct 2026 test world; Dec 8-9, 2026 private production test world, v38): [tested prod v38 2026-12-09] [retest due]

- The creator enforced `unlockedBy`: picking one trait hid every trait whose `unlockedBy` did not include it (Oct 2026). Field notes (v37): a gated step appears and disappears live; categories whose traits are all locked show as steps only once something unlocks them. [tested v37 2026-10] [retest due]
- Narrator reads limit: the Voyage team reported only the first 1,000 characters of `traitNarrativeEffects` are read. A Dec 2026 test placed a rule after character 1,040 of a 1,110-character text; it was still followed on 2 of 6 turns, so the cut may be looser. Round 6 saw a rule after character 1,500 followed (see below). Put the rules first anyway. [tested prod v38 2026-12] [retest due]
- A `player-traits` add of a trait never reached the character while a lore entry had the same name (Oct 2026, pre-v38); in the Dec 2026 v38 test it worked. [tested prod v38 2026-12] [retest due]
- Field notes (v37): traits added by a trigger grant no starting items; put the items on the trait the player picked. [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): traits in `levelUpTraitPool` were offered under "Unlockable Traits" at level-up picks (picks came at levels 10 and 20, not 30). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a rule after character 1,500 of one trait's narrative effects was followed on 4 of 8 turns, always together with a rule at character 480 of another trait; neither appeared after the traits were removed. This contradicts the reported 1,000-character read. [tested prod v38 2026-12-09] [retest due]
- Round 6 (Dec 9, 2026) did not settle it: a trait with a `characterLevel` 5 requirement (Veteran Pilot) ignored clicks in the creator, but every card ignored the test tool's clicks. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `requirements` on traits in the creator, `resistances` and `vulnerabilities` effects. [not yet tested]

### Pitfalls

- Link ids are warnings when broken (`invalid-reference`), not errors. [validator 2026-12-15]
- A new trait added by a full-document save under a non-8-character key gets a generated id that differs per world; scripts that name it do nothing. Use typed triggers for new traits (Working with the v38 entity format). [tested prod v38 2026-12-09] [retest due]
- Save traits before a premade that lists them (a save with both under temporary keys failed with 400 "Create the entity first"). [tested prod v38 2026-12-09] [retest due]
- Removing a creator option strands it in old characters and premades (field notes, v37). [tested v37] [retest due]
- `unlockedBy` and `excludedBy` accept story start ids too. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Same on all branches. 40 starting traits per character at most (Alpha Jul 8 notes; the validator errors above it). [validator 2026-12-15]

Evidence:
- Validator: empty Trait, subcategory probes, Dec 8, 2026, all branches; survey 2,910 traits.
- Live play: Oct 2026 creator test; private production test world, engine v38, Dec 8-9, 2026.
- Field notes and "Names and records". Platform guidance on the 1,000-character read via the wiki.
- Patch notes: Prod Sep 14, Sep 21; Alpha Jul 8, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 11, M6 step 9, M8 step 0.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-15). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
