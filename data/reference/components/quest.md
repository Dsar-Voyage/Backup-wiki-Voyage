---
id: component/Quest
kind: component
title: "Quest"
branches: [prod, beta, alpha]
status: recheck
tested: 2026-12-09 prod v38
updated: 2026-12-24
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# Quest

## What it is

A quest is an authored job with a giver, a place, a starting status, optional objectives and a completion rule. The AI can also create quests; authored ones appear in the journal and can be started, advanced and completed by triggers.

## Where it lives

- Entity with a `Quest` component plus `Template` (world definition). Same on all branches. 421 surveyed.
- Links: `questSource` (NPC id), `questLocation` (location id), `objectives` (`{objectiveId: true}`), `arcId` (an `Arc` entity, not in this wiki's catalog), `StoryStart.startingQuests`.
- Trigger effects: `quest-plan`, `quest-init`, `quest-accept`, `quest-progress`, `quest-objective-reveal`, `quest-objective-complete`, `quest-next-step-set/clear`, `quest-complete`. Conditions: `quest-status`, `quests-completed`.

## Shape

Required (empty-record probe): `questSource` (string), `creationTick` (number; left out it still validated once other fields were filled in), `detailType` (`basic` or `detailed`, tied to the destination, see below), `status`. The title is `Name.name` on the same entity. Where it happens is `destination`, or the older `questLocation` (location id).

`status` accepts `hidden`, `planned`, `available`, `expired`, `accepted`, `completed`, `abandoned`, `rejected`. A world may start a quest only as `hidden`, `planned`, `available` or `accepted`; otherwise `game-state.invariant.invalid-quest-starting-status`. `initialStatus` is an unknown field now.

Optional, known to the validator: `mainObjective`, `questStatement`, `questDesignBrief` (strings), `conclusive` (boolean), `completionCondition` (`{type: "story", query}` or `{type: "narrative-event-completed", eventId}`), `objectives`, `nextStep` (`{text, source}`; source `objective` or `narrative-event`), `onCompleteEffects` (effects, including `item-add` and `win-game`), `arcId`.

Survey: every quest had `mainObjective`, `questStatement`, `completionCondition`, `conclusive`; 181 of 421 had `questDesignBrief`; all 421 were `status: hidden`.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-24):

```json
"ques0001": {
  "id": "ques0001",
  "components": {
    "Name": { "name": "Fresh Nets" },
    "Quest": {
      "questSource": "npc00001",
      "destination": { "kind": "existing", "location": "loc00001" },
      "creationTick": 0,
      "detailType": "basic",
      "status": "available",
      "mainObjective": "Bring Mara new nets.",
      "completionCondition": { "type": "story", "query": "The player gives Mara Venn the new nets." }
    },
    "Template": {}
  }
}
```
### Destination

| `destination` | Meaning (Alpha note, December 17) | `detailType` must be |
|---|---|---|
| `{ "kind": "existing", "location": id, "area": id }` | An authored place; `area` is optional. | either |
| `{ "kind": "newLocation", "region": id, "name": string }` | A new site, created when the player accepts. | `basic` |
| `{ "kind": "tracking" }` | No map target; `region` and `name` are optional. | `detailed` |

The wrong pair fails with `game-state.invariant.invalid-choice`: "Quest "ques0001" with destination newLocation requires detailType "basic"." With no `destination` and no `questLocation` the quest counts as `tracking`. A quest with both fields validates. Survey: all 421 quests carry `destination`, 414 with a location.

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026, rounds 1 and 2):
- `quest-plan` -> `planned`: not shown to the player. `quest-init` -> `available`: a "New Quest" card with Reject and Accept and a journal entry under Available. `quest-accept` -> `accepted`: under In Progress, active, objective in the story.
- A hidden quest listed in `StoryStart.startingQuests` was offered at the opening anyway: the story start wins.
- The `quest-accept` turn also accepted another quest that was on offer, and an "I offer to help ..." action accepted an open offer by itself; an action that only asked a question did not. Keep trigger keywords away from phrases like "I'll help" when other offers are open.
- `quest-complete` on a quest that was only `available`: the trigger fired but the quest stayed available and the offer card came back; after the player accepted it, the same trigger completed it. Completing gave XP (357 in the test) and a "Quest Completed" card. `quest-plan` on an accepted quest changed nothing.
- An authored arc with two quests: the server re-id'd the arc, added its own quest, and completing both authored quests left the arc active.

- Tested (v38, prod, round 6, Dec 9, 2026): the authored `nextStep` showed above the action box as "Objective: ..." once the quest was accepted. `quest-accept` on a `hidden` quest put it straight under In Progress with no offer card; the journal added an automatic "Travel to ..." step.
- Tested (v38, prod, round 6, Dec 9, 2026): `onCompleteEffects` `quest-init` offered the next quest; a quest with `completionCondition` `narrative-event-completed` completed with its event; `win-game` in `onCompleteEffects` ended the game.
- Tested (v38, prod, round 6, Dec 9, 2026): one `quest-progress` completed the whole quest ("Quest Completed"), though the story said the task was not done.

Not tested yet: the Alpha Dec 7 timing change for story-based checks; how any `destination` kind plays.

## Pitfalls

- Dropping `Template` makes the record fail as an unowned entity (`game-state.invariant.unowned-entity`).
- Starting as `completed`, `expired`, `abandoned` or `rejected` fails.
- `objectives` as an array fails; use `{ "obj00001": true }`.
- Missing ids in `questSource`, `questLocation`, `arcId` drew no diagnostic (December 8); a missing location, area or region id inside `destination` is a warning (December 24); ids in effects and `startingQuests` draw `invalid-reference` warnings. Check them.
- No effect fails, abandons, expires or rejects a quest; there is no `failed` status.
- Saving from an older-layout backup validated with warnings and stored quests empty; count quests before and after each save.

## Branch notes

- `Name.name` and `destination`: alpha since December 17, beta since December 21, prod since December 22, 2026 (revision 24). Same `destination` answers on all branches. Rollout: quest-destination-kinds.
- A title left in `Quest.name` with no `Name` fails on prod ("Quest requires Name."). On beta (revision 30) and alpha (revision 32) it is only an unknown-field warning, so the title can be lost.
- Other fields are the same on prod, beta and alpha. Alpha's Dec 7 notes change when story-based quest checks run (untested). Studio gives new quests a default `completionCondition` (Prod Aug 25).

## Related

[`Objective` record](objective.md), [`QuestTrigger` record](quest-trigger.md), [`NarrativeEvent` record](narrative-event.md), [`StoryStart` record](story-start.md), [`NPC` record](npc.md), [`Location` record](location.md), [`Template` record](template.md), [`quest-accept` effect](../effects/quest-accept.md), [`quest-init` effect](../effects/quest-init.md), [`quest-plan` effect](../effects/quest-plan.md), [`quest-complete` effect](../effects/quest-complete.md), [`quest-status` condition](../conditions/quest-status.md), [Quests and story arcs](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)

## Evidence

- Validator: empty Quest (all branches), optional-field and starting-status probes, Dec 8, 2026; survey 421 quests.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (quests-and-arcs article).
- Patch notes: Prod Aug 25, Sep 21, Oct 5; Beta Jun 29, Jul 7; Alpha Sep 10, Dec 7.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 2, 7, 9, 10, 11: nextStep display, onCompleteEffects chain, event completion, win-game.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
