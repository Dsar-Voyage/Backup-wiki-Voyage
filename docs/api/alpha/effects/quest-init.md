# Trigger effect `quest-init` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-init

- <a id="f-effects-quest-init-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-quest-init-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-init", "operator": "set", "value": "ques0001"}
```

### What it is

A trigger effect that makes a quest `available`: the player gets a "New Quest" card with Reject and Accept. A creator uses it to offer a quest at a story moment. [validator 2026-12-18]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`, of a `QuestTrigger`, or in a `Quest`'s `onCompleteEffects`. `value` is a Quest id. In surveyed real worlds, quest triggers used it 62 times. [survey]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026), on a hidden quest: a "New Quest" card with Reject and Accept appeared, and the quest sat under Available in the journal. A quest the story start listed in `startingQuests` was also offered at the opening, even though its own `status` was `hidden`; the story start wins. [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): in a quest's `onCompleteEffects`, `quest-init` offered the next quest when the first completed. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A Quest id that does not exist is only a warning (`game-state.invariant.invalid-reference`). [validator 2026-12-18]
- The player's wording can accept an open offer on its own (see `quest-accept`); an offer made here may be accepted by an action such as "I offer to help". [tested prod v38 2026-12-09] [retest due]
- A world may only start a quest as `hidden`, `planned`, `available` or `accepted`. Any other starting `status` fails with `game-state.invariant.invalid-quest-starting-status`. [validator 2026-12-18]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-18]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs": survey of 2 real worlds per branch (62 uses in quest triggers); status table.
- Live play, private production test world, engine v38, Dec 8-9 and Dec 9, 2026 (rounds 1-2).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 9.
