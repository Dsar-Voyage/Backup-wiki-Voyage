# Trigger effect `quest-objective-reveal` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-objective-reveal

- <a id="f-effects-quest-objective-reveal-questId"></a>`questId`: string, required [validator]
- <a id="f-effects-quest-objective-reveal-objectiveId"></a>`objectiveId`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-objective-reveal", "questId": "ques0001", "objectiveId": "obj1"}
```

### What it is

A trigger effect that reveals a hidden objective of a quest (objective statuses are `hidden`, `active` and `completed`). A creator uses it to unfold a quest step by step. [official]

### Where it lives

An entry in the `effects` list of a `QuestTrigger` (surveyed worlds: 48 uses there) or a `TriggerDefinition`. `questId` is a `Quest` id, `objectiveId` an `Objective` id from that quest's `objectives`. [survey]

### Shape

```json
{ "type": "quest-objective-reveal", "questId": "ques0001", "objectiveId": "obj00001" }
```

Validated at the draft stage on prod, beta and alpha (2026-12-08). The probe example with a made-up `obj1` drew the warning `game-state.invariant.invalid-reference`: `triggerDefinitions.trig0001 references missing objectives in the selected quest "obj1".` Real ids validated clean in the same family of checks (see `quest-objective-complete`); this effect itself was not part of the wiki's full chain. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): a card "Quest Update: New objective ..." appeared; the journal then listed only the revealed objective (hidden ones are not listed), and the Next Step line switched to it. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- The objective must be listed in the quest's `objectives` map as `{ "<objectiveId>": true }`. [tested prod v38 2026-12-09] [retest due]
- A missing id is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-17]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-17]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026 (including the warning).
- Wiki "Quests and story arcs": field survey (48 uses in quest triggers).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 3.
