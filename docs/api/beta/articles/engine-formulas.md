---
title: "Engine formulas: damage, checks, health and XP"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Damage and heal calculation lines (damageCalculation logs) read in the State Editor on a private production test world (engine v38), Dec 8-9, 2026: 13 lines with every multiplier named"
  - "Skill check records (successScore, modifiers, difficulty) from the same test world, Dec 8-9, 2026, and from a private alpha test world, Dec 9, 2026"
  - "NPC records read in the State Editor: a level 1 NPC on prod (78 / 78 health) and NPCs created at levels 7 and 40 on alpha (150 and 546 health), all tier average, Dec 9, 2026"
  - "Character sheet and Level Up cards at levels 1, 5 and 25 on prod, Dec 8-9, 2026 (health, XP bar, points)"
  - "Our v37 field notes, Nov 2026: NPC health by tier, damage inputs explained by a creator and cross-checked against logs (Oct 2026)"
  - "Official blank world for each branch (otherSettings, combatSettings, skillSettings, progressionSettings, successLevelSettings, the health Resource), fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: NPC health 51 and 15 at level 3 and 273 at level 40 fit the weak (0.5) and trivial (0.15) multipliers; with baseXPFromSkillUpgrade 77 skill level-ups gave 500 x level + 77; strength 11 showed a +2 modifier"
summary: "Every number we have seen the engine compute, with the formula where the data fits one, and a plain label where it does not."
---
This page collects the arithmetic behind Voyage combat, skill checks, health and experience. It is a summary sheet. The articles linked in each section hold the full evidence and the settings.

Each formula carries one of three labels:

- **Confirmed**: we read the inputs and the result in game logs or on the character sheet, and the formula fits every data point.
- **Fits, unconfirmed**: our numbers fit the formula, but we have too few data points, or we can't see one of the inputs.
- **Not yet tested**: the patch notes or a setting name suggest it, but we have no numbers.

Almost all numbers below were read on prod (engine v38) with blank-world settings, unless a line says otherwise. A world that changes those settings will get different numbers.

## Damage and healing

A calculated hit is written to the game's logs as one line per multiplier. Here is a real line from December 2026, a critical success by a hostile NPC against a level 1 character:

```text
critical success
32 (baseDamage)
× 1.00 (combinedMultipleActionModifier) = 32
× 1.00 (itemMultiplier) = 32
× 1.00 (impactModifier) = 32
× 1.00 (npcDamageMultiplier) = 32
× 1.14 (1 + randomFactor) = 36.49
× 1.00 (1 - damageReduction) = 36.49
× 1.00 (typeModifier) = 36.49
× 1.00 (difficultyModifier) = 36.49
× 1.00 (1 - armorReduction) = 36.49
× 1.00 (npcDamageReductionFactor) = 36.49
(final damage)
```

So final damage = base damage × the ten multipliers, rounded to a whole number. Heals use the same line with "(final healing)" at the end. Each term:

| Term | What we know | Label |
| --- | --- | --- |
| `baseDamage` | Grows with level and the success tier. See below. | Confirmed for the player's own hits and heals |
| `combinedMultipleActionModifier` | 0.66 for each target when one action heals two targets (November 2026 log). 1.00 for a single target. | Confirmed for two targets only |
| `itemMultiplier` | A creator explanation says each point of a weapon's damage bonus adds 10% to damage. Every v38 line we read had 1.00, and none involved a weapon with a damage bonus. | Fits, unconfirmed |
| `impactModifier` | Follows the impact rating (default guidance: 50 to 200, 100 normal). Every v38 line we read had 1.00. | Fits, unconfirmed |
| `npcDamageMultiplier` | An NPC's `damageModifier` of 2 showed as 1.02. | One data point |
| `1 + randomFactor` | Seen from 0.86 to 1.14 across 13 lines. | Observed range |
| `1 - damageReduction` | The level-gap reduction: 5% at one level apart, capped at 27.5% (a level 45 attacker against a level 1 target logged 0.72). | Confirmed in older logs |
| `typeModifier` | 0.50 for a resisted damage type, inherited from the NPC type. The notes give immune 0 and vulnerable 1.5 ([Beta, June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971)). | 0.5 confirmed; 0 and 1.5 from the notes |
| `difficultyModifier` | 1.00 in every line, all under the default game mode and difficulty. | Not yet tested at other difficulties |
| `1 - armorReduction` | 1.00 in every line. Our test armor had a skill bonus, not an armor bonus. The notes say armor bonuses reduce incoming damage ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)). | Not yet tested |
| `npcDamageReductionFactor` | An NPC's `damageReductionModifier` of 0.5 showed as 0.99 on hits it took. | One data point |

