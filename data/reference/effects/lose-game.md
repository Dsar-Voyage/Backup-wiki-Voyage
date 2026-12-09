---
id: effect/lose-game
kind: effect
title: "lose-game"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# lose-game

## What it is

Ends the game from a trigger as a loss. Use it for a defeat condition such as the player's health reaching zero or a failed deadline.

## Where it lives

A trigger effect, valid in `TriggerDefinition.effects`, `QuestTrigger` effects and a quest's `onCompleteEffects`. The closing text comes from the `lose` instructions in `initialGameState.endGame`. Siblings: `win-game` and `end-game`.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"lose-game"` |
| `endScope` | enum | no | `game`, `players` |
| `othersOutcome` | enum | no | `won`, `lost`, `ended` |

Other values fail with `game-state.schema.invalid-value`.

```json
{ "type": "lose-game" }
```

Validated bare on prod, beta and alpha (probe 2026-12-08). Example trigger from the wiki article: condition `player-resource` on `health` with `lessThanOrEqual` 0, effect `{ "type": "lose-game" }`; it validated at the draft and publish stages on all three branches. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Tested on a private production test world (engine v38), Dec 8-9, 2026: `lose-game` used the `lose` instruction text, whose requested closing sentence became the last line of the final story. The game then showed a "You Lost" banner with "Click to play again" and a Play Again button; the Abilities, Skills and Items buttons disappeared. After any ending the send button was disabled.
- Permadeath is a separate route (a player at 0 health with `permadeath` true ends with the `lose` instructions too); see the endings system doc.
- Not tested yet: `endScope` and `othersOutcome` (multiplayer, not tested by this wiki).

- Tested (v38, prod, round 6, Dec 9, 2026): from a `QuestTrigger` with only an action keyword condition: "You Lost / You lost this round. Click to play again!", Play Again; the last line was the `lose` text's closing sentence; the State Editor named the quest trigger under End Game State.

## Pitfalls

- **A health check:** no condition reads the party's health as a whole (`player-health` and `party-size` are rejected). Use `player-resource` on the `health` resource.
- **Wrong enum value:** `game-state.schema.invalid-value`.

## Branch notes

Same on prod, beta and alpha. Announced with End of Game Rules on alpha July 15 and beta July 20, 2026.

## Related

- [`end-game`](end-game.md)
- [Endings, death and permadeath](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)
- [`player-resource` condition](../conditions/player-resource.md)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probe of a lose-at-zero-health trigger, starter world, draft and publish, prod, beta, alpha, Dec 8, 2026 (the “Endings, death and permadeath” article).
- Patch notes: alpha July 15 and beta July 20, 2026.
- Live test: private production test world, engine v38, Dec 8-9, 2026 (banner "You Lost", `lose` text, disabled send button).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 14.
