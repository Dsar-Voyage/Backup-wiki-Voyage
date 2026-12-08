title: How damage and healing are calculated
section: engine
branches: [prod, beta]
verified: 2026-11-12
evidence:
- "Damage and heal lines in game logs (damageCalculation entries), Sep-Nov 2026"
- "Creator explanation cross-checked against logs, Oct 2026"
FACTS:
- A hit is built from four inputs, then reduced by the target. Skill level is NOT one of them.
- Level: base damage grows +2.5 per level, plus +2 more every 5 levels. The largest steady source of damage.
- Weapon: each point of an item's weapon damage adds +10% to everything dealt.
- Impact: 50-200, 100 being an ordinary blow; the game sets it from what the player did and how well it went (a glancing cut about half, a decisive hit about double).
- Attribute (combat skills only): +1 per 2 points of that skill's attribute above 6. Spells get no attribute bonus.
- Damage reduction from a level gap shows in logs as `x (1 - damageReduction)`: 5% at one level apart, capped at 27.5% (a level-45 drone against a level-1 character read `x 0.72`).
- NPC-level resistances apply, NPC-type arrays are inherited at runtime (`x 0.50 (typeModifier)`), and an NPC-level immunity beats the type's resistance.
- Purely narrative damage bypasses this profile (no damageCalculation entry), so phrase test attacks as clear attacks.
- Heals use the same formula: log line "heals -N ... baseDamage (by level and success tier) x combinedMultipleActionModifier (0.66 each for two targets) x itemMultiplier x impactModifier x random x (1 - damageReduction)". About 25 at level 1 and 72 at level 25 per single-target success. Ability bonuses only move the check tier, not the heal size. A heal with no wound in the story is refused or fails.
- The UI never shows an NPC's level or max HP.