Rounding: every final number we saw rounded to the nearest whole point (20.61 became 21, 26.59 became 27, 36.49 became 36).

### Base damage by level

The player's own hits and heals are logged as "simple". Their base followed one curve at every level we read:

| Level | Base (logged) | 18.5 + 2.5 × (level − 1) + 2 × ⌊level ÷ 5⌋ |
| --- | --- | --- |
| 1 | 18.5 (a hit) | 18.5 |
| 5 | 30.5 (two heals) | 30.5 |
| 25 | 88.5 (a heal) | 88.5 |

**Confirmed** for these three levels: 2.5 per level, plus 2 more every 5 levels, from 18.5 at level 1. The level part matches the creator explanation in [How damage and healing are calculated](combat-damage.md). An ability heal and a potion heal at the same level had the same base.

NPC attacks are logged with their success tier, and the tier changes the base. One NPC's attacks had a base of 30 on a critical success, 18 on a success and 14 on a basic success. A second NPC's critical successes had 32, and a third NPC's mixed results had 10. We could not read these NPCs' levels, so the tier steps are **not yet worked out**.

### What does not change damage

- **Skill level.** The creator explanation leaves it out, and no log line names it.
- **`successBonus`.** It moves the NPC's roll, and through the roll its tier, but no log line names it. An NPC with `successBonus` 50 rolled critical success on all 4 attacks (scores 68.9 to 113.8), and one with −50 never got above mixed results (scores −69.4 to −28.5). See [Skill checks](skill-checks.md#npc-side-of-checks).
- **Attribute.** The creator explanation adds +1 damage per 2 points of a combat skill's attribute above 6, and spells get none. No v38 log line shows an attribute term, so this is **fits, unconfirmed**. The notes say combat skills get their attribute damage bonus even when the names differ only in capitalization ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).

Not every exchange writes a line. In one sparring match, a second NPC changed the player's health with no calculation logged.

## Skill checks

