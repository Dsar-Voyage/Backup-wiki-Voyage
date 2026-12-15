# Trigger effect `quest-plan` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-plan

- <a id="f-effects-quest-plan-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-quest-plan-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-plan", "operator": "set", "value": "ques0001"}
```

### What it is

A trigger effect that sets a quest to `planned`: reserved, not shown to the player, not in the journal. A creator uses it to hold a quest back until a later trigger offers or accepts it. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`, of a `QuestTrigger`, or in a `Quest`'s `onCompleteEffects`. `value` is a Quest id. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026), on a hidden quest: the quest became `planned` and the player saw nothing; planned quests are not in the journal. `quest-plan` on a quest that was already accepted changed nothing. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A Quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-15]
- Planned does not mean offered; use `quest-init` to put it on offer. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. The patch notes pair `quest-plan` with reserved questlines (alpha 2026-09-10); the `planned` status is also a legal starting status. [patch note, untested]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026: status and visibility; no effect on an accepted quest.
- Patch note alpha Sep 10, 2026.
