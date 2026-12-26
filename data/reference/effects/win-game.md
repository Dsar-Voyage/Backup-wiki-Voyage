---
id: effect/win-game
kind: effect
title: "win-game"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# win-game

## What it is

A trigger effect that ends the game as a win. A creator uses it when a quest or event completes the story, and writes the closing text in the world's `endGame` win instruction.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), of a [`QuestTrigger`](../components/quest-trigger.md), or in a [`Quest`](../components/quest.md)'s `onCompleteEffects`. The sibling effects are [`lose-game`](lose-game.md) and [`end-game`](end-game.md); there is no `game-over` effect. The closing text comes from the `endGame` setting.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"win-game"` |
| `endScope` | enum | no | `game`, `players` |
| `othersOutcome` | enum | no | `won`, `lost`, `ended` |

```json
{ "type": "win-game" }
```

The bare effect validated at the draft stage on prod, beta and alpha. It also validated at draft and publish in all three places that take effects (a TriggerDefinition, a QuestTrigger and a quest's `onCompleteEffects`), and each `endScope` value alone and the combinations `players` + `won`, `players` + `lost`, `players` + `ended` and `game` + `ended` validated on all three (2026-12-08). Any other value for `endScope` or `othersOutcome` fails with `game-state.schema.invalid-value`.

## How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026): `win-game` used the `win` end text; the text asked for a closing sentence, and that sentence was the last line of the final story. The game then showed a "You Won" banner ("Click to play again") and a Play Again button, and the Abilities, Skills and Items buttons disappeared. The notes say that when an ending fires, the turn finishes, the final text appears and input locks; Play Again starts a fresh room.

- Tested (v38, prod, round 6, Dec 9, 2026): `win-game` in a quest's `onCompleteEffects` ended the game when the quest completed ("You Won - You won! Click to play again.", Play Again, greyed-out action box), but the last line was a generic "The adventure reaches its victorious end.", not the `win` text's required sentence.

Not tested yet: `endScope` and `othersOutcome` (they matter only in multiplayer, which we do not test).

## Pitfalls

- If the end text is empty (`""`), the ending still comes with a short generic closing paragraph and the same banner, but you lose control of the last lines.
- Our sources do not say which players `players` covers or what `endScope` defaults to when omitted. The notes say `othersOutcome: ended` gives other players a neutral ending instead of winning.
- A quest-complete trigger is often the right gate; `quests-completed contains <id>` works in place of `quest-status`.

## Branch notes

Same shape on prod, beta and alpha. Studio's "End of Game Rules" introduced the effects (beta 2026-07-20, alpha 2026-07-15); the stored prod notes start in August, after this release, but prod's validator accepts them.

## Related

- [`lose-game`](lose-game.md), [`end-game`](end-game.md), [`quest-complete`](quest-complete.md)
- [``quests-completed` condition`](../conditions/quests-completed.md), [``quest-status` condition`](../conditions/quest-status.md)
- [``endGame` setting`](../settings/end-game.md), [``death` setting`](../settings/death.md)
- [`Endings, death and permadeath`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026; POST /validate probes of four ending triggers, a QuestTrigger and an `onCompleteEffects` ending, draft and publish.
- Live play, private production test world, engine v38, Dec 8-9, 2026: `win-game`, `lose-game` and `end-game` each used their own end instruction; banner and Play Again.
- Patch notes beta Jul 20, 2026, alpha Jul 15, 2026 (End of Game Rules).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 11.