A check record holds the skill, a `difficulty` (such as `medium`), a list of modifiers, a `successScore` and the tier name. The default tiers turn the score into a result ([Skill checks](skill-checks.md#the-blank-world-default)):

| Score | Tier |
| --- | --- |
| −66 or lower | Critical Failure |
| −65 to −51 | Failure |
| −50 to −26 | Mixed Results |
| −25 to −1 | Basic Success |
| 0 to 24 | Success |
| 25 to 49 | Great Success |
| 50 or higher | Critical Success |

The scores we read always landed in the tier named next to them: −60 Failure, −35 Mixed Results, −25 Basic Success.

What the modifiers showed:

| Modifier | Seen | Label |
| --- | --- | --- |
| The linked attribute | `strength −5` with strength 8, on more than 20 checks on prod and alpha. | Fits (8 − 10) × 2.5 = −5, with `attributeBonusModifier` 2.5. We saw only one attribute value, so **unconfirmed**. |
| The skill | `athletics +2` at skill level 2. With a +5 skill item equipped, `athletics +7`. Later +6 and +8. | **Confirmed**: the skill's level including item bonuses. |
| A situational term | `Wet Rope −5` on one climb. | Seen once; we don't know what sets it. |

An untrained skill still adds its attribute modifier ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). `skillSettings.maxSkillSuccessLevel` (default 25) caps the total across skills, attributes, abilities, random-roll bonuses and context modifiers ([Beta, April 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1497374721711276092)).

**Not yet tested:** how the random part of the score is drawn, what each `difficulty` value adds or subtracts, and what `skillTypeDifficultyBonus` and `skillBonusModifier` do. So we can't give a full score formula. Rolls that match no skill are labeled "Action check" with their difficulty ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). On alpha, a failed action evaluation retries once and then falls back to a medium-difficulty check ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)).

## NPC health

| Data point | Level | Tier | Health |
| --- | --- | --- | --- |
| Prod, an authored NPC | 1 | average | 78 |
| Alpha, an NPC the game created in a region set to levels 7 to 9 | 7 | average | 150 |
| Alpha, an NPC the game created at a location set to levels 40 to 42 | 40 | average | 546 |

All three fit health = `npcMinHealth` + `npcHealthPerLevel` × level, with the blank-world `otherSettings` values 66 and 12 (66 + 12 = 78, 66 + 84 = 150, 66 + 480 = 546). **Confirmed** for tier average.

Other tiers scale it. Our v37 field notes (November 2026) recorded these tier multipliers: trivial 0.15, weak 0.5, elite 1.5, boss 1.7, mythic 1.85. Round 6 on prod v38 (December 2026, `npcHealthPerLevel` 12, `npcMinHealth` 66) **confirmed** weak and trivial: a weak NPC at level 3 had 51 health ((66 + 36) × 0.5), a trivial one at level 3 had 15 (102 × 0.15 = 15.3), and a generated weak NPC at level 40 had 273 ((66 + 480) × 0.5). Elite, boss and mythic are **not yet retested**, and we have no number for strong.

The same notes say health is filled in for every NPC at the start of a game, and that NPC records also accept `level`, `hpMax`, `hpCurrent` and `healthMultiplier`. The notes say authored NPCs with a fixed level get default health that matches that level ([Beta, May 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1504211243676733490)). NPCs created in play take their level from the region's or location's level range: the two alpha NPCs above landed at the bottom of their ranges. See [NPC records](npc-records.md).

`combatSettings.npcDailyHealingAmount` (default 999) has no description in any source, and we have not tested it.

## Player health and levels

| Rule | Seen | Label |
| --- | --- | --- |
| Starting health | 80 / 80 at level 1, the blank world's `health` resource (`initialValue` and `maxValue` 80). | Confirmed |
| Health per level | +10 maximum health per level (the resource's `gainPerLevel` 10): 120 at level 5, 320 at level 25. Current health rose by the same amount. | Confirmed |
| XP for the next level | `startingCharacterLevelUpRequirement` + `extraRequiredXPPerCharacterLevel` × (level − 1): the bar read 1,000 at level 1, 1,800 at level 3, 2,600 at level 5 and 10,600 at level 25. | Confirmed |
| Points per level | 1 ability point every level, 1 attribute point every 5th level (defaults). A jump from level 5 to 25 gave 20 ability points and 4 attribute points on one Level Up card. | Confirmed |
| Character XP from a skill level-up | `charXPPerSkillLevel` × the skill's new level + `baseXPFromSkillUpgrade` (default 125): 174 with the setting at 7 (level 7), 3,625 and 4,125 with it at 500 (levels 7 and 8). With `baseXPFromSkillUpgrade` set to 77, the same level-ups gave 3,577 and 4,077 (round 6). The new level counts item bonuses. | Confirmed |
| Skill XP for the next skill level | 100, 140, 180, 220 at base skill levels 1 to 4: `startingXPToLevelUpSkill` + `additionalXPRequiredPerSkillLevel` × (base level − 1). | Confirmed for levels 1 to 4. Item bonuses don't count toward the base. |
| Combat XP by NPC tier | `combatSettings.tierXPRewards` (trivial 10 to mythic 1,000). | Not yet tested |
| Attribute modifier on a check | (attribute − 10) × `attributeBonusModifier` (2.5), shown rounded down: −5 at 8 and +2 at 11 (2.5). | Fits two values (round 6) |

Settings, Level Up cards and traps are in [Levels, XP, abilities and resources](progression.md).

## Difficulty and game modes

Every damage line we read had `difficultyModifier` 1.00. The prod tests ran under the world's default game mode with no difficulty choice shown, and the alpha tests on Medium. We have **no numbers for the other four levels** (very easy, easy, hard, very hard). The notes say a game mode can set mechanical difficulty ([Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219)), but no note says which numbers it changes. See [Game modes and difficulty](game-modes.md#difficulty).

## Not yet tested

- The tier steps in NPC base damage, and how an NPC's level enters it.
- `difficultyModifier` at any difficulty other than the default.
- `armorReduction` with an armor bonus equipped.
- `itemMultiplier` with a weapon damage bonus, and `impactModifier` away from 100.
- The attribute term in damage.
- The random part and the difficulty part of a check score, `skillTypeDifficultyBonus` and `skillBonusModifier`.
- NPC tier health multipliers on v38 for strong, elite, boss and mythic; `healthMultiplier`; `npcDailyHealingAmount`.
- Combat XP per tier.

## Summary

- Final damage = base × ten named multipliers, rounded to a whole number. Heals use the same line.
- The player's base damage and healing is 18.5 at level 1, +2.5 per level and +2 every fifth level (confirmed at levels 1, 5 and 25).
- NPC health = (66 + 12 × level) × the tier multiplier with default settings (average 1, weak 0.5, trivial 0.15 confirmed on v38). Player health = 80 + 10 per level.
- Character XP needed = 1,000 + 400 × (level − 1). A skill level-up gives `charXPPerSkillLevel` × new level + `baseXPFromSkillUpgrade` (default 125) character XP.
- A check's modifiers are the skill's level (with item bonuses) and the attribute term (−5 at 8). The score formula and the difficulty, armor and item multipliers are still untested.

**Read more:** [How damage and healing are calculated](combat-damage.md), [Skill checks, success tiers and skills](skill-checks.md), [Levels, XP, abilities and resources](progression.md), [Game modes and difficulty](game-modes.md), [NPC records](npc-records.md).
