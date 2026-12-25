# World setting `skillSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## skillSettings

### What it is

`skillSettings` holds the world-wide skill numbers: level caps, skill XP rewards, training, how fast skills level up, and whether the AI may invent new skills. A creator tunes it to change how quickly characters improve at skills. [official]

### Where it lives

`initialGameState.skillSettings`, a top-level world setting. Skills themselves are `Skill` entities; skill checks use the world's success tiers. Skill level-ups also feed character XP (see `progressionSettings` setting). [official]

### Fields

- <a id="f-setting-skillSettings-maxSkillLevel"></a>`maxSkillLevel` (number): Blank-World Default: `25`
- <a id="f-setting-skillSettings-maxSkillSuccessLevel"></a>`maxSkillSuccessLevel` (number): Blank-World Default: `25`
- <a id="f-setting-skillSettings-skillXPRewards"></a>`skillXPRewards` (object): Blank-World Default: `{ small: 40, medium: 60, large: 100, huge: 150 }`
- <a id="f-setting-skillSettings-xpFromNewSkill"></a>`xpFromNewSkill` (number): Blank-World Default: `200`
- <a id="f-setting-skillSettings-trainingCooldown"></a>`trainingCooldown` (number): Blank-World Default: `10`
- <a id="f-setting-skillSettings-skillBonusModifier"></a>`skillBonusModifier` (number): Blank-World Default: `1`
- <a id="f-setting-skillSettings-charXPPerSkillLevel"></a>`charXPPerSkillLevel` (number): Blank-World Default: `5`
- <a id="f-setting-skillSettings-baseXPFromSkillUpgrade"></a>`baseXPFromSkillUpgrade` (number): Blank-World Default: `125`
- <a id="f-setting-skillSettings-skillTypeDifficultyBonus"></a>`skillTypeDifficultyBonus` (object): Blank-World Default: all `0`
- <a id="f-setting-skillSettings-startingXPToLevelUpSkill"></a>`startingXPToLevelUpSkill` (number): Blank-World Default: `100`
- <a id="f-setting-skillSettings-baseChanceToLearnNewSkill"></a>`baseChanceToLearnNewSkill` (number): Blank-World Default: `0.1`
- <a id="f-setting-skillSettings-skillLearningBonusModifier"></a>`skillLearningBonusModifier` (number): Blank-World Default: `0.01`
- <a id="f-setting-skillSettings-additionalXPRequiredPerSkillLevel"></a>`additionalXPRequiredPerSkillLevel` (number): Blank-World Default: `40`
- <a id="f-setting-skillSettings-newSkillGenerationEnabled"></a>`newSkillGenerationEnabled` (boolean): Blank-World Default: `true`

Official default [official]:

```json
{
 "maxSkillLevel": 25,
 "maxSkillSuccessLevel": 25,
 "skillXPRewards": {
  "small": 40,
  "medium": 60,
  "large": 100,
  "huge": 150
 },
 "xpFromNewSkill": 200,
 "trainingCooldown": 10,
 "skillBonusModifier": 1,
 "charXPPerSkillLevel": 5,
 "baseXPFromSkillUpgrade": 125,
 "skillTypeDifficultyBonus": {
  "none": 0,
  "magic": 0,
  "combat": 0,
  "utility": 0
 },
 "startingXPToLevelUpSkill": 100,
 "baseChanceToLearnNewSkill": 0.1,
 "skillLearningBonusModifier": 0.01,
 "additionalXPRequiredPerSkillLevel": 40,
 "newSkillGenerationEnabled": true
}
```

### Shape

- The validator checks types only: `"maxSkillLevel": "25"` fails with "Expecting number"; leaving out `newSkillGenerationEnabled` fails with "Expecting boolean"; an unknown key draws `game-state.schema.unknown-field`. An extra key inside `skillTypeDifficultyBonus` validated with no warning. [validator 2026-12-23]
- Survey (2 real worlds per branch): all fields present except `skillTypeDifficultyBonus.magic` in one world. [survey]
- A `Skill`'s `type` is a free string (blank skills use `"utility"`), so only `none`, `magic`, `combat` and `utility` have bonus entries by default. [validator 2026-12-23]

