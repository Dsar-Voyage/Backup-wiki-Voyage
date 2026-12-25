---
title: "Game modes and difficulty"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-25
evidence:
  - "Official agent guide for each branch, component table and Game modes section, fetched 2026-12-08"
  - "OpenAPI description for each branch: initialGameState note on game mode presets, GET /feedback context field, fetched 2026-12-08"
  - "Official draft validator, empty GameMode component on a blank world, and the starter world's GameMode, each branch, fetched 2026-12-08"
  - "Blank-world snapshot for each branch: no GameMode records, death.permadeath, otherSettings, 2026-12-08"
  - "Field survey of 16 GameMode records in 2 real worlds per branch, 2026-12-08, including the difficulty value each mode stores"
  - "POST /validate probes on the starter world, draft and publish stages, prod, beta and alpha, 2026-12-08 (nothing saved): 29 difficulty, Template, ordering and extra-field cases, 26 length cases, 5 world-setting cases, and the example below"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Aug 12, Sep 14, Sep 28, Nov 9, Nov 13, Nov 19), Beta (Apr 26, Jun 4, Jun 12, Jun 29, Aug 13), Alpha (May 1, Jun 2, Sep 2, Sep 21, Sep 23, Nov 7, Nov 13, Nov 18, Dec 7)"
  - "One test world, Nov 2026: a game mode's npcIntentInstructions turned out to be why NPCs ignored a world-wide attack rule"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: five difficulty choices at setup, Medium default; difficulty changeable mid-game under Settings > Gameplay > Story Rules; no numbers observed"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), Game Modes editor offers the five supported difficulty levels; Beta (Dec 9, 2026) lists the same fix"
  - "Official alpha agent guide and OpenAPI description, fetched 2026-12-16 UTC, alpha blank world at v39 compatibility revision 14 (revision 11 the day before): the components list adds GameMode (required Name, Description), Quest (required Name) and Arc (optional Name), and the game modes section puts a mode's display name in components.Name.name and its summary in components.Description.text"
  - "POST /validate on the starter world, 2026-12-16 UTC, prod and beta at revision 9, alpha at revision 14, draft and publish: the two-mode example below with name and description inside GameMode was valid on prod and beta and failed on alpha (4 errors, \"GameMode requires Name.\" and \"GameMode requires Description.\", game-state.entity.invariant, plus 4 unknown-field warnings); with them in Name.name and Description.text it was valid on alpha with 0 errors and 0 warnings and failed on prod and beta (\"Expecting string at entities.mode0001.components.GameMode.0.0.name\"); on alpha a 121-character Name.name and a 501-character Description.text failed at publish only, 120 and 500 passed; nothing was saved"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, 2026-12-25 UTC, nothing saved, at draft (the main records also at publish), prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32): the starter game mode without Name or Description and in the old layout"
summary: "Game modes are the presets players pick when a game starts. Each one can set the difficulty and add its own story, NPC and Ask the Narrator instructions. This page covers what the validator accepts and which play choices stay with players and hosts."
---
A world offers play modes through one record type, `GameMode`. Players pick a mode when they start a game. A mode can set the difficulty and add its own instructions for the narrator, for NPC planning and for Ask the Narrator. Everything else people call a "mode" is chosen by players or hosts, not stored in your world: solo or multiplayer, Creative or Voyage mode, turn timers and player limits.

## What your world controls

| Control | Where it lives | Blank-world default |
| --- | --- | --- |
| Game modes players choose from | `initialGameState.entities[id].components.GameMode` ([GameMode](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/GameMode.html)) | None. The blank world has no GameMode records on any branch. |
| Difficulty | `GameMode.difficulty`, per mode | Not set, because there are no modes |
| Mode order in player setup | The `Order` component on each GameMode | n/a |
| Permadeath | `death.permadeath` ([death](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/death.html)) | `false`. See [Endings, death and permadeath](endings-and-death.md). |
| Visual Novel Mode default | `otherSettings.visualNovelModeByDefault` ([otherSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/otherSettings.html)) | `true`. This is a display mode; see [What players control](player-settings.md). |

