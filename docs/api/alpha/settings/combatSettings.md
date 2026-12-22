# World setting `combatSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## combatSettings

### What it is

`combatSettings` holds the world-wide combat numbers: XP for defeating an NPC of each tier, the flat bonus and cooldown for abilities, the list of damage types, daily NPC healing, and (optionally) ability tiers. A creator uses it to pace combat rewards and to define the damage vocabulary that NPC resistances refer to. [official]

### Where it lives

`initialGameState.combatSettings`, a top-level world setting. Referenced by: [official]

- NPC and NPCType `vulnerabilities`, `resistances` and `immunities` (values should come from `damageTypes`). [official]
- NPC `tier` (keys of `tierXPRewards`). [official]
- The `aiInstructions.generateLearnedAbilities` task (`ability_tier` text picks a tier id from `abilityTiers`). [official]

### Fields

- <a id="f-setting-combatSettings-tierXPRewards"></a>`tierXPRewards` (object): Blank-World Default: `{ trivial: 10, weak: 50, average: 100, strong: 150, elite: 200, boss: 400, mythic: 1000 }`
- <a id="f-setting-combatSettings-abilityCooldown"></a>`abilityCooldown` (number): Blank-World Default: `20`
- <a id="f-setting-combatSettings-abilityBonus"></a>`abilityBonus` (number): Blank-World Default: `10`
- <a id="f-setting-combatSettings-npcDailyHealingAmount"></a>`npcDailyHealingAmount` (number): Blank-World Default: `999`
- <a id="f-setting-combatSettings-damageTypes"></a>`damageTypes` (array): Blank-World Default: `piercing, slashing, bludgeoning, poisoning, fire, lightning, wind, water, arcane, light, dark, psychic`
- <a id="f-setting-combatSettings-damageTypePresentation"></a>`damageTypePresentation` (object): Blank-World Default: `{}`

Official default [official]:

```json
{
 "tierXPRewards": {
  "trivial": 10,
  "weak": 50,
  "average": 100,
  "strong": 150,
  "elite": 200,
  "boss": 400,
  "mythic": 1000
 },
 "abilityCooldown": 20,
 "abilityBonus": 10,
 "npcDailyHealingAmount": 999,
 "damageTypes": [
  "piercing",
  "slashing",
  "bludgeoning",
  "poisoning",
  "fire",
  "lightning",
  "wind",
  "water",
  "arcane",
  "light",
  "dark",
  "psychic"
 ],
 "damageTypePresentation": {}
}
```

### Shape

Rules from validator probes (prod, beta, alpha, draft and publish, 2026-12-08): [validator 2026-12-08]

- `tierXPRewards` needs all seven keys; `{ "boss": 600 }` alone fails with an `invalid-value` error per missing tier. Copy the whole object when you change one value. [validator 2026-12-22]
- `abilityTiers` holds 1 to 10 tiers (code `ability-tier-settings`). Each `name` is unique, nonblank, at most 120 characters. `defaultTierId` must name an existing tier. [validator 2026-12-22]
- `abilityBonus` and `abilityCooldown` stay required even when tiers exist. [validator 2026-12-22]
- `abilityLearningInterval` `5` and `0` validated; `-1` and `1.5` fail with `ability-tier-settings`: "Use a non-negative whole-turn learning interval." Of 54 other guessed names in `combatSettings`, all drew `game-state.schema.unknown-field`. [validator 2026-12-22]
- `damageTypePresentation`: field notes say it takes one emoji per damage type, shown on Combat Result chips (v37, 2026-10). Its exact value shape was not probed by the wiki; the blank value is `{}`. [tested v37 2026-10] [retest due]
- NPC damage-type arrays with `"Fire"` (capitalized) drew a warning that lists the allowed lowercase values. [validator 2026-12-22]

The `catalog.py` stub lists only the first ten fields; `abilityTiers`, `defaultTierId` and `abilityLearningInterval` come from the wiki progression article and are not in the blank world. [official]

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

