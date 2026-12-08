---
title: "How damage and healing are calculated"
section: engine
branches: [prod, beta]
verified: 2026-11-12
evidence:
  - "Damage and heal lines in game logs (damageCalculation entries), Sep-Nov 2026"
  - "Creator explanation cross-checked against logs, Oct 2026"
summary: "Voyage builds every calculated combat hit from four inputs and then reduces the result based on the target."
---
Voyage builds every calculated combat hit from four inputs and then reduces the result based on the target; purely narrative damage is the exception. Healing uses the same formula. Knowing what drives damage and healing, and what does not, helps you read logs and test combat when you build a world.

## The four inputs of a hit

A hit combines four inputs before the target reduces it. Skill level is not one of them.

| Input | How it works |
| --- | --- |
| Level | Base damage grows `+2.5` per level, plus `+2` more every 5 levels. This is the largest steady source of damage. |
| Weapon | Each point of an item's weapon damage adds `+10%` to everything dealt. |
| Impact | Ranges from `50-200`, with `100` being an ordinary blow. The game sets it from what the player did and how well it went (a glancing cut is about half, and a decisive hit is about double). |
| Attribute | Applies to combat skills only: `+1` per 2 points of that skill's attribute above 6. Spells get no attribute bonus. |

## How targets reduce damage

After the four inputs are set, the target reduces the hit:

- **Level gap:** Damage reduction from a level gap shows in logs as `x (1 - damageReduction)`. It is 5% at one level apart and capped at 27.5%. For example, a level-45 drone against a level-1 character read `x 0.72`.
- **Resistances and immunities:** NPC-level resistances apply. NPC-type arrays are inherited at runtime (`x 0.50 (typeModifier)`). An NPC-level immunity beats the type's resistance.

The UI never shows an NPC's level or max HP.

> **Tip**: Purely narrative damage bypasses this profile and produces no `damageCalculation` entry. When you test combat, phrase test attacks as clear attacks.

## How healing is calculated

Heals use the same formula as hits. In logs, a heal line follows this format:

```text
heals -N ... baseDamage (by level and success tier) x combinedMultipleActionModifier (0.66 each for two targets) x itemMultiplier x impactModifier x random x (1 - damageReduction)
```

Keep these points in mind when you test or check healing:

- **Heal size:** A single-target success heals about 25 at level 1 and 72 at level 25.
- **Multiple targets:** Healing two targets applies `combinedMultipleActionModifier` at `0.66` each.
- **Ability bonuses:** Ability bonuses only move the check tier. They do not change the heal size.
- **Wound requirement:** A heal with no wound in the story is refused or fails.

## Summary

- A hit is built from four inputs: level, weapon damage, impact (`50-200`), and attribute (combat skills only; spells get no attribute bonus). Skill level is not one of them.
- Level is the largest steady source of damage (`+2.5` per level, plus `+2` more every 5 levels), and each point of an item's weapon damage adds `+10%` to everything dealt.
- Targets reduce damage through level gaps (5% at one level apart, capped at 27.5%), NPC-level resistances, and inherited NPC-type arrays (`x 0.50 (typeModifier)`), where an NPC-level immunity beats the type's resistance.
- Heals use the same formula, healing about 25 at level 1 and 72 at level 25 per single-target success, require a wound in the story, and do not gain heal size from ability bonuses.
- Purely narrative damage bypasses this profile with no `damageCalculation` entry, and the UI never shows an NPC's level or max HP.
