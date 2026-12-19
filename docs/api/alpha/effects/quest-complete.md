# Trigger effect `quest-complete` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-19 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-complete

- <a id="f-effects-quest-complete-questId"></a>`questId`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-complete", "questId": "ques0001"}
```

### What it is

A trigger effect that completes a quest. A creator uses it to close a quest when an event or a flag shows its goal was reached, independent of the quest's own `completionCondition`. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition` or `QuestTrigger`. `questId` is a `Quest` id. The quest's `onCompleteEffects` run when it completes (follow-up quests, events, rewards, an ending). [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026): [tested prod v38 2026-12-09] [retest due]

- On an accepted quest, it completed the quest, gave XP (357 for one quest) and showed a "Quest Completed" card. [tested prod v38 2026-12-09] [retest due]
- On a quest that was only on offer (`available`), the trigger fired but the quest stayed `available` and its offer card came back. After the player accepted it, the same trigger completed it. So a quest must be accepted first. [tested prod v38 2026-12-09] [retest due]
- In the same test, completing both authored quests of an arc left the arc `active`; the effect does not end an arc. [tested prod v38 2026-12-09] [retest due]
- the field notes' patterns use one `quest-complete` per closer trigger for events with several endings. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Completing an `available` quest does nothing, and the offer card reappears. Run `quest-accept` first, or let the player accept. [tested prod v38 2026-12-09] [retest due]
- No effect fails, abandons, expires or rejects a quest: `quest-fail`, `quest-abandon`, `quest-expire` and `quest-reject` are not in the validator's lists. [validator 2026-12-19]
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-19]

### Branch notes

Same shape on prod, beta and alpha. Completion rewards: the quest's `onCompleteEffects` can hold a `win-game` effect to end the game (validated draft and publish, all branches, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 9, 2026 (round 3): `quest-complete` on an offered quest did nothing until accepted; XP 357; arc stayed active.
- Field notes.
