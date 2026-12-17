# Trigger effect `npc-relationship` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-relationship

- <a id="f-effects-npc-relationship-npc"></a>`npc`: string, required [validator]
- <a id="f-effects-npc-relationship-operator"></a>`operator`: `add` | `subtract` | `multiply` | `divide` | `set`, required [validator]
- <a id="f-effects-npc-relationship-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-relationship", "npc": "npc00001", "operator": "add", "value": 5}
```

### What it is

Changes an NPC's relationship score toward the player from a trigger. Use it for rewards and punishments that the narrator's own updates should not decide. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. `npc` is an NPC record id. Scores run from -100 to 100 and map to the world's relationship stages. Conditions: `npc-relationship` and `npc-relationship-stage`. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. A version with an `npc-in-scene` condition on `anySceneNPC` and this effect on `satisfyingNPCs` also validated (draft and publish, all three branches). One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Live prod v38 test, Dec 8-9, 2026: `set` 150 stored 100 and `set` -150 stored -100, so the score clamps to the range. After the player renamed an NPC, a trigger that targeted it by id still applied `+5`. [tested prod v38 2026-12-09] [retest due]
- Sep 2026 play: the trigger effect and the engine's own update can both land on the same turn; the turn summary listed a relationship line only when the engine's update moved the score, though the log recorded `effect applied: npc-relationship`. [tested 2026-09] [retest due]
- v37 notes: a finished quest gives a fixed +15 relationship with the "Major Event" card, and only a trigger that subtracts afterward changes it. The relationship check needs a named NPC, so one trigger per person. [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): scores are whole numbers, halves round up: `multiply` 1.5 on 33 stored 50 (49.5), `divide` 4 on 50 stored 13 (12.5). After `set` 33, a same-turn reader did not see it. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- **No stage effect.** `npc-relationship-stage` is rejected as an effect on all three branches. To move an NPC to a stage, `set` a score inside that stage's range. [tested prod v38 2026-12-09] [retest due]
- **Do not use the old `relationship` record field;** it fails as `runtime-only-field`. The start value is `initialRelationship`. [validator 2026-12-17]
- **`satisfyingNPCs`** needs a selecting condition (`game-state.invariant.trigger-npc-selector`). [validator 2026-12-17]

### Branch notes

Same on prod, beta and alpha. Announced alpha Jul 13, 2026 (relationship triggers); small gains stop being lost in prod Oct 5 and alpha Sep 27. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Patch notes: alpha Jul 13 (2.21.0), Sep 27, prod Oct 5, 2026.
- Live test: private production test world, engine v38, Dec 8-9, 2026 (clamping at 100 and -100; rename).
- Live play, Sep 2026, and v37 notes in field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 step 11.