```json
"skillSettings": {
  "maxSkillLevel": 25, "maxSkillSuccessLevel": 25,
  "skillXPRewards": { "small": 40, "medium": 60, "large": 100, "huge": 150 },
  "xpFromNewSkill": 200, "trainingCooldown": 10, "skillBonusModifier": 1,
  "charXPPerSkillLevel": 5, "baseXPFromSkillUpgrade": 125,
  "skillTypeDifficultyBonus": { "none": 0, "magic": 0, "combat": 0, "utility": 0 },
  "startingXPToLevelUpSkill": 100, "baseChanceToLearnNewSkill": 0.1,
  "skillLearningBonusModifier": 0.01, "additionalXPRequiredPerSkillLevel": 40,
  "newSkillGenerationEnabled": true
}
```

This is the blank-world value; it validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38, 2026-12-08/09. [tested prod v38 2026-12-08] [retest due]

- **Character XP from a skill level-up.** With `charXPPerSkillLevel` 7, a skill level-up from 6 to 7 showed "+174 XP" and added 174 to the character's XP. With 500, the level-ups 6 to 7 and 7 to 8 gave 3,625 and 4,125. All three fit: `charXPPerSkillLevel` x new skill level + 125. The wiki did not find where the 125 comes from; it equals the default `baseXPFromSkillUpgrade`, but that link was not isolated by a test. Skills raised by a trigger gave no character XP. [tested prod v38 2026-12-09] [retest due]
- **Learning a skill.** A skill must be learned from a "New skill unlocked" card (Dismiss or Learn); until then the Trained Skills tab is empty and checks of that skill earn nothing toward it. Learn gave 200 character XP (equals the default `xpFromNewSkill`, not isolated) and started the skill at 0 of 100 skill XP; level 7 then needed 140 skill XP (matches 100 + 40, not isolated). When the card appears is unsettled: ten athletics turns at level 1 never brought it; at level 25 it came on the second athletics turn. [tested prod v38 2026-12-09] [retest due]
- **Check modifiers.** A skill check record lists the skill, difficulty, tier and modifiers such as "athletics 6"; no roll or score is shown. [tested prod v38 2026-12-09] [retest due]
- Patch notes: `maxSkillSuccessLevel`, when set, caps the total bonus across skills, attributes, abilities, random-roll bonuses and context modifiers (Beta Apr 24). `newSkillGenerationEnabled: false` stops the AI inventing skills (Beta Jun 5). Equipment skill bonuses no longer raise the XP needed to train (Prod Oct 27). [patch note, untested]
- Tested (v38, prod, round 6, Dec 9, 2026): `maxSkillLevel` 25: `player-skill` set 40 gave 25. `baseXPFromSkillUpgrade` 77: level-ups 6 to 7 and 7 to 8 gave the character 3,577 and 4,077 XP (500 x new level + 77), so the old "+125" is this setting's default. With `newSkillGenerationEnabled` false, only authored skills were offered (a light check). [tested prod v38 2026-12-09] [retest due]

Not tested yet: `skillXPRewards` sizes, `trainingCooldown`, `skillBonusModifier`, `skillTypeDifficultyBonus` (one magic check showed no visible +30), `baseChanceToLearnNewSkill`, `skillLearningBonusModifier`. [not yet tested]

### Pitfalls

- **Wrong types** (string numbers) are errors; keep numbers numeric. [tested prod v38 2026-12-09] [retest due]
- **Typos** in key names are only warnings (`unknown-field`) and do nothing. [validator 2026-12-23]
- **Do not expect trigger-raised skills to give character XP**; only natural level-ups did in tests. [tested prod v38 2026-12-09] [retest due]
- **Skill `attribute`** must be in `attributeSettings.attributeNames` exactly (see `attributeSettings` setting). [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same defaults, types and validator answers on prod, beta and alpha (2026-12-08, no differences). On alpha, equipment and temporary skill bonuses no longer raise training costs or block training at the cap, and new skills get matching bonuses already active (Alpha Oct 26); prod has the equipment part (Oct 27). [validator 2026-12-08]

Evidence:
- Blank-world `skillSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/skillSettings.json`).
- `POST /validate` probes: wrong type, missing boolean, unknown key (wiki skill-checks).
- Field survey, 2 real worlds per branch.
- Patch notes: Beta Apr 24, Beta Jun 5, Prod Oct 27, Alpha Oct 26.
- Live play, private production test world, v38, Dec 8, 2026/09 (rounds 1, 2, 4): skill level-up XP formula, learn card, 200 XP, 100 to 140 skill XP.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 5, 9, 10.
