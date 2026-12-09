---
title: "How damage and healing are calculated"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Damage and heal lines in game logs (damageCalculation entries), Sep-Nov 2026"
  - "Creator explanation cross-checked against logs, Oct 2026"
  - "Blank-world aiInstructions.generateActionInfo.impact on prod, beta and alpha, fetched 2026-12-08"
  - "POST /validate of impact texts of 600, 601, 2,000 and 10,000 characters on the starter world, draft and publish, prod, beta and alpha, 2026-12-08"
  - "NPC bonus fields: POST /validate results in Skill checks, all three branches, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Jun 29, Oct 27), Alpha (Sep 10, Oct 26, Nov 16, Nov 30), Production (Sep 21, Oct 5, Oct 19, Oct 26, Oct 27, Nov 19, 2026)"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: heals at level 5 (ability and potion) used baseDamage 30.5, at level 25 88.5, impactModifier 1.00, random factor 0.87-0.98"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: NPC damageModifier 2 showed as npcDamageMultiplier 1.02 and damageReductionModifier 0.5 as npcDamageReductionFactor 0.99; in a sparring match a mid-fight question was answered and fleeing needed no check"
  - "Live play on a private production test world (engine v38), round 3, Dec 9, 2026: hostile NPCs did not attack on arrival, answered a question mid-fight without attacking, and a flee attempt wrote a hidden move check"
summary: "Voyage builds every calculated combat hit from four inputs and then reduces the result based on the target."
---
Voyage builds every calculated combat hit from four inputs and then reduces the result based on the target; purely narrative damage is the exception. Healing uses the same formula. Knowing what drives damage and healing, and what does not, helps you read logs and test combat when you build a world.

## The four inputs of a hit

A hit combines four inputs before the target reduces it. Skill level is not one of them.

| Input | How it works |
| --- | --- |
| Level | Base damage grows `+2.5` per level, plus `+2` more every 5 levels. This is the largest steady source of damage. |
| Weapon | Each point of an item's weapon damage adds `+10%` to everything dealt. |
| Impact | `100` is an ordinary blow. The game sets it from what the player did and how well it went (a glancing cut is about half, and a decisive hit is about double). |
| Attribute | Applies to combat skills only: `+1` per 2 points of that skill's attribute above 6. Spells get no attribute bonus. |

### Impact guidance is editable

