---
id: component/QuestTrigger
kind: component
title: "QuestTrigger"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-26
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# QuestTrigger

## What it is

A quest trigger is a rule that moves a quest forward: conditions on one side, effects such as `quest-progress` or `quest-objective-complete` on the other. It has the same condition and effect lists as a [`TriggerDefinition` record](trigger-definition.md) but is meant for quest steps. The server may regenerate quest-progress triggers on its own.

## Where it lives

- Entity with a `QuestTrigger` component plus `Template` (world definition). 505 surveyed. Same on all branches.
- Its effects point at quests by `questId` and objectives by `objectiveId`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| [Name](name.md)`.name` | string | yes | In its own component, on all three branches. |
| `QuestTrigger.conditions` | array | yes | Same condition shapes as `TriggerDefinition` (`story` and `action` take `query`; `quest-status` takes `questId`). Survey: 514 conditions, 419 with `query`. |
| `QuestTrigger.effects` | array | yes | Survey effect mix: `quest-progress` 418, `quest-init` 62, `quest-objective-reveal` 48, `quest-objective-complete` 25. Effect list is the `TriggerDefinition` list. |
| `QuestTrigger.recurring` | boolean | validated without it, present on all 505 | |

To finish an objective, add `{ "type": "quest-objective-complete", "questId": "...", "objectiveId": "..." }` to `effects` (see [`quest-objective-complete` effect](../effects/quest-objective-complete.md)).

The validator's condition list for quest triggers is cut off in its answer, so not every accepted condition is known.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-26):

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

## How it works in play

The layout itself is not tested in play: all play below is from v38, where these were flat fields.

Tested as a record once (round 6, below). The effects it carries (`quest-accept`, `quest-init`, `quest-plan`, `quest-complete`) were tested through `TriggerDefinition` on a private prod world (v38, Dec 8-9, 2026); see [`Quest` record](quest.md). Test next: a quest trigger with `quest-objective-complete` firing on a `story` condition, and whether a server-regenerated trigger duplicates it.

- Tested (v38, prod, round 6, Dec 9, 2026): a `QuestTrigger` whose only condition was an action keyword fired `lose-game` and ended the game the same turn ("You Lost" banner, the `lose` text's closing sentence as the last line); the State Editor named the quest trigger under the party's End Game State. A second quest trigger (QT-FIRE, gated on `quest-status` accepted) did not fire because its quest was already completed, which settles nothing.

## Pitfalls

- **Prod is stricter than beta and alpha.** On prod (revision 24) a quest trigger without its name component, or in the old layout, fails: `game-state.entity.invariant`, "QuestTrigger requires Name.". On beta (revision 30) and alpha (revision 32) both validate, the old field with only an unknown-field warning, so a name can be lost without an error.
- Missing `Template` fails as an unowned entity.
- A missing `questId` or `objectiveId` is a warning (`invalid-reference`).
- Compare the quest triggers you wrote with the saved ones after every save: the server can rewrite quest-progress triggers (a new quest gets generated `questTriggers`; field notes note, v36/v37).
- Saving from an older layout once stored quest triggers empty.

## Branch notes

- Layout: all three branches use this layout: prod at compatibility revision 24, beta at 30, alpha at 32 (checked 2026-12-26).
- Conditions and effects: same on all branches.

## Related

[`Quest` record](quest.md), [`Objective` record](objective.md), [`TriggerDefinition` record](trigger-definition.md), [`quest-progress` effect](../effects/quest-progress.md), [`quest-status` condition](../conditions/quest-status.md), [Quests and story arcs](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html), [Saving and publishing safely through the API](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/safe-saves.html)

## Evidence

- Validator: empty QuestTrigger, condition and effect lists, Dec 8, 2026; survey 505 records.
- Wiki quests-and-arcs; field notes (server rewrites).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 14: lose-game from a QuestTrigger.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC (component list per record type).
