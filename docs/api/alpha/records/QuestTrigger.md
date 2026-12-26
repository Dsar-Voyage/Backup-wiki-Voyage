# Record `QuestTrigger` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## QuestTrigger

### What it is

A quest trigger is a rule that moves a quest forward: conditions on one side, effects such as `quest-progress` or `quest-objective-complete` on the other. It has the same condition and effect lists as a `TriggerDefinition` record but is meant for quest steps. The server may regenerate quest-progress triggers on its own. [official]

### Where it lives

- Entity with a `QuestTrigger` component plus `Template` (world definition). 505 surveyed. Same on all branches. [survey]
- Its effects point at quests by `questId` and objectives by `objectiveId`. [official]
### Fields

- <a id="f-record-QuestTrigger-conditions"></a>`conditions` (array; required [validator]; seen in 497 surveyed records [survey])
- <a id="f-record-QuestTrigger-effects"></a>`effects` (array; required [validator]; seen in 497 surveyed records [survey])
- <a id="f-record-QuestTrigger-recurring"></a>`recurring` (boolean; optional; seen in 497 surveyed records [survey])
- Required companion components: QuestTrigger requires Name. [validator]

### Shape

To finish an objective, add `{ "type": "quest-objective-complete", "questId": "...", "objectiveId": "..." }` to `effects` (see `quest-objective-complete` effect). [validator 2026-12-26]

The validator's condition list for quest triggers is cut off in its answer, so not every accepted condition is known. [validator 2026-12-26]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-26): [validator 2026-12-26]

```json
"qtrg0001": {
  "id": "qtrg0001",
  "components": {
    "QuestTrigger": {
      "recurring": false,
      "conditions": [
        { "type": "quest-status", "questId": "ques0001", "operator": "equals", "value": "accepted" },
        { "type": "story", "query": "The player buys new nets at the market." }
      ],
      "effects": [
        { "type": "quest-next-step-set", "questId": "ques0001", "text": "Take the nets to Mara Venn.", "source": "objective" }
      ]
    },
    "Name": { "name": "Nets bought" },
    "Template": {}
  }
}
```

### How it works in play

The layout itself is not tested in play: all play below is from v38, where these were flat fields. [tested prod v38 2026-12-09] [retest due]

Tested as a record once (round 6, below). The effects it carries (`quest-accept`, `quest-init`, `quest-plan`, `quest-complete`) were tested through `TriggerDefinition` on a private prod world (v38, Dec 8-9, 2026); see `Quest` record. Test next: a quest trigger with `quest-objective-complete` firing on a `story` condition, and whether a server-regenerated trigger duplicates it. [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): a `QuestTrigger` whose only condition was an action keyword fired `lose-game` and ended the game the same turn ("You Lost" banner, the `lose` text's closing sentence as the last line); the State Editor named the quest trigger under the party's End Game State. A second quest trigger (QT-FIRE, gated on `quest-status` accepted) did not fire because its quest was already completed, which settles nothing. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- **Prod is stricter than beta and alpha.** On prod (revision 24) a quest trigger without its name component, or in the old layout, fails: `game-state.entity.invariant`, "QuestTrigger requires Name.". On beta (revision 30) and alpha (revision 32) both validate, the old field with only an unknown-field warning, so a name can be lost without an error. [validator 2026-12-26]
- Missing `Template` fails as an unowned entity. [validator 2026-12-26]
- A missing `questId` or `objectiveId` is a warning (`invalid-reference`). [validator 2026-12-26]
- Compare the quest triggers you wrote with the saved ones after every save: the server can rewrite quest-progress triggers (a new quest gets generated `questTriggers`; field notes note, v36/v37). [tested prod v38 2026-12-09] [retest due]
- Saving from an older layout once stored quest triggers empty. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Layout: all three branches use this layout: prod at compatibility revision 24, beta at 30, alpha at 32 (checked 2026-12-26). [validator 2026-12-26]
- Conditions and effects: same on all branches. [validator 2026-12-26]

Evidence:
- Validator: empty QuestTrigger, condition and effect lists, Dec 8, 2026; survey 505 records.
- Wiki quests-and-arcs; field notes (server rewrites).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 14: lose-game from a QuestTrigger.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC (component list per record type).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-25). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
