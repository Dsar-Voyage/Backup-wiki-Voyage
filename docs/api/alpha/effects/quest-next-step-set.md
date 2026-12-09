# Trigger effect `quest-next-step-set` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-next-step-set

- <a id="f-effects-quest-next-step-set-questId"></a>`questId`: string, required [validator]
- <a id="f-effects-quest-next-step-set-text"></a>`text`: string, required [validator]
- <a id="f-effects-quest-next-step-set-source"></a>`source`: `objective` | `narrative-event`, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-next-step-set", "questId": "ques0001", "text": "Find the harbor master.", "source": "objective"}
```

### What it is

A trigger effect that sets a quest's Next Step, the line players see above the action box. A creator uses it to point the player at the next goal, for example after an objective or when a narrative event starts. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition` or `QuestTrigger`. `questId` is a `Quest` id. The quest's own `nextStep` field has the same `text` and `source`. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). In the wiki's quest chain (with `source: "objective"`) and narrative-event chain (with `source: "narrative-event"`) it validated with no errors or warnings at draft and publish on all three. [validator 2026-12-08]

### How it works in play

Not tested yet. Test: fire the effect on an accepted quest and check the Next Step line; check that a later `quest-objective-complete` or `quest-next-step-clear` replaces it; compare the two `source` values. [not yet tested]

### Pitfalls

- The probe lists `source` as required (not tested without it). Use `objective` for steps from a quest objective, `narrative-event` for steps owned by an event. [not yet tested]
- A quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-08]
- Without a quest, use `party-next-step-set`. [not yet tested]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-08]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026 (required fields and enum).
- Wiki "Quests and story arcs" and "Narrative events": chains validated, draft and publish, all branches, Dec 8, 2026.
- Patch note beta Jun 29, 2026 ("Next Step").
- Live play: none.
