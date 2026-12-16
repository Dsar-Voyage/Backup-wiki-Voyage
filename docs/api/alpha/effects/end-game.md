# Trigger effect `end-game` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-16 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## end-game

- <a id="f-effects-end-game-endScope"></a>`endScope`: `game` | `players`, optional [validator]
- <a id="f-effects-end-game-othersOutcome"></a>`othersOutcome`: `won` | `lost` | `ended`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "end-game"}
```

### What it is

Ends the game from a trigger with a neutral ending. The narrator closes the story, a banner appears and play stops. Use it when the ending is neither a win nor a loss. [official]

### Where it lives

A trigger effect, valid in `TriggerDefinition.effects`, in `QuestTrigger` effects and in a quest's or event's `onCompleteEffects`. The closing text comes from `initialGameState.endGame` instructions (the `end` text). Its siblings are `win-game` and `lose-game`; there is no `game-over` effect. [official]

### Shape

Any other value for `endScope` or `othersOutcome` fails with `game-state.schema.invalid-value`. [validator 2026-12-16]

Bare `end-game` validates by itself on prod, beta and alpha (draft and publish for the ending triggers in the wiki article, 2026-12-08). Each value of both optional fields validated, including `endScope: players` with `othersOutcome: ended` and `endScope: game` with `ended`. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Tested on a private production test world (engine v38), Dec 8-9, 2026: the turn finished, the story closed with the `end` instruction's closing sentence as its last line, a banner "The Game Is Over" with "Click to play again" and a Play Again button showed, and the Abilities, Skills and Items buttons disappeared. [tested prod v38 2026-12-09] [retest due]
- The text box still took typing, but the send button was disabled and Enter did nothing, so play is over in practice. [tested prod v38 2026-12-09] [retest due]
- With the `end` instructions empty (`""`) the ending still came, closed by a short narrator paragraph. You get no say over the last lines that way. [tested prod v38 2026-12-09] [retest due]
- The patch note says the final story text appears, input is locked and Play Again starts a fresh room. [patch note, untested]
- Not tested yet: `endScope` and `othersOutcome` in play (multiplayer; this wiki does not test multiplayer), what `endScope` defaults to, and which players `players` covers. [not yet tested]

### Pitfalls

- **Empty `end` text** still ends the game but gives a generic closing paragraph. Write the instruction. [tested prod v38 2026-12-09] [retest due]
- **Wrong enum value:** `game-state.schema.invalid-value`. Use only the listed values. [validator 2026-12-16]
- **Not `game-over`.** That type is unknown to the validator. [validator 2026-12-16]

### Branch notes

Same shape and results on prod, beta and alpha. The effect was announced with Studio's End of Game Rules on alpha July 15 (2.22.1) and beta July 20 (2.22.5), 2026. The stored prod notes start in August, but prod's validator accepts it and live play on prod worked. [tested prod]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes with ending triggers, a `QuestTrigger` and an `onCompleteEffects` ending, bad `endScope` and `othersOutcome` values: starter world, draft and publish, prod, beta, alpha, Dec 8, 2026 (the “Endings, death and permadeath” article).
- Patch notes: alpha July 15 and beta July 20, 2026, End of Game Rules.
- Live test: private production test world, engine v38, Dec 8-9, 2026 and round 2 Dec 9: each ending effect used its own `endGame` instruction; banner and disabled send button; empty `end` text still ended the game.