We found no world setting for a default difficulty, solo or multiplayer, player limits, turn timers or New Game+. They are not in the blank world, the OpenAPI description or the agent guide. The validator also treats them as unknown. `otherSettings.maxPlayers`, `otherSettings.newGamePlus`, `otherSettings.defaultDifficulty` and a top-level `difficulty` each validated at both stages on all three branches, but each one came back with this warning:

```
game-state.schema.unknown-field
Unknown field 'maxPlayers' is not defined by the current GameState schema and may have no effect.
```

## Game modes

The agent guide describes game modes as presets players can choose when starting a game. The `name` and `description` explain the choice to players. The optional `difficulty` sets the difficulty when the mode is selected. `instructions` guide story generation while the mode is active, `npcIntentInstructions` guides NPC behavior planning, and `askTheNarratorPrompt` guides the narrator's answers.

| Field | Type | Required | Draft limit | Publish limit |
| --- | --- | --- | --- | --- |
| `Name.name` | string | yes | 180 | 120 |
| `Description.text` | string | yes | 750 | 500 |
| `instructions` | string | yes | 7,500 | 5,000 |
| `difficulty` | string | no | any string | any string |
| `npcIntentInstructions` | string | no | 7,500 | 5,000 |
| `askTheNarratorPrompt` | string | no | 1,500 | 1,000 |
| All modes together | | | 150,000 | 100,000 |

Required fields come from the validator's answer for an empty GameMode ("Expecting string at ... GameMode.0.0.name but instead got: undefined", code [`game-state.schema.invalid-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-schema-invalid-value)). We found the limits by sending lengths on each side of every limit. Each draft limit is one and a half times the publish limit, so a draft can save text that won't publish. Write to the publish limits.

The total for all modes counts more than your text. Ten modes with 5,000 characters each of `instructions` and `npcIntentInstructions` failed at publish with "Game modes config exceeds the 100,000 character limit by 1,122 characters" (code `game-state.limit.game-modes`). Nine such modes passed. The per-field codes are `game-state.limit.game-mode-name`, `-description`, `-instructions`, `-npc-intent-instructions` and `-ask-the-narrator-prompt`, each naming the mode, for example `Game mode "Standard" instructions exceeds the 5,000 character limit by 1 character`.

The field survey found 16 GameMode records in the two surveyed worlds, the same on every branch. All 16 use all six fields, and every value is a string. Their `difficulty` values are `medium` (8), `hard` (3), `very easy` (2), `very hard` (2) and `easy` (1).

**How modes appear to players.** According to the notes, worlds without custom modes skip the mode step when a game starts ([Alpha, June 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1511483356800487544); [Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219)). Player setup lists modes in the order you set in Studio ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). The alpha note adds that previously published worlds must be republished to use the new ordering ([Alpha, September 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1552452221453737997)). Through the API, order comes from each record's `Order` component. The agent guide's [`PATCH /worlds/{shortId}/order`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-patch-worlds-shortid-order) reorders a list by component name. We have not called it, because this wiki only validates.

**Renaming.** Renaming a game mode in Studio once left an error that blocked publishing. That was fixed on [Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936). The alpha note calls it a key/name mismatch ([Alpha, November 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1568712418807382127)).

### Example

Two modes, Story and Standard, built on the [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html) with its own `mode0001` replaced:

```json
{
  "mode0001": {
    "id": "mode0001",
    "components": {
      "GameMode": {
        "difficulty": "easy",
        "instructions": "Favor conversation, exploration and quiet scenes. Let danger build slowly and give clear warnings before a fight.",
        "npcIntentInstructions": "Hostile NPCs threaten, bargain or retreat before they attack. Only one enemy acts aggressively per turn.",
        "askTheNarratorPrompt": "Answer in one short paragraph. Do not reveal secrets the player has not discovered."
      },
      "Name": { "name": "Story" },
      "Description": { "text": "Gentler fights and more time to talk. For players who are here for the characters." },
      "Template": {},
      "Order": { "order": 0 }
    }
  },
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
}
```

