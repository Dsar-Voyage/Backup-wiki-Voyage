# Trigger effect `quest-progress` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-progress

- <a id="f-effects-quest-progress-questId"></a>`questId`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-progress", "questId": "ques0001"}
```

### What it is

A trigger effect that advances a quest, named only by its quest id. It is the most common effect in surveyed quest triggers. What exactly it advances (objective, step, or status) is not written down in any source we have. [survey]

### Where it lives

An entry in the `effects` list of a `QuestTrigger` (418 uses in the surveyed worlds) or a `TriggerDefinition`. `questId` is a `Quest` id. The server may regenerate quest-progress triggers itself. [survey]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): one `quest-progress` on an accepted quest completed its main objective and the whole quest ("Quest Completed"), though the story said the task was not done. A second call showed the objective card again, plus a Major Event (154 XP) and relationship +15. `onCompleteEffects` then ran. [tested prod v38 2026-12-09] [retest due]

Not tested yet: a quest with two required objectives (does one call finish only one?). [not yet tested]

### Pitfalls

- The server may regenerate quest-progress triggers on save. When you check a save, compare the triggers you authored, not every quest trigger in the world. [tested prod v38 2026-12-09] [retest due]
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-23]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-23]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs" field survey of 2 real worlds per branch (418 uses in 505 quest triggers); wiki "Saving and publishing safely" (regenerated triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 7.
