---
id: component/Skill
kind: component
title: "Skill"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html
---
# Skill

## What it is

A skill is something a character can be trained in (athletics, persuasion). It is tied to one attribute, grows with use and training, and is what skill checks roll against. The blank world has seven utility skills.

## Where it lives

- Entity with a `Skill` component plus `Template` (world definition). 250 surveyed. The id of a blank-world skill equals its lowercase name.
- Referenced by `Trait.skills`, `Ability.requirements`, `ItemDefinition.bonuses` (type `skill`); effects `player-skill`; condition `skill-value`.
- World-wide knobs in `skillSettings` (`maxSkillLevel` 25, `newSkillGenerationEnabled`, XP fields).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | An empty string validated. |
| `attribute` | string | yes | Must be one of `attributeSettings.attributeNames`, exact case; `"Dexterity"` or `"luck"` -> `game-state.invariant.invalid-choice`. |
| `type` | string | yes | Any string validated. Blank world uses `utility`; `skillSettings.skillTypeDifficultyBonus` has keys `none`, `magic`, `combat`, `utility`. |
| `description` | string | yes | |
| `startingItems` | `[{ item, quantity }]` | yes (may be empty) | Bad id = warning. |

Blank-world skills (all `utility`): acrobatics (dexterity), athletics (strength), intimidation (charisma), investigation (intelligence), performance (charisma), persuasion (charisma), survival (constitution). Up to 250 skill definitions may publish.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08; also validated without `Template`, keep it anyway):

```json
"skil0001": {
  "id": "skil0001",
  "components": {
    "Skill": {
      "name": "Seamanship",
      "attribute": "dexterity",
      "type": "utility",
      "description": "Handling boats, knots and rigging.",
      "startingItems": []
    },
    "Template": {}
  }
}
```

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026, rounds 1-4):
- The check record held only the skill, difficulty, tier reached and modifiers ("athletics 6", "strength -5" for an attribute of 8); no roll or score was shown.
- A skill level-up gave character XP equal to `charXPPerSkillLevel` x new skill level + 125 (7 x 7 + 125 = 174; 500 x 7 + 125 = 3,625; 500 x 8 + 125 = 4,125); a skill raised by a `player-skill` trigger gave none.
- A skill must be learned from a "New skill unlocked" card (Dismiss or Learn); Learn gave 200 XP and started it at 0 of 100 skill XP; level 7 then needed 140. When the card appears is not settled (10 turns at level 1 never brought it; at level 25 it came on the second athletics turn).
- `skill-value` `greaterThanOrEqual` 0 matched an untrained skill; 99 did not.
- An equipped item's skill bonus counted toward the skill level.

- Tested (v38, prod, round 6, Dec 9, 2026): a skill raised by a trigger counted as trained (Trained Skills, "0/100 XP", "+5 from Climbing Gloves"). Skill XP to the next level read 100 at level 1 and 180 at level 3.
- Tested (v38, prod, round 6, Dec 9, 2026): with `newSkillGenerationEnabled` false, only authored skills were offered in "New skill unlocked" cards across games (a light check).
- Round 6 (Dec 9, 2026) did not settle it: a Tide Magic check (type magic, `skillTypeDifficultyBonus.magic` 30) showed wisdom -5 and tide magic 3, Mixed Results; no +30 and no score were visible.

Not tested yet: `type` effect on difficulty bonuses; `newSkillGenerationEnabled` false over longer play.

## Pitfalls

- `attribute` is case-sensitive and must exist in `attributeSettings.attributeNames`.
- A premade has no `skills` field; give skills through traits (`Trait.skills`).
- The effect and condition take the skill **id**.

## Branch notes

- Same on prod, beta, alpha. An untrained check includes the attribute modifier (Prod Sep 28); skill checks are called more consistently (Prod Nov 17); on alpha a failed action evaluation retries once, then a medium-difficulty check (Nov 13).

## Related

[`Trait` record](trait.md), [`Ability` record](ability.md), [`ItemDefinition` record](item-definition.md), [`Template` record](template.md), [`player-skill` effect](../effects/player-skill.md), [`skill-value` condition](../conditions/skill-value.md), [`skillSettings` setting](../settings/skill-settings.md), [`attributeSettings` setting](../settings/attribute-settings.md), [Skill checks, success tiers and skills](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html), [Levels, XP, abilities and resources](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)

## Evidence

- Validator: empty Skill and 107 skill-check cases, Dec 8, 2026, all branches; blank-world skeleton; survey 250 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (progression, skill-checks, trigger-phases articles).
- Patch notes: Beta Jun 5, Jun 12; Prod Sep 28, Nov 17; Alpha Nov 13, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 4, 10: trigger-raised skill is trained; only authored skills offered.
