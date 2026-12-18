# Trigger effect `quest-objective-complete` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-objective-complete

- <a id="f-effects-quest-objective-complete-questId"></a>`questId`: string, required [validator]
- <a id="f-effects-quest-objective-complete-objectiveId"></a>`objectiveId`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-objective-complete", "questId": "ques0001", "objectiveId": "obj1"}
```

### What it is

A trigger effect that marks one objective of a quest as `completed`. A creator uses it in a quest trigger when the story shows a step was done. [official]

### Where it lives

An entry in the `effects` list of a `QuestTrigger` (surveyed worlds: 25 uses there) or a `TriggerDefinition`. `questId` is a `Quest` id, `objectiveId` an `Objective` id listed in that quest's `objectives`. [survey]

### Shape

```json
{ "type": "quest-objective-complete", "questId": "ques0001", "objectiveId": "obj00001" }
```

Validated at the draft stage on prod, beta and alpha. The probe example with a made-up `obj1` drew the warning `game-state.invariant.invalid-reference`: `triggerDefinitions.trig0001 references missing objectives in the selected quest "obj1".` With real ids, in the wiki's quest chain, it validated with no errors or warnings at draft and publish on all three (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): on an already-completed quest, a card listed both objectives as completed, including one never revealed. [tested prod v38 2026-12-09] [retest due]

Not tested yet: whether completing every objective completes an open quest by itself. [not yet tested]

### Pitfalls

- The objective must be listed in the quest's `objectives` map as `{ "<objectiveId>": true }`; an array fails validation. [validator 2026-12-17]
- A missing quest or objective id is only a warning (`game-state.invariant.invalid-reference`); the validator does not check the link otherwise. [validator 2026-12-17]
- Objectives have no create operation in the API; a new one goes under any unused key in a full-document upload, and the server returns the real id in `data.entityIds`. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-17]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026 (including the warning).
- Wiki "Quests and story arcs": chain validated (draft and publish, all branches, Dec 8, 2026); field survey (25 uses in 505 quest triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 9.