The `50-200` impact range comes from the default guidance, not from a fixed engine rule. The blank world on prod, beta and alpha has this text in `aiInstructions.generateActionInfo.impact` (the task and its limits are in [AI task instructions](ai-instructions.md#the-17-ai-tasks)):

```text
## Impact
Rate impact: 50-90 (low), 100 (normal), 120-150 (high), 150-200 (extreme) based on weapon power and action intensity.
```

You can rewrite it. The notes describe the limit in two ways. [Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636) adds editable Impact guidance under AI, Advanced, Action Info, "up to 600 characters". [Alpha, September 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547748972137807934) says custom impact guidance lets custom abilities deal up to 600 damage, and that existing worlds keep their current behavior.

The validator does not hold the text to 600 characters. On prod, beta and alpha, `impact` texts of 600, 601 and 2,000 characters validated at the draft and publish stages. A 10,000-character text failed with `game-state.limit.ai-instruction`, the general limit for one AI instruction section: 7,500 characters in a draft and 5,000 at publish (see [Limits](limits.md)). We have not tested impact values above 200 in play.

## How targets reduce damage

After the four inputs are set, the target reduces the hit:

- **Level gap:** Damage reduction from a level gap shows in logs as `x (1 - damageReduction)`. It is 5% at one level apart and capped at 27.5%. For example, a level-45 drone against a level-1 character read `x 0.72`.
- **Resistances and immunities:** NPC-level resistances apply. [NPC-type arrays](factions-and-lore.md#npc-types) are inherited at runtime (`x 0.50 (typeModifier)`). An NPC-level immunity beats the type's resistance.

The UI never shows an NPC's level or max HP.

### Immune, resisted and vulnerable

The notes give fixed multipliers for damage types. Traits can carry permanent resistances, vulnerabilities and immunities: immune damage deals 0, resisted damage is reduced (50%), and vulnerable damage is increased (150%) ([Beta, June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971)). The `x 0.50 (typeModifier)` we saw in logs matches the 50% figure.

Buffs use the same idea. Damage-type buffs were fixed so that immunity blocks matching damage and vulnerability increases it ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). On alpha, resistance, vulnerability and immunity buffs also recognize descriptive targets such as "Fire Damage" and "Fire Immunity", including in existing saves ([Alpha, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1564429269382471841)). We have not tested buff multipliers in logs.

## Tuning an NPC's combat

Creators can adjust each NPC's combat success, outgoing damage and damage resistance ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)). On the NPC record these are `successBonus`, `damageModifier` and `damageReductionModifier`, which the validator accepts. An NPC type can set a default `successBonus` for its NPCs ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). Any `successBonus`, including `0`, makes the narrator use the NPC's rolled outcome ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)). Field shapes, validator results and the NPC type limits are in [Skill checks](skill-checks.md#npc-side-of-checks).

The fields are small nudges, not multipliers. In a December 2026 prod test, an NPC with `damageModifier` 2 hit with `× 1.02 (npcDamageMultiplier)`, and the same NPC's `damageReductionModifier` 0.5 showed as `× 0.99 (npcDamageReductionFactor)` on hits it took. The damage lines also listed `difficultyModifier`, `(1 - armorReduction)` and `npcDamageReductionFactor`, all 1.00 except as noted. Not every exchange logs a calculation: a sparring fight with a second NPC changed health but wrote none.

## How healing is calculated

Heals use the same formula as hits. In logs, a heal line follows this format:

```text
heals -N ... baseDamage (by level and success tier) x combinedMultipleActionModifier (0.66 each for two targets) x itemMultiplier x impactModifier x random x (1 - damageReduction)
```

Keep these points in mind when you test or check healing:

- **Heal size (November 12, 2026 test):** A single-target success healed about 25 at level 1 and 72 at level 25. [Ability bonuses](progression.md#abilities) only moved the [check tier](skill-checks.md#success-tiers-successlevelsettings); they did not change the heal size.
- **Heal strength since then:** Creators can now make heal abilities and items stronger or weaker than one another ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). On alpha, healing abilities and items respect their stated strength on turns where the character heals without attacking ([Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044)). We have not retested heal sizes since these notes, so the numbers above may no longer hold.
- **Multiple targets:** Healing two targets applies `combinedMultipleActionModifier` at `0.66` each.
- **Wound requirement:** A heal with no wound in the story is refused or fails.

## Heal sizes in play

In a December 2026 test on prod, heals logged the same calculation as damage, as "heals -N damage" with the line "(final healing)" at the end:

| Heal | Level | `baseDamage` | Random factor | Health gained |
|---|---|---|---|---|
| Healing ability | 5 | 30.5 | × 0.92 | +28 |
| Healing potion (item) | 5 | 30.5 | × 0.87 | +27 |
| Healing ability | 25 | 88.5 | × 0.98 | +87 |

Every other multiplier was 1.00, impact included. The jump from 30.5 to 88.5 over 20 levels is 2.5 per level plus 2 more every 5 levels, the same level curve as damage. An item heal and an ability heal at the same level had the same base.

## Combat rules the notes describe

These come from the patch notes. One December 2026 prod test touched the first two, in a sparring match rather than a real fight: asking the opponent a question mid-fight got an answer and ended the exchange, and running out of the yard needed no skill check (the narration left the yard, but the game kept the party's location). A second test used NPCs written as hostile wreckers who "attack strangers on sight":

- They did not attack on arrival; the first turn was talk only. The fight started when the player struck.
- Mid-fight, the player asked the stronger wrecker a question. He answered, and that turn had no attack, no damage and no skill check. No message said talking was blocked.
- Running away did write a check: the State Editor held a `move` check (athletics, medium) with a result, but no skill-check chip showed in the story. The flight failed in the narration and the fight went on.

So in these tests talk was never blocked, and a flee check exists but is hidden from the story view.

- You cannot chat with an NPC that is still fighting you ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)).
- Fleeing right after a fight needs a skill check ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)).
- On alpha, successfully subdued NPCs keep their health and show as Subdued ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). See [Endings, death and permadeath](endings-and-death.md) for defeat and death.

## Branch differences

The damage and heal log lines above were read on prod and beta. The default impact guidance is the same on all three branches. Descriptive buff targets, heal strength on non-attack turns and Subdued health are in the alpha notes only so far.

## Summary

- A hit is built from four inputs: level, weapon damage, impact, and attribute (combat skills only; spells get no attribute bonus). Skill level is not one of them.
- Level is the largest steady source of damage (`+2.5` per level, plus `+2` more every 5 levels), and each point of an item's weapon damage adds `+10%` to everything dealt.
- Impact `50-200` is the default guidance in `generateActionInfo.impact`, which you can edit. The validator does not enforce the 600-character figure from the notes; the usual 5,000-character publish limit applies.
- Targets reduce damage through level gaps (5% at one level apart, capped at 27.5%), NPC-level resistances, and inherited NPC-type arrays (`x 0.50 (typeModifier)`). The notes give immune 0, resisted 50% and vulnerable 150%.
- NPCs take `successBonus`, `damageModifier` and `damageReductionModifier`; see [Skill checks](skill-checks.md).
- Heals use the same formula. In December 2026 a healing ability and a healing potion both used `baseDamage` 30.5 at level 5 (+28 and +27 health) and the ability 88.5 at level 25 (+87), with impact 1.00 each time.
- Purely narrative damage bypasses this profile with no `damageCalculation` entry, and the UI never shows an NPC's level or max HP.
- Death, permadeath and downed NPCs are covered in [Endings, death and permadeath](endings-and-death.md).

**Read more:** [Skill checks](skill-checks.md), [Levels, XP, abilities and resources](progression.md), [Endings, death and permadeath](endings-and-death.md), [Engine formulas](engine-formulas.md).
