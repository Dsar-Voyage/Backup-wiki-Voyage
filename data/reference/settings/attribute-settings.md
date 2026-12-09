---
id: setting/attributeSettings
kind: setting
title: "attributeSettings"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# attributeSettings

## What it is

`attributeSettings` names the character attributes and sets their starting numbers, caps and modifier tables. A creator changes it to rename attributes (for example to a different stat system) or to change how many points players get at creation.

## Where it lives

`initialGameState.attributeSettings`, a top-level world setting. Referenced by each `Skill`'s `attribute` field, by `PremadeCharacter.attributes`, by the `player-attribute` effect and by the character creator. The level-based cap `maxAttributeValue` is in [`progressionSettings` setting](progression-settings.md).

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `attributeNames` | array of strings | yes | `strength, dexterity, constitution, intelligence, wisdom, charisma` |
| `startingAttributeValue` | number | yes | `8` |
| `startingAttributePoints` | number | yes | `16` |
| `maxStartingAttribute` | number | yes | `16` |
| `lowAttributeThreshold` | number | yes | `2` |
| `lowAttributeTraits` | object | yes | `{}` |
| `attributeBonusModifier` | number | yes | `2.5` |
| `attributeStatModifiers` | object | yes | `{}` |
| `attributeDamageModifiers` | object | yes | `{}` |
| `attributeDamageReductionModifiers` | object | yes | `{}` |

- The inner shape of the four object fields is not documented in any source (they are empty in the blank world; the survey records only that they are objects).
- Every Skill's `attribute` must match an entry in `attributeNames` exactly (`"Dexterity"` and `"luck"` drew `game-state.invariant.invalid-choice`). Renaming attributes leaves the seven blank-world skills pointing at old names: one warning per skill.
- A premade character attribute above `maxStartingAttribute` is an error `game-state.invariant.premade-attribute-cap` at draft and publish on all three branches.
- Survey: both worlds per branch carry every field.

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

This is the blank-world value; it validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Little is tested.
- In a Dec 2026 prod v38 test, a skill check record listed modifiers such as "strength -5" for an attribute of 8 and "athletics 6" for a trained skill. The wiki does not connect "-5" to `attributeBonusModifier` (2.5) by a formula; no test isolated it.
- An untrained skill check includes the linked attribute modifier (Prod Sep 28 patch note).
- The `maxStartingAttribute` cap on premades is enforced by the validator (not a play behavior).

Not tested yet: how `attributeBonusModifier` turns an attribute into a check modifier, the shape and effect of `attributeStatModifiers`, `attributeDamageModifiers`, `attributeDamageReductionModifiers` and `lowAttributeTraits`, `lowAttributeThreshold`, and what `startingAttributePoints` allows in the creator. Test by changing one value at a time on a test world.

## Pitfalls

- **Renaming attributes** without updating Skills, premades and `player-attribute` effects (warnings for skills, `invalid-choice` for exact-name mismatches).
- **Premade attributes above `maxStartingAttribute`** are a publish-blocking error.
- **Confusing the two caps.** `maxStartingAttribute` limits creation and premades; `progressionSettings.maxAttributeValue` limits the attribute in play.
- **Unknown inner shapes.** Do not invent keys inside the modifier maps; none is documented.

## Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). Studio has pointed out premade-cap violations since Prod Dec 5; published worlds and running games are not changed.

## Related

- [Skill checks, success tiers and skills](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html)
- [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)
- [`skillSettings` setting](skill-settings.md), [`progressionSettings` setting](progression-settings.md), [`characterCreationSettings` setting](character-creation-settings.md)
- [`Skill` record](../components/skill.md), [`PremadeCharacter` record](../components/premade-character.md), [`player-attribute` effect](../effects/player-attribute.md)
- [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)

## Evidence

- Blank-world `attributeSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/attributeSettings.json`).
- `POST /validate` probes Dec 8, 2026: skill attribute choices, premade cap (wiki skill-checks, character-creation).
- Field survey, 2 real worlds per branch.
- Patch notes: Prod Sep 28, Prod Dec 5.
- Live play, private production test world, v38, Dec 8, 2026/09: check record modifiers.
