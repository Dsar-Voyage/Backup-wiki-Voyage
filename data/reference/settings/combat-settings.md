---
id: setting/combatSettings
kind: setting
title: "combatSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# combatSettings

## What it is

`combatSettings` holds the world-wide combat numbers: XP for defeating an NPC of each tier, the flat bonus and cooldown for abilities, the list of damage types, daily NPC healing, and (optionally) ability tiers. A creator uses it to pace combat rewards and to define the damage vocabulary that NPC resistances refer to.

## Where it lives

`initialGameState.combatSettings`, a top-level world setting. Referenced by:
- NPC and NPCType `vulnerabilities`, `resistances` and `immunities` (values should come from `damageTypes`).
- NPC `tier` (keys of `tierXPRewards`).
- The `aiInstructions.generateLearnedAbilities` task (`ability_tier` text picks a tier id from `abilityTiers`).

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `tierXPRewards` | object | yes | `{ trivial: 10, weak: 50, average: 100, strong: 150, elite: 200, boss: 400, mythic: 1000 }` |
| `tierXPRewards.<tier>` | number | yes, all seven keys | as above |
| `abilityCooldown` | number | yes | `20` |
| `abilityBonus` | number | yes | `10` |
| `npcDailyHealingAmount` | number | yes (blank world has it) | `999` |
| `damageTypes` | array of strings | yes (blank world has it) | `piercing, slashing, bludgeoning, poisoning, fire, lightning, wind, water, arcane, light, dark, psychic` |
| `damageTypePresentation` | object | yes (blank world has it) | `{}` |
| `abilityTiers` | array of `{ id, name, cooldown, bonus, guidance? }` | optional | not in the blank world |
| `defaultTierId` | string | required when `abilityTiers` is used | not in the blank world |
| `abilityLearningInterval` | whole number, 0 or more | optional | not in the blank world |

Rules from validator probes (prod, beta, alpha, draft and publish, 2026-12-08):
- `tierXPRewards` needs all seven keys; `{ "boss": 600 }` alone fails with an `invalid-value` error per missing tier. Copy the whole object when you change one value.
- `abilityTiers` holds 1 to 10 tiers (code `ability-tier-settings`). Each `name` is unique, nonblank, at most 120 characters. `defaultTierId` must name an existing tier.
- `abilityBonus` and `abilityCooldown` stay required even when tiers exist.
- `abilityLearningInterval` `5` and `0` validated; `-1` and `1.5` fail with `ability-tier-settings`: "Use a non-negative whole-turn learning interval." Of 54 other guessed names in `combatSettings`, all drew `game-state.schema.unknown-field`.
- `damageTypePresentation`: field notes say it takes one emoji per damage type, shown on Combat Result chips (v37, 2026-10). Its exact value shape was not probed by the wiki; the blank value is `{}`.
- NPC damage-type arrays with `"Fire"` (capitalized) drew a warning that lists the allowed lowercase values.

The `catalog.py` stub lists only the first ten fields; `abilityTiers`, `defaultTierId` and `abilityLearningInterval` come from the wiki progression article and are not in the blank world.

```json
"combatSettings": {
  "tierXPRewards": { "trivial": 10, "weak": 50, "average": 100, "strong": 150, "elite": 200, "boss": 400, "mythic": 1000 },
  "abilityCooldown": 20,
  "abilityBonus": 10,
  "npcDailyHealingAmount": 999,
  "damageTypes": ["piercing", "slashing", "bludgeoning", "poisoning", "fire", "lightning", "wind", "water", "arcane", "light", "dark", "psychic"],
  "damageTypePresentation": {},
  "abilityTiers": [
    { "id": "minor", "name": "Minor", "cooldown": 3, "bonus": 2, "guidance": "Small, everyday tricks." },
    { "id": "major", "name": "Major", "cooldown": 10, "bonus": 6 }
  ],
  "defaultTierId": "minor",
  "abilityLearningInterval": 5
}
```

