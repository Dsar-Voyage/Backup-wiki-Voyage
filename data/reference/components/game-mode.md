---
id: component/GameMode
kind: component
title: "GameMode"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-26
published_because: [tested, official, patch-note]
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

The name and description sit in their own components, on all three branches. The name, description and `instructions` limits were checked again in this layout on 2026-12-26; the other rows are from 2026-12-08.

| Field | Type | Required | Draft limit | Publish limit |
|---|---|---|---|---|
| [Name](name.md)`.name` | string | yes | 180 | 120 |
| [Description](description.md)`.text` | string | yes | 750 | 500 |
| `GameMode.instructions` | string | yes | 7,500 | 5,000 |
| `GameMode.difficulty` | string | no | any string | any string |
| `GameMode.npcIntentInstructions` | string | no | 7,500 | 5,000 |
| `GameMode.askTheNarratorPrompt` | string | no | 1,500 | 1,000 |
| all modes together | | | 150,000 | 100,000 |

`difficulty` is not checked: `easy`, `Easy`, `very-easy`, `nightmare`, and the empty string validated; a number or `null` fails. Surveyed worlds store `very easy`, `easy`, `medium`, `hard`, `very hard` (lowercase, spaced). The total counts more than your text: ten modes with 5,000 + 5,000 characters failed at publish (`game-state.limit.game-modes`); nine passed.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-26):

```json
"mode0002": {
  "id": "mode0002",
  "components": {
    "GameMode": {
      "difficulty": "medium",
      "instructions": "Balance combat, exploration and conversation."
    },
    "Name": { "name": "Standard" },
    "Description": { "text": "The world as designed." },
    "Template": {},
    "Order": { "order": 1 }
  }
}
```

## How it works in play

The layout itself is not tested in play: all play below is from v38, where these were flat fields.

One test world, Nov 2026 (version not recorded): a mode's `npcIntentInstructions` that told every hostile NPC to attack each turn was why NPCs ignored a world-wide attack cap; the fix had to go into the mode text. So mode text overrides world-wide rules.

Not tested yet: what difficulty changes numerically, Ask the Narrator prompt effect, mode switching mid-game (Prod Sep 14 notes say players can change mode and difficulty after start; Alpha Sep 2 says owners can).

- Tested (v38, prod, round 6, Dec 9, 2026): the setup screen offered Very Easy, Easy, Medium (default), Hard and Very Hard, plus Narration Synced or Independent. Mid-game, Settings > Gameplay > Story Rules > Difficulty changes the level ("affects all players"). No numbers changed visibly.
- Round 6 (Dec 9, 2026) did not settle it: Ask the Narrator was not run. The Chat panel showed only an "Assistant" tab, a "Studio mode" switch, the input "Ask the assistant..." and the welcome "I'm your story assistant"; no conclusion about `askTheNarratorPrompt`.

## Pitfalls

- **Prod is stricter than beta and alpha.** On prod (revision 24) a mode without its name component, or in the old layout, fails: `game-state.entity.invariant`, "GameMode requires Name." and "GameMode requires Description.". On beta (revision 30) and alpha (revision 32) both validate, the old fields with only an unknown-field warning, so a name can be lost without an error.
- Write to the publish limits; drafts accept 1.5 times more.
- A typo in `difficulty` saves without a complaint; copy a surveyed spelling.
- If NPCs ignore a world rule, read every mode's text first.
- Previously published worlds must republish to use the new mode ordering (Alpha Sep 23).
- Renaming a mode once blocked publishing (fixed Prod Nov 13).

## Branch notes

- Layout: all three branches use this layout: prod at compatibility revision 24, beta at 30, alpha at 32 (checked 2026-12-26).
- Alpha's Studio offers five difficulty levels and "Use default (Medium)" (Dec 7).

## Related

[`Order` record](order.md), [`Template` record](template.md), [Game modes and difficulty](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/game-modes.html), [Narrator instructions and NPC intents](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-and-intents.html), [`death` setting](../settings/death.md)

## Evidence

- Validator: empty GameMode; 29 difficulty, 26 length cases, 5 world-setting cases, Dec 8, 2026, all branches; survey 16 records.
- One test world, Nov 2026 (game-modes article). Official agent guide "Game modes and world voices".
- Patch notes: Prod Aug 12, Sep 14, Sep 28, Nov 13; Beta Jun 4; Alpha Sep 2, Sep 23, Nov 7, Dec 7, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 steps 0, 3, 7: difficulty menu and mid-game change; chat panel.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC (component list per record type).
