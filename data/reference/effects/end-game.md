---
id: effect/end-game
kind: effect
title: "end-game"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# end-game

## What it is

Ends the game from a trigger with a neutral ending. The narrator closes the story, a banner appears and play stops. Use it when the ending is neither a win nor a loss.

## Where it lives

A trigger effect, valid in `TriggerDefinition.effects`, in `QuestTrigger` effects and in a quest's or event's `onCompleteEffects`. The closing text comes from `initialGameState.endGame` instructions (the `end` text). Its siblings are `win-game` and `lose-game`; there is no `game-over` effect.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"end-game"` |
| `endScope` | enum | no | `game`, `players` |
| `othersOutcome` | enum | no | `won`, `lost`, `ended` |

Any other value for `endScope` or `othersOutcome` fails with `game-state.schema.invalid-value`.

```json
{ "type": "end-game" }
```

Bare `end-game` validates by itself on prod, beta and alpha (draft and publish for the ending triggers in the wiki article, 2026-12-08). Each value of both optional fields validated, including `endScope: players` with `othersOutcome: ended` and `endScope: game` with `ended`. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Tested on a private production test world (engine v38), Dec 8-9, 2026: the turn finished, the story closed with the `end` instruction's closing sentence as its last line, a banner "The Game Is Over" with "Click to play again" and a Play Again button showed, and the Abilities, Skills and Items buttons disappeared.
- The text box still took typing, but the send button was disabled and Enter did nothing, so play is over in practice.
- With the `end` instructions empty (`""`) the ending still came, closed by a short narrator paragraph. You get no say over the last lines that way.
- The patch note says the final story text appears, input is locked and Play Again starts a fresh room.
- Not tested yet: `endScope` and `othersOutcome` in play (multiplayer; this library does not test multiplayer), what `endScope` defaults to, and which players `players` covers.

## Pitfalls

- **Empty `end` text** still ends the game but gives a generic closing paragraph. Write the instruction.
- **Wrong enum value:** `game-state.schema.invalid-value`. Use only the listed values.
- **Not `game-over`.** That type is unknown to the validator.

## Branch notes

Same shape and results on prod, beta and alpha. The effect was announced with Studio's End of Game Rules on alpha July 15 (2.22.1) and beta July 20 (2.22.5), 2026. The stored prod notes start in August, but prod's validator accepts it and live play on prod worked.

## Related

- [`win-game`](win-game.md) and [`lose-game`](lose-game.md)
- [Endings, death and permadeath](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)
- [Quests and story arcs](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html) (`onCompleteEffects`)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes with ending triggers, a `QuestTrigger` and an `onCompleteEffects` ending, bad `endScope` and `othersOutcome` values: starter world, draft and publish, prod, beta, alpha, Dec 8, 2026 (the “Endings, death and permadeath” article).
- Patch notes: alpha July 15 and beta July 20, 2026, End of Game Rules.
- Live test: private production test world, engine v38, Dec 8-9, 2026 and round 2 Dec 9: each ending effect used its own `endGame` instruction; banner and disabled send button; empty `end` text still ended the game.
