# World setting `attributeSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## attributeSettings

### What it is

`attributeSettings` names the character attributes and sets their starting numbers, caps and modifier tables. A creator changes it to rename attributes (for example to a different stat system) or to change how many points players get at creation. [official]

### Where it lives

`initialGameState.attributeSettings`, a top-level world setting. Referenced by each `Skill`'s `attribute` field, by `PremadeCharacter.attributes`, by the `player-attribute` effect and by the character creator. The level-based cap `maxAttributeValue` is in `progressionSettings` setting. [official]

### Fields

- <a id="f-setting-attributeSettings-attributeNames"></a>`attributeNames` (array): Blank-World Default: `strength, dexterity, constitution, intelligence, wisdom, charisma`
- <a id="f-setting-attributeSettings-lowAttributeTraits"></a>`lowAttributeTraits` (object): Blank-World Default: `{}`
- <a id="f-setting-attributeSettings-maxStartingAttribute"></a>`maxStartingAttribute` (number): Blank-World Default: `16`
- <a id="f-setting-attributeSettings-lowAttributeThreshold"></a>`lowAttributeThreshold` (number): Blank-World Default: `2`
- <a id="f-setting-attributeSettings-attributeBonusModifier"></a>`attributeBonusModifier` (number): Blank-World Default: `2.5`
- <a id="f-setting-attributeSettings-attributeStatModifiers"></a>`attributeStatModifiers` (object): Blank-World Default: `{}`
- <a id="f-setting-attributeSettings-attributeDamageModifiers"></a>`attributeDamageModifiers` (object): Blank-World Default: `{}`
- <a id="f-setting-attributeSettings-attributeDamageReductionModifiers"></a>`attributeDamageReductionModifiers` (object): Blank-World Default: `{}`
- <a id="f-setting-attributeSettings-startingAttributeValue"></a>`startingAttributeValue` (number): Blank-World Default: `8`
- <a id="f-setting-attributeSettings-startingAttributePoints"></a>`startingAttributePoints` (number): Blank-World Default: `16`

Official default [official]:

```json
{
 "attributeNames": [
  "strength",
  "dexterity",
  "constitution",
  "intelligence",
  "wisdom",
  "charisma"
 ],
 "lowAttributeTraits": {},
 "maxStartingAttribute": 16,
 "lowAttributeThreshold": 2,
 "attributeBonusModifier": 2.5,
 "attributeStatModifiers": {},
 "attributeDamageModifiers": {},
 "attributeDamageReductionModifiers": {},
 "startingAttributeValue": 8,
 "startingAttributePoints": 16
}
```

### Shape

- The inner shape of the four object fields is not documented in any source (they are empty in the blank world; the survey records only that they are objects). [survey]
- Every Skill's `attribute` must match an entry in `attributeNames` exactly (`"Dexterity"` and `"luck"` drew `game-state.invariant.invalid-choice`). Renaming attributes leaves the seven blank-world skills pointing at old names: one warning per skill. [validator 2026-12-09]
- A premade character attribute above `maxStartingAttribute` is an error `game-state.invariant.premade-attribute-cap` at draft and publish on all three branches. [validator 2026-12-09]
- Survey: both worlds per branch carry every field. [survey]

```json
"attributeSettings": {
  "attributeNames": ["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"],
  "startingAttributeValue": 8,
  "startingAttributePoints": 16,
  "maxStartingAttribute": 16,
  "lowAttributeThreshold": 2,
  "lowAttributeTraits": {},
  "attributeBonusModifier": 2.5,
  "attributeStatModifiers": {},
  "attributeDamageModifiers": {},
  "attributeDamageReductionModifiers": {}
}
```

This is the blank-world value; it validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Little is tested. [not yet tested]

- In a Dec 2026 prod v38 test, a skill check record listed modifiers such as "strength -5" for an attribute of 8 and "athletics 6" for a trained skill. The wiki does not connect "-5" to `attributeBonusModifier` (2.5) by a formula; no test isolated it. [not yet tested]
- An untrained skill check includes the linked attribute modifier (Prod Sep 28 patch note). [patch note, untested]
- The `maxStartingAttribute` cap on premades is enforced by the validator (not a play behavior). [validator 2026-12-09]

Not tested yet: how `attributeBonusModifier` turns an attribute into a check modifier, the shape and effect of `attributeStatModifiers`, `attributeDamageModifiers`, `attributeDamageReductionModifiers` and `lowAttributeTraits`, `lowAttributeThreshold`, and what `startingAttributePoints` allows in the creator. Test by changing one value at a time on a test world. [not yet tested]

### Pitfalls

- **Renaming attributes** without updating Skills, premades and `player-attribute` effects (warnings for skills, `invalid-choice` for exact-name mismatches). [validator 2026-12-09]
- **Premade attributes above `maxStartingAttribute`** are a publish-blocking error. [validator 2026-12-09]
- **Confusing the two caps.** `maxStartingAttribute` limits creation and premades; `progressionSettings.maxAttributeValue` limits the attribute in play. [not yet tested]
- **Unknown inner shapes.** Do not invent keys inside the modifier maps; none is documented. [not yet tested]

### Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). Studio has pointed out premade-cap violations since Prod Dec 5; published worlds and running games are not changed. [validator 2026-12-08]

Evidence:
- Blank-world `attributeSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/attributeSettings.json`).
- `POST /validate` probes Dec 8, 2026: skill attribute choices, premade cap (wiki skill-checks, character-creation).
- Field survey, 2 real worlds per branch.
- Patch notes: Prod Sep 28, Prod Dec 5.
- Live play, private production test world, v38, Dec 8, 2026/09: check record modifiers.
