---
id: setting/progressionSettings
kind: setting
title: "progressionSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# progressionSettings

## What it is

`progressionSettings` sets the character level curve and what each level grants: ability points, attribute points, trait picks, titles and XP for discovering locations. A creator uses it to set pacing and level caps.

## Where it lives

`initialGameState.progressionSettings`, a top-level world setting. Related: `levelUpTraitPool` lists `Trait` ids; trigger effects `player-level` and `player-experience` change level and XP; the Level Up card in play summarizes what a level granted.

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `startingCharacterLevelUpRequirement` | number | yes | `1000` |
| `extraRequiredXPPerCharacterLevel` | number | yes | `400` |
| `maxCharacterLevel` | number | yes | `100` |
| `abilityPointEveryLevels` | number | yes | `1` |
| `abilityPointsPerGrant` | number | yes | `1` |
| `attributePointEveryLevels` | number | yes | `5` |
| `attributePointsPerGrant` | number | yes | `1` |
| `maxAttributeValue` | number | yes | `999` |
| `traitPickEveryLevels` | number | yes | `10` |
| `traitPicksPerGrant` | number | yes | `1` |
| `locationDiscoveryXP` | number | yes | `10` |
| `levelUpTraitPool` | array of trait ids | yes | `[]` |
| `milestoneTitles` | array of `{ levelGranted: number, title: string }` | yes | Initiate (1), Adept (10), Veteran (20), Expert (30), Master (40), Legend (50) |

- A missing trait id in `levelUpTraitPool` is an error at draft and publish: `game-state.invariant.progression-level-up-trait-missing` ("Level-up trait pool references missing trait ...") plus an `invalid-reference` warning that lists allowed ids.
- No range checks were found for the numbers. Survey: both worlds per branch carry every field (29 milestone titles between them).

```json
"progressionSettings": {
  "startingCharacterLevelUpRequirement": 1000,
  "extraRequiredXPPerCharacterLevel": 400,
  "maxCharacterLevel": 100,
  "abilityPointEveryLevels": 1,
  "abilityPointsPerGrant": 1,
  "attributePointEveryLevels": 5,
  "attributePointsPerGrant": 1,
  "maxAttributeValue": 999,
  "traitPickEveryLevels": 10,
  "traitPicksPerGrant": 1,
  "locationDiscoveryXP": 10,
  "levelUpTraitPool": ["trat0001"],
  "milestoneTitles": [ { "levelGranted": 1, "title": "Novice" }, { "levelGranted": 15, "title": "Warden" } ]
}
```

Validated at draft and publish on prod, beta and alpha: a custom `milestoneTitles` list and `["trat0001"]` as the pool on the starter world (wiki progression article, 2026-12-08). The other values are blank-world defaults.

## How it works in play

Tested on prod test worlds.
- **Curve.** A Sept 2026 test world with start 600, extra 100 and `abilityPointEveryLevels` 2 showed the bar "36 / 700 XP" at level 2 and granted no ability point at level 2. So the XP bar at level N equals start + extra x (N - 1), and points follow the "every N levels" settings. Level-up grants matched the settings exactly. With the defaults, level 25 needed 10,600 XP (prod v38, 2026-12-09, round 3). Computed totals for the defaults: level 2 = 1,000 XP, level 3 = 1,400 more (2,400 total), level 5 total 6,400, level 10 total 23,400. These totals are computed, not observed.
- **`maxAttributeValue` 20** capped a `player-attribute` set of 40 to 20 (prod v38, Dec 8-9). It is separate from `attributeSettings.maxStartingAttribute`.
- **`locationDiscoveryXP` 37**: a new character started with 37 XP (the starting location). Revealing a location with the `known-entity` effect gave none; the first visit came with a story event worth 164 XP.
- `player-level` add 4 and set 25 mid-game each showed one Level Up card listing all levels gained. A `player-level` set below the current level kept attributes and points already spent; the XP bar restarted at 0 of the set level (field notes, v37, 2026-11-12).
- XP pace seen in one world (Sept 2026): quest steps and Major Events gave about 150-190 XP; level 5 took 21-25 turns.

- Tested (v38, prod, round 6, Dec 9, 2026): `maxCharacterLevel` 30: `player-level` set 99 gave 30, title Expert. One Level Up card listed levels 6-30: +10 health and +2 of the custom resource each level, an ability point each level, attribute points at 10, 15, 20, 25, 30. Trait picks came at 10 and 20 but not 30. "4 Milestone Titles Available" (Initiate, Adept, Veteran, Expert), each selectable. `levelUpTraitPool` traits were offered under "Unlockable Traits".

Not tested yet: why no trait pick came at level 30 (the cap), and non-default `attributePointEveryLevels`.

## Pitfalls

- **Pool with unknown trait ids** is an error (code above). Create the trait first.
- **Changing the cap but not the points.** `maxAttributeValue` only caps the attribute; starting values and the creation cap live in [`attributeSettings` setting](attribute-settings.md).
- **XP lost above a cap.** A level set by trigger restarts the bar at 0, so XP above a cap is lost (field notes).
- **Existing games** keep the world they started with; test curve changes in a new game.

## Branch notes

Same defaults, shape and validator answers on prod, beta and alpha (2026-12-08, no differences). The Level Progression editor arrived on Beta July 10; the single Level Up card on Prod Sep 28.

## Related

- [Levels, XP, abilities and resources](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)
- [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)
- [`combatSettings` setting](combat-settings.md), [`skillSettings` setting](skill-settings.md), [`attributeSettings` setting](attribute-settings.md)
- [`player-level` effect](../effects/player-level.md), [`player-experience` effect](../effects/player-experience.md), [`player-level` condition](../conditions/player-level.md)
- [`Trait` record](../components/trait.md)

## Evidence

- Blank-world `progressionSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/progressionSettings.json`).
- `POST /validate` probes Dec 8, 2026: custom titles, trait pool with valid and missing ids.
- Field survey, 2 real worlds per branch.
- Patch notes: Beta July 10 (Level Progression editor), Prod Sep 28 (Level Up card).
- Live play: Sept 2026 test world (curve); prod v38 test world Dec 8, 2026/09 (`maxAttributeValue`, `locationDiscoveryXP`, `player-level` cards, level 25 = 10,600 XP).
- Field notes: lowering a level by trigger (v37, Nov 12, 2026); XP pacing.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 11.
