# Trigger effect `quest-next-step-clear` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-next-step-clear

- <a id="f-effects-quest-next-step-clear-questId"></a>`questId`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-next-step-clear", "questId": "ques0001"}
```

### What it is

A trigger effect that clears a quest's current Next Step, the line players see above the action box. A creator uses it when a step is done and nothing replaces it yet. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition` or `QuestTrigger`. `questId` is a `Quest` id. A quest also stores its step in `nextStep`. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): after a clear, the line fell back to the open objective's text, and a party step shown at the time disappeared too. [tested prod v38 2026-12-09] [retest due]

Not tested yet: clearing a step set by a narrative event. [not yet tested]

### Pitfalls

- For a Next Step not tied to any quest, use `party-next-step-clear`, which needs no quest id. [tested prod v38 2026-12-09] [retest due]
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-18]

### Branch notes

Same shape on prod, beta and alpha. Players see the current objective above the action box as "Next Step" since beta 2026-06-29. [validator 2026-06-29]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs"; patch note beta Jun 29, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 6.
