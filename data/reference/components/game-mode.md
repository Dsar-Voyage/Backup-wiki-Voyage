---
id: component/GameMode
kind: component
title: "GameMode"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/game-modes.html
---
# GameMode

## What it is

A game mode is a preset a player picks when a game starts. It can set the difficulty and add its own story, NPC-intent and Ask the Narrator instructions. A world with no modes skips the mode step.

## Where it lives

- Entity with a `GameMode` component plus `Template` (world definition). 16 surveyed. The blank world has none.
- Order in player setup comes from the `Order` component.
- No world setting for a default difficulty, player limits, timers or New Game+ was found (`otherSettings.maxPlayers`, `newGamePlus`, `defaultDifficulty` validate but draw unknown-field warnings).

## Shape

| Field | Type | Required | Draft limit | Publish limit |
|---|---|---|---|---|
| `name` | string | yes | 180 | 120 |
| `description` | string | yes | 750 | 500 |
| `instructions` | string | yes | 7,500 | 5,000 |
| `difficulty` | string | no | any string | any string |
| `npcIntentInstructions` | string | no | 7,500 | 5,000 |
| `askTheNarratorPrompt` | string | no | 1,500 | 1,000 |
| all modes together | | | 150,000 | 100,000 |

`difficulty` is not checked: `easy`, `Easy`, `very-easy`, `nightmare`, and the empty string validated; a number or `null` fails. Surveyed worlds store `very easy`, `easy`, `medium`, `hard`, `very hard` (lowercase, spaced). The total counts more than your text: ten modes with 5,000 + 5,000 characters failed at publish (`game-state.limit.game-modes`); nine passed.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"mode0002": {
  "id": "mode0002",
  "components": {
    "GameMode": {
      "name": "Standard",
      "description": "The world as designed.",
      "difficulty": "medium",
      "instructions": "Balance combat, exploration and conversation."
    },
    "Template": {},
    "Order": { "order": 1 }
  }
}
```

## How it works in play

One test world, Nov 2026 (version not recorded): a mode's `npcIntentInstructions` that told every hostile NPC to attack each turn was why NPCs ignored a world-wide attack cap; the fix had to go into the mode text. So mode text overrides world-wide rules.

Not tested yet: what difficulty changes numerically, Ask the Narrator prompt effect, mode switching mid-game (Prod Sep 14 notes say players can change mode and difficulty after start; Alpha Sep 2 says owners can).

## Pitfalls

- Write to the publish limits; drafts accept 1.5 times more.
- A typo in `difficulty` saves without a complaint; copy a surveyed spelling.
- If NPCs ignore a world rule, read every mode's text first.
- Previously published worlds must republish to use the new mode ordering (Alpha Sep 23).
- Renaming a mode once blocked publishing (fixed Prod Nov 13).

## Branch notes

- Same on all branches. Alpha's Studio offers five difficulty levels and "Use default (Medium)" (Dec 7).

## Related

[`Order` record](order.md), [`Template` record](template.md), [Game modes and difficulty](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/game-modes.html), [Narrator instructions and NPC intents](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-and-intents.html), [`death` setting](../settings/death.md)

## Evidence

- Validator: empty GameMode; 29 difficulty, 26 length cases, 5 world-setting cases, Dec 8, 2026, all branches; survey 16 records.
- One test world, Nov 2026 (game-modes article). Official agent guide "Game modes and world voices".
- Patch notes: Prod Aug 12, Sep 14, Sep 28, Nov 13; Beta Jun 4; Alpha Sep 2, Sep 23, Nov 7, Dec 7, 2026.