The ability-tier part validated when merged into the blank world's `combatSettings`, at draft and publish on prod, beta and alpha (wiki progression article, 2026-12-08). The rest is the blank-world value.

## How it works in play

- Round 5 (2026-12-09, prod v38): with `abilityLearningInterval` 3 and 24 ability points at once, Learn Abilities showed "1 ready". The learn screen said "New discoveries are at least 3 turns apart". After one unlock it stayed at "0 ready" for 5 turns with no countdown. The world had no other eligible ability, so interval vs empty list is unresolved. Points do not equal learn chances.
Live evidence is thin.
- `abilityLearningInterval` 3: no learn chance appeared over seven turns when the character had no ability points (prod v38, 2026-12-09, round 3). So the setting alone did not trigger learning.
- `tierXPRewards`: the notes say it sets XP for defeating an NPC of each tier (Prod Nov 19 patch note). Every NPC `tier` seen in the field survey is one of its keys. No live test of the amounts is recorded.
- The "Learn Ability" button appears only when the player has an ability point to spend (Prod Dec 5 note).

- Tested (v38, prod, round 6, Dec 9, 2026): with `abilityTiers` (minor bonus 4 / cooldown 2, major 12 / 8) and flat `abilityBonus` 10 / `abilityCooldown` 20, trigger-added abilities used their own values (+2, 3 turns): neither tiers nor flat values applied to authored abilities.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `damageTypePresentation` is `{ "<damageType>": { "emoji": string } }`; a plain string, number, array or unknown type key errors; extra fields (`icon`, `color`) are unknown-field warnings.

Not tested yet: XP actually granted per tier (no defeat XP seen in round 6), what applies to AI-learned abilities once tiers exist, what `npcDailyHealingAmount` does, and what `abilityLearningInterval` counts.

## Pitfalls

- **Changing one tier reward only.** Missing tier keys are errors. Send all seven.
- **Tiers without `defaultTierId`** (or with an unknown id) fail validation (`ability-tier-settings`).
- **Capitalized damage types** in NPC arrays only warn, but they will not match. Use the lowercase list values.
- **The Ability record has no tier field.** `tier` and `tierId` on an Ability draw `unknown-field`.
- On alpha, combat XP no longer uses the New Game+ multiplier and every party member gets the amount shown (Alpha Nov 18 note; not in prod or beta notes yet).

## Branch notes

Blank-world defaults and validator answers are the same on prod, beta and alpha (wiki field diff and probes, 2026-12-08). Ability tiers were announced on Alpha Nov 11 and Prod Nov 13. `tierXPRewards` came to prod Nov 19. The alpha-only XP change is above.

## Related

- [Levels, XP, abilities and resources](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)
- [`progressionSettings` setting](progression-settings.md)
- [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)
- [`Ability` record](../components/ability.md), [`NPC` record](../components/npc.md), [`NPCType` record](../components/npc-type.md)
- [`aiInstructions` setting](ai-instructions.md)

## Evidence

- Live play, private production test world (engine v38), round 5, Dec 9, 2026: 24 points gave 1 ready; screen text 'at least 3 turns apart'; 0 ready for 5 turns after one unlock (only one eligible ability)
- Blank-world `combatSettings`, prod/beta/alpha, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/combatSettings.json`, no branch differences).
- `POST /validate` probes Dec 8, 2026: tier XP with a missing key, ability tiers, `abilityLearningInterval` values, 54 guessed names (wiki progression article).
- Field survey, 2 real worlds per branch: field types and counts.
- Patch notes: Prod Nov 19 (`tierXPRewards`), Alpha Aug 18, Alpha Nov 11, Prod Nov 13 (ability tiers), Alpha Nov 18, Prod Dec 5.
- Live play, private production test world, v38, Dec 9, 2026 round 3: `abilityLearningInterval` 3 gave no learn chance.
- Field notes: `damageTypePresentation` emoji on Combat Result chips (v37).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 5, probe P07.