This validated at the draft and publish stages on prod, beta and alpha with 0 errors and 0 warnings on December 23, 2026. Validation shows the records are well formed. It does not show how the narrator plays each mode. `easy` and `medium` are spellings that real worlds store (see the next section).

**Where the name and description live.** A mode's name sits in `Name.name` and its description in `Description.text` on the same entity. Production has used this layout since December 22, 2026 (compatibility revision 24, [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) and beta since December 21. Alpha moved first. On prod a mode with both still inside `GameMode` fails with "GameMode requires Name." and "GameMode requires Description." ([`game-state.entity.invariant`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-entity-invariant)). On beta (revision 30) and alpha (revision 32) the same record validated on December 25, 2026 with only unknown-field warnings, and with no name or description at all it validated without a message, so check names yourself there.

The limits did not change with the move (tested on alpha, December 16): a 121-character `Name.name` failed at publish with `game-state.limit.game-mode-name`, and a 501-character `Description.text` with `game-state.limit.game-mode-description` (`Game mode "Story" description exceeds the 500 character limit by 1 character`). 120 and 500 characters passed, and both overlong values passed at draft.

A GameMode without `"Template": {}` also validated on all three branches in our probe. Keep it anyway, because downloaded worlds carry it on every world definition (see [Building and saving a world through the Creator API](save-a-world.md)).

## Difficulty

What the evidence says:

- A mode's `difficulty` sets the difficulty when a player picks that mode (agent guide). The notes put it as "Narration modes can also set mechanical difficulty" ([Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219)).
- **The validator does not check the value.** `easy`, `medium`, `hard`, `Easy`, `very-easy`, `very_easy`, `veryEasy`, `very-hard`, `normal`, `nightmare`, `custom` and an empty string all validated at both stages on all three branches. A number or `null` fails with `game-state.schema.invalid-value` ("Expecting string at ... difficulty but instead got: 3").
- Studio's Game Modes editor offers five supported difficulty levels plus "Use default (Medium)", which resets a mode to Medium ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)). Beta and production list it as a fix: Studio had let creators save unsupported difficulty values ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). That is Studio's editor; the validator itself still accepted any string in our December 8 probes above.
- **The stored spellings.** The 16 surveyed GameMode records use exactly five values, the same on every branch: `very easy`, `easy`, `medium`, `hard` and `very hard`, lowercase, with a space in the two-word levels (field survey, December 8, 2026). Five matches the alpha note's count. Hyphen, underscore and camelCase spellings such as `very-easy` validate too, but no surveyed world uses them, so use the spaced form. Because the validator accepts anything, a typo saves without complaint.
- None of the notes say which numbers difficulty changes. Damage, XP and check rules are in [How damage and healing are calculated](combat-damage.md), [Levels, XP, abilities and resources](progression.md) and [Skill checks, success tiers and skills](skill-checks.md). A skill check's own difficulty, such as the medium-difficulty fallback check on alpha, is a separate thing from the game's difficulty level.

In a round 6 prod test (December 2026), the setup screen offered Very Easy, Easy, Medium (the default), Hard and Very Hard, and the difficulty could be changed mid-game under Settings, Gameplay, Story Rules (marked as affecting all players). The test did not show what the change does to numbers.

Players can change difficulty and game mode after the game has started. They ask the Assistant or in-game Studio, and the change can be undone ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). On alpha, the note says game owners can change difficulty, game mode, timers and player limits this way during an active game ([Alpha, September 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1544874259526983750)).

Rated turns record the mode and the difficulty. The `context` of each item from [`GET /feedback`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-feedback) covers "turn, gameMode, difficulty, room, models, story start, and the player's settings" (OpenAPI, all branches). Check it when a report could depend on the mode.

## Mode text overrides your world-wide rules

