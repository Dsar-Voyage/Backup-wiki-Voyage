# Record `Trait` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Trait

### What it is

A trait is one choice in the character creator (a background, a power, a drawback). It can change skills, attributes, resources, starting items and abilities, and its narrative effects tell the narrator how the character behaves. [official]

### Where it lives

- Entity with a `Trait` component plus `Template` (world definition). 2,910 surveyed. Same on all branches. [survey]
- Listed by `TraitCategory.traits` (or its `subcategories[].traits`), `PremadeCharacter.traits`, `progressionSettings.levelUpTraitPool`. [official]
- Gated by `unlockedBy` and `excludedBy` (trait ids or story start ids). Read and changed by the `player-traits` condition and effect. [official]
### Fields

- <a id="f-record-Trait-abilities"></a>`abilities` (array; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-attributes"></a>`attributes` (array; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-excludedBy"></a>`excludedBy` (array; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-requirements"></a>`requirements` (array; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-resources"></a>`resources` (array; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-skills"></a>`skills` (array; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-traitNarrativeEffects"></a>`traitNarrativeEffects` (string; required [validator]; seen in 2,913 surveyed records [survey])
- <a id="f-record-Trait-unlockedBy"></a>`unlockedBy` (array; required [validator]; seen in 2,913 surveyed records [survey])
- Required companion components: Trait requires Name.; Trait requires Description. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "trat0001": {
  "id": "trat0001",
  "components": {
   "Trait": {
    "traitNarrativeEffects": "The character knows boats and weather.",
    "skills": [],
    "attributes": [],
    "resources": [],
    "abilities": [
     "abil0001"
    ],
    "requirements": [],
    "unlockedBy": [],
    "excludedBy": []
   },
   "Template": {},
   "Name": {
    "name": "Sea-Born"
   },
   "Description": {
    "text": "Raised on the water."
   },
   "StartingItems": {
    "items": [
     {
      "item": "item0001",
      "quantity": 1
     }
    ]
   }
  }
 }
}
```

### Shape

The name, description, starting items and damage types sit in their own components, on all three branches. Lists may be empty. [validator 2026-12-26]

`subcategory` and `subcategoryDescription` on a Trait are unknown-field warnings; group with `TraitCategory.subcategories`. Description plus narrative effects together: 6,000 characters at publish, 9,000 in a draft (`game-state.limit.trait-text-total`). [validator 2026-12-26]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-25): [validator 2026-12-25]

```json
"trat0001": {
  "id": "trat0001",
  "components": {
    "Trait": {
      "traitNarrativeEffects": "The character knows boats and weather.",
      "skills": [], "attributes": [], "resources": [],
      "abilities": ["abil0001"],
      "requirements": [], "unlockedBy": [], "excludedBy": []
    },
    "Name": { "name": "Sea-Born" },
    "Description": { "text": "Raised on the water." },
    "StartingItems": { "items": [{ "item": "item0001", "quantity": 1 }] },
    "DamageAffinities": { "resistances": ["water"] },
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

Not tested yet: `requirements` on traits in the creator, `DamageAffinities` on a trait, and anything in the component layout (all play above is from v38, where these were flat fields). [not yet tested]

### Pitfalls

- **Prod is stricter than beta and alpha.** On prod a record with no `Name` or no `Description` fails (`game-state.entity.invariant`, "Trait requires Name."), and so does the old layout. On beta (revision 30) and alpha (revision 32) both validate, the old fields with only unknown-field warnings, so a name can be lost without an error. [validator 2026-12-26]
- `startingItems`, `resistances` and `vulnerabilities` left on `Trait` are only unknown-field warnings on every branch: the items and damage types are lost without an error. [validator 2026-12-26]
- Link ids are warnings when broken (`invalid-reference`), not errors. [validator 2026-12-26]
- A new trait added by a full-document save under a non-8-character key gets a generated id that differs per world; scripts that name it do nothing. Use typed triggers for new traits (Working with the v38 entity format). [tested prod v38 2026-12-09] [retest due]
- Save traits before a premade that lists them (a save with both under temporary keys failed with 400 "Create the entity first"). [tested prod v38 2026-12-09] [retest due]
- Removing a creator option strands it in old characters and premades (field notes, v37). [tested v37] [retest due]
- `unlockedBy` and `excludedBy` accept story start ids too. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Production has used this layout since compatibility revision 24 (December 22, 2026). Alpha moved first (December 17), then beta (December 21). Rollout: record-names-in-components. [validator 2026-12-22]
- 40 starting traits per character at most (Alpha Jul 8 notes; the validator errors above it). [validator 2026-12-26]

Evidence:
- Validator: empty Trait, subcategory probes, Dec 8, 2026, all branches; survey 2,910 traits.
- Live play: Oct 2026 creator test; private production test world, engine v38, Dec 8-9, 2026.
- Field notes and "Names and records". Platform guidance on the 1,000-character read via the wiki.
- Patch notes: Prod Sep 14, Sep 21; Alpha Jul 8, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 11, M6 step 9, M8 step 0.
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Patch notes for the component layout: [Alpha] December 17th and [Prod] December 22nd, 2026 (wiki changelog `alpha/changelog.html#r-manual-354e77f5d0e0`, `prod/changelog.html#r-manual-c204e3a73bd5`).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-26). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
