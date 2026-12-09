---
id: component/Ability
kind: component
title: "Ability"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# Ability

## What it is

An ability is a learned power with requirements, a skill-check bonus and a cooldown. Traits grant abilities, characters unlock them as they level, and triggers can add or remove them. Abilities can also be created in play by the AI.

## Where it lives

- Entity with an `Ability` component plus `Template` (world definition). 2,278 surveyed. Same on all branches.
- Granted by `Trait.abilities` (ability ids), the `player-abilities` effect (`add`/`remove`), and AI-learned abilities guided by `aiInstructions.generateLearnedAbilities`.
- World-wide knobs in `combatSettings`: `abilityTiers`, `defaultTierId`, `abilityBonus`, `abilityCooldown`, `abilityLearningInterval`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `description` | string | yes | 2,000 characters at publish, 3,000 in a draft (`game-state.limit.ability-description`). |
| `requirements` | array | yes (may be empty) | `{ type: "resource" \| "attribute" \| "skill" \| "trait", variable, amount }` or `{ type: "characterLevel", amount }`. Survey: 5,048 requirements: 2,630 trait, 1,777 skill, 641 characterLevel. |
| `bonus` | number | yes | Skill-check bonus. |
| `cooldown` | number | yes | |

`tier` and `tierId` on an Ability are unknown-field warnings (tiers live in `combatSettings`).

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"abil0001": {
  "id": "abil0001",
  "components": {
    "Ability": {
      "name": "Steady Hands",
      "description": "Calm focus under pressure.",
      "requirements": [],
      "bonus": 1,
      "cooldown": 3
    },
    "Template": {}
  }
}
```

## How it works in play

- Round 5 (2026-12-09, prod v38): with `abilityLearningInterval` 3 and 24 ability points at once, Learn Abilities showed "1 ready". The learn screen said "New discoveries are at least 3 turns apart". After one unlock it stayed at "0 ready" for 5 turns with no countdown. The world had no other eligible ability, so interval vs empty list is unresolved. Points do not equal learn chances.
Live play, Sep 2026 and Nov 2026 test worlds: every requirement is enforced together (trait, character level, skill); the character panel listed eligible abilities under "Unlockable Abilities" even with 0 ability points; the bonus showed on checks (+8 on one) and was withheld during cooldown. Ability bonuses move the check tier, not the size of a heal (field notes note, v37: "+9999 power" heals the same).

Live play on a private production test world (v38, Dec 8-9, 2026, round 3): with `abilityLearningInterval` 3, seven ordinary turns gave no learn chance ("Learn Abilities" stayed at 0 ready, 0 ability points); the "Learn Ability" button appears only with an ability point to spend (Prod Dec 5 notes).

- Tested (v38, prod, round 6, Dec 9, 2026): abilities added by `player-abilities` showed unlocked with a Use button and no tier label. Use applied the ability's own `bonus` (Brace +2), not its tier's bonus (4) or the flat `abilityBonus` (10); right after use the card read "2 turns remaining". A `characterLevel` 10 requirement did not lock an ability added at level 1. `remove` took it off.

Not tested yet: tier assignment of AI-learned abilities, `player-abilities` through `satisfyingPlayers`, whether requirements apply to abilities learned in play.

## Pitfalls

- Requirement `variable` must be an id (skill, resource, trait) or attribute name.
- Remove obsolete cost fields from generated abilities (Prod Aug 20 fix).
- `combatSettings.abilityBonus` and `abilityCooldown` stay required even with tiers; no source says which one wins.

## Branch notes

- Same on prod, beta, alpha. Ability tiers: Alpha Nov 11, Prod Nov 13, 2026; cooldown remaining shown on alpha (Oct 28).

## Related

[`Trait` record](trait.md), [`Skill` record](skill.md), [`Resource` record](resource.md), [`Template` record](template.md), [`player-abilities` effect](../effects/player-abilities.md), [`combatSettings` setting](../settings/combat-settings.md), [Levels, XP, abilities and resources](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html), [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)

## Evidence

- Live play, private production test world (engine v38), round 5, Dec 9, 2026: 24 points gave 1 ready; screen text 'at least 3 turns apart'; 0 ready for 5 turns after one unlock (only one eligible ability)
- Validator: empty Ability, starter world; survey 2,278 records (`docs/api/prod/records/Ability.json`), Dec 8, 2026.
- Live play: Sep 2026 and Nov 2026 test worlds; private production test world, engine v38, Dec 8-9, 2026 (round 3).
- Patch notes: Prod Aug 20, Oct 27, Nov 13, Dec 5; Alpha Oct 28, Nov 11, 2026. Field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 5: own bonus and cooldown used, requirement not enforced on a trigger-added ability.
