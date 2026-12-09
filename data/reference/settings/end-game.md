---
id: setting/endGame
kind: setting
title: "endGame"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# endGame

## What it is

`endGame` holds the instructions the narrator follows for the last story text when a game ends. There is one block per outcome: `win`, `lose` and `end` (neutral). The trigger effects `win-game`, `lose-game` and `end-game` pick which block is used.

## Where it lives

`initialGameState.endGame`, a top-level world setting. It is read when an ending effect fires (in a `TriggerDefinition`, a `QuestTrigger` or a quest's `onCompleteEffects`) and, in a permadeath game, when the party dies (see [`death` setting](death.md)).

## Shape

`endGame` is an object with exactly three required keys. Each value is an object with two required fields.

| Key | `endCondition` (must equal the key) | `instructions` default |
| --- | --- | --- |
| `win` | `"win"` | Narrate a satisfying victory that celebrates what the party accomplished and resolves the major stakes. |
| `lose` | `"lose"` | Narrate a meaningful failure with clear consequences and a sense of closure. |
| `end` | `"end"` | Narrate a neutral ending that gracefully closes the adventure. |

Validator answers (prod, beta and alpha, draft and publish, 2026-12-08):

| Sent | Result |
| --- | --- |
| All three objects with your own text | Valid |
| All three with `instructions: ""` | Valid |
| `lose` missing | Error `game-state.schema.invalid-value`: `Expecting { endCondition: "lose", instructions: string } at 0.endGame.lose` |
| `win` with `endCondition: "lose"` | Error `game-state.schema.invalid-value`: `Expecting "win" at 0.endGame.win.endCondition` |
| `endGame` missing | Error `game-state.schema.invalid-value` |

Both surveyed worlds per branch carry all three blocks. No length limit for `instructions` appears in any source.

```json
"endGame": {
  "win":  { "endCondition": "win",  "instructions": "End on the whole town cheering. Close with the line: The nets are full." },
  "lose": { "endCondition": "lose", "instructions": "End on the harbor lights going out. Close with the line: The tide keeps what it takes." },
  "end":  { "endCondition": "end",  "instructions": "End quietly at dawn. Close with the line: The story rests here." }
}
```

Not validated as written; it follows the shape that validated. The blank-world default validated at draft and publish on all three branches.

## How it works in play

Tested on a private production test world, engine v38, 2026-12-08 to 2026-12-09.

- `win-game`, `lose-game` and `end-game` each used their own block. Each test text asked for a different closing sentence, and in that round the sentence was the last line of the final story text. Round 6 broke this once (below), so the closing line is likely, not guaranteed.
- Each ending showed a banner with Play Again and left the text box enabled at first. In a later round the send button was disabled after any ending.
- With `end.instructions` empty (`""`), the ending still happened: the narrator closed with a short generic ending paragraph and the same banner followed. An empty text works but gives you no say over the last lines.
- A permadeath death (see [`death` setting](death.md)) ended with a "You Lost" banner and a final line taken from the `lose` instructions.

- Tested (v38, prod, round 6, Dec 9, 2026): a `win-game` in a quest's `onCompleteEffects` ended the game but closed on a generic line ("The adventure reaches its victorious end."), not the `win` text's required sentence. A `lose-game` from a `QuestTrigger` ended on the `lose` sentence.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `win.instructions` of 1,000 to 20,001 characters all validate at draft and publish: no limit found.

Not tested yet: `endScope: "players"` and `othersOutcome` (multiplayer, not tested by policy).

## Pitfalls

- **Dropping a block or changing an `endCondition`.** Each is a `game-state.schema.invalid-value` error (messages above). Keep all three and keep `endCondition` equal to its key.
- **Empty text is accepted** but the narrator then writes a generic closer.
- **There is no `game-over` effect.** The effects are `win-game`, `lose-game`, `end-game`.
- **Expecting the lose block to fire on defeat in non-permadeath worlds.** There, 0 health leads to the knock-out and recovery flow instead; write a trigger with `lose-game` if you want a defeat rule.

## Branch notes

Same defaults, shape and validator answers on prod, beta and alpha (wiki field diff, 2026-12-08). The ending effects came with Studio's "End of Game Rules": Beta July 20 and Alpha July 15 patch notes; the stored prod notes start in August but prod's validator accepts all three effects. Live play is prod v38 only.

## Related

- [Endings, death and permadeath](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)
- [`death` setting](death.md)
- [`win-game` effect](../effects/win-game.md), [`lose-game` effect](../effects/lose-game.md), [`end-game` effect](../effects/end-game.md)
- [`Quest` record](../components/quest.md), [`TriggerDefinition` record](../components/trigger-definition.md)

## Evidence

- Blank-world defaults for `initialGameState.endGame`, prod/beta/alpha, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/endGame.json`).
- `POST /validate` probes, draft and publish, three branches, Dec 8, 2026: missing block, wrong `endCondition`, empty instructions (wiki endings-and-death).
- Field survey, 2 real worlds per branch: all three blocks present.
- Patch notes: Beta July 20, Alpha July 15 (End of Game Rules).
- Live play, private production test world, v38, Dec 8, 2026/09, rounds 1 and 2: each ending effect used its own instruction; empty `end` text still produced a closer; send button disabled after an ending.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 11, M2 step 14, probe P06.