The ability-tier part validated when merged into the blank world's `combatSettings`, at draft and publish on prod, beta and alpha (wiki progression article, 2026-12-08). The rest is the blank-world value. [validator 2026-12-08]

### How it works in play

- Round 5 (2026-12-09, prod v38): with `abilityLearningInterval` 3 and 24 ability points at once, Learn Abilities showed "1 ready". The learn screen said "New discoveries are at least 3 turns apart". After one unlock it stayed at "0 ready" for 5 turns with no countdown. The world had no other eligible ability, so interval vs empty list is unresolved. Points do not equal learn chances.
Live evidence is thin. [tested prod v38 2026-12-09] [retest due]
- `abilityLearningInterval` 3: no learn chance appeared over seven turns when the character had no ability points (prod v38, 2026-12-09, round 3). So the setting alone did not trigger learning. [tested prod v38 2026-12-09] [retest due]
- `tierXPRewards`: the notes say it sets XP for defeating an NPC of each tier (Prod Nov 19 patch note). Every NPC `tier` seen in the field survey is one of its keys. No live test of the amounts is recorded. [tested prod]
- The "Learn Ability" button appears only when the player has an ability point to spend (Prod Dec 5 note). [tested prod]
- Tested (v38, prod, round 6, Dec 9, 2026): with `abilityTiers` (minor bonus 4 / cooldown 2, major 12 / 8) and flat `abilityBonus` 10 / `abilityCooldown` 20, trigger-added abilities used their own values (+2, 3 turns): neither tiers nor flat values applied to authored abilities. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `damageTypePresentation` is `{ "<damageType>": { "emoji": string } }`; a plain string, number, array or unknown type key errors; extra fields (`icon`, `color`) are unknown-field warnings. [validator 2026-12-09]

Not tested yet: XP actually granted per tier (no defeat XP seen in round 6), what applies to AI-learned abilities once tiers exist, what `npcDailyHealingAmount` does, and what `abilityLearningInterval` counts. [not yet tested]

### Pitfalls

- **Changing one tier reward only.** Missing tier keys are errors. Send all seven. [tested prod v38 2026-12-09] [retest due]
- **Tiers without `defaultTierId`** (or with an unknown id) fail validation (`ability-tier-settings`). [validator 2026-12-22]
- **Capitalized damage types** in NPC arrays only warn, but they will not match. Use the lowercase list values. [tested prod v38 2026-12-09] [retest due]
- **The Ability record has no tier field.** `tier` and `tierId` on an Ability draw `unknown-field`. [validator 2026-12-22]
- On alpha, combat XP no longer uses the New Game+ multiplier and every party member gets the amount shown (Alpha Nov 18 note; not in prod or beta notes yet). [tested prod v38 2026-12-09] [retest due]

### Branch notes

Blank-world defaults and validator answers are the same on prod, beta and alpha (wiki field diff and probes, 2026-12-08). Ability tiers were announced on Alpha Nov 11 and Prod Nov 13. `tierXPRewards` came to prod Nov 19. The alpha-only XP change is above. [patch note, untested]

Evidence:
- Live play, private production test world (engine v38), round 5, Dec 9, 2026: 24 points gave 1 ready; screen text 'at least 3 turns apart'; 0 ready for 5 turns after one unlock (only one eligible ability)
- Blank-world `combatSettings`, prod/beta/alpha, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/combatSettings.json`, no branch differences).
- `POST /validate` probes Dec 8, 2026: tier XP with a missing key, ability tiers, `abilityLearningInterval` values, 54 guessed names (wiki progression article).
- Field survey, 2 real worlds per branch: field types and counts.
- Patch notes: Prod Nov 19 (`tierXPRewards`), Alpha Aug 18, Alpha Nov 11, Prod Nov 13 (ability tiers), Alpha Nov 18, Prod Dec 5.
- Live play, private production test world, v38, Dec 9, 2026 round 3: `abilityLearningInterval` 3 gave no learn chance.
- Field notes: `damageTypePresentation` emoji on Combat Result chips (v37).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 5, probe P07.