The agent guide says a mode's text guides the AI while the mode is active. In one of our test worlds, that text won over a world-wide rule. NPCs kept ignoring a cap on attacks. The cause was the game modes' `npcIntentInstructions`, which told every hostile NPC to attack on its turn. The fix had to go into the mode text, not the world-wide instructions. When NPCs or the narrator ignore a world-wide rule, read every mode's text first. More on where each instruction applies is in [Narrator instructions and NPC intents](narrator-and-intents.md).

## What players and hosts choose

These choices are made when a game starts or in a room's settings. Your world file can't set them. Everything here comes from the patch notes. **We do not test multiplayer, so the multiplayer items are untested.**

- **Solo is the default.** New world plays default to singleplayer ([Beta, April 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1498134128640524479); [Alpha, May 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1499876649490190487)).
- **Private and public servers.** In a private server you play solo or invite friends, and your account pays the usage. Public servers need no usage ([Beta, June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971)). In an official public room, the first player in picks the story start, difficulty and game mode for everyone ([Beta, August 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1537518092090089503)). *Untested.*
- **Player limit and turn timer.** Room owners set the maximum number of players and the turn timers ([Beta, June 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1515051687105007646)). New Voyage games use a 90-second turn timer by default, and players can pick another value or turn it off ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)). On alpha, the player limit counts companions and pending joins ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)). *Untested.*
- **Live and async games.** In async games, players can queue actions while the DM is offline ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). Live-paced games still wait for the DM ([Alpha, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1551727226649583727)). *Untested.*
- **Voyage mode and Creative mode.** Creative mode is not offered in public rooms, and new DM-hosted games start in Voyage mode ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)). In Voyage mode, AI-given items, stats and rewards stay within the world's scale (see [Items: definitions, settings, shops and rewards](items.md)). Creative mode has an Undo button for players who are allowed to undo ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)).
- **Scripts in multiplayer.** Scripts can tell which player typed each action ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). *Untested.*

## New Game+

The only mention in the sources is an alpha note: "Combat XP no longer uses the New Game+ multiplier" ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). No world setting, record field or API field for New Game+ exists on any branch, and `newGamePlus` comes back as an unknown field. We don't know how a player starts New Game+ or what else the multiplier touches. See [Levels, XP, abilities and resources](progression.md) for the XP side.

## Branch differences

- In our December 8 probes the GameMode fields, the agent guide text and every validator answer on this page were the same on prod, beta and alpha. All 60 probe cases and the example gave the same results on every branch. For the 55 GameMode cases, the messages matched word for word too.
- A mode's name and description moved to `Name.name` and `Description.text` on alpha on December 16, 2026 (UTC), on beta on December 21 and on production on December 22. See [the example](#example) above.
- The five Studio difficulty levels with a Medium default, the player limit counting companions, and the New Game+ XP change are announced for alpha only so far.

## Summary

- A world's play modes are `GameMode` records. The blank world has none, and a world with none skips the mode step.
- `Name.name`, `Description.text` and `instructions` are required. `difficulty`, `npcIntentInstructions` and `askTheNarratorPrompt` are optional.
- Publish limits: name 120, description 500, instructions 5,000, NPC intents 5,000, Ask the Narrator 1,000, all modes 100,000 characters. Drafts allow one and a half times as much.
- The validator accepts any string as `difficulty`. Real worlds store `very easy`, `easy`, `medium`, `hard` or `very hard`.
- Mode text can override world-wide rules. Check it first when NPCs or the narrator ignore a rule.
- Solo or multiplayer, public or private, player limits, turn timers and Creative mode belong to players and hosts. The multiplayer details are untested here.

**Read more:** [GameMode record](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/GameMode.html), [Narrator instructions and NPC intents](narrator-and-intents.md), [Character creation](character-creation.md), [Levels, XP, abilities and resources](progression.md), [How damage and healing are calculated](combat-damage.md), [Endings, death and permadeath](endings-and-death.md), [What players control](player-settings.md), [Limits](limits.md).
