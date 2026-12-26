# Record `Quest` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Quest

### What it is

A quest is an authored job with a giver, a place, a starting status, optional objectives and a completion rule. The AI can also create quests; authored ones appear in the journal and can be started, advanced and completed by triggers. [official]

### Where it lives

- Entity with a `Quest` component plus `Template` (world definition). Same on all branches. 421 surveyed. [survey]
- Links: `questSource` (NPC id), `questLocation` (location id), `objectives` (`{objectiveId: true}`), `arcId` (an `Arc` entity, not in this wiki's catalog), `StoryStart.startingQuests`. [official]
- Trigger effects: `quest-plan`, `quest-init`, `quest-accept`, `quest-progress`, `quest-objective-reveal`, `quest-objective-complete`, `quest-next-step-set/clear`, `quest-complete`. Conditions: `quest-status`, `quests-completed`. [official]
### Fields

- <a id="f-record-Quest-creationTick"></a>`creationTick` (type not recorded; required [validator])
- <a id="f-record-Quest-destination"></a>`destination` (object; required [validator]; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-detailType"></a>`detailType` (string; required [validator]; one of `basic`, `detailed` [validator]; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-questSource"></a>`questSource` (string; required [validator]; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-status"></a>`status` (string; required [validator]; one of `hidden`, `planned`, `available`, `expired`, `accepted`, `completed`, `abandoned`, `rejected` [validator]; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-completionCondition"></a>`completionCondition` (object; optional; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-conclusive"></a>`conclusive` (boolean; optional; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-mainObjective"></a>`mainObjective` (string; optional; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-questDesignBrief"></a>`questDesignBrief` (string; optional; seen in 181 surveyed records [survey])
- <a id="f-record-Quest-questStatement"></a>`questStatement` (string; optional; seen in 421 surveyed records [survey])
- <a id="f-record-Quest-tags"></a>`tags` (array; optional; seen in 421 surveyed records [survey])
- Required companion components: Quest requires Name. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "ques0001": {
  "id": "ques0001",
  "components": {
   "Quest": {
    "questSource": "npc00001",
    "questLocation": "loc00001",
    "creationTick": 0,
    "detailType": "basic",
    "status": "available",
    "mainObjective": "Bring Mara new nets."
   },
   "Template": {},
   "Name": {
    "name": "Fresh Nets"
   }
  }
 }
}
```

### Shape

Required (empty-record probe): `questSource` (string), `creationTick` (number; left out it still validated once other fields were filled in), `detailType` (`basic` or `detailed`, tied to the destination, see below), `status`. The title is `Name.name` on the same entity. Where it happens is `destination`, or the older `questLocation` (location id). [validator 2026-12-26]

`status` accepts `hidden`, `planned`, `available`, `expired`, `accepted`, `completed`, `abandoned`, `rejected`. A world may start a quest only as `hidden`, `planned`, `available` or `accepted`; otherwise `game-state.invariant.invalid-quest-starting-status`. `initialStatus` is an unknown field now. [validator 2026-12-26]

Optional, known to the validator: `mainObjective`, `questStatement`, `questDesignBrief` (strings), `conclusive` (boolean), `completionCondition` (`{type: "story", query}` or `{type: "narrative-event-completed", eventId}`), `objectives`, `nextStep` (`{text, source}`; source `objective` or `narrative-event`), `onCompleteEffects` (effects, including `item-add` and `win-game`), `arcId`. [validator 2026-12-26]

Survey: every quest had `mainObjective`, `questStatement`, `completionCondition`, `conclusive`; 181 of 421 had `questDesignBrief`; all 421 were `status: hidden`. [survey]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-24): [validator 2026-12-24]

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

**Destination**

The wrong pair fails with `game-state.invariant.invalid-choice`: "Quest "ques0001" with destination newLocation requires detailType "basic"." With no `destination` and no `questLocation` the quest counts as `tracking`. A quest with both fields validates. Survey: all 421 quests carry `destination`, 414 with a location. [validator 2026-12-26]

### How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026, rounds 1 and 2): [tested prod v38 2026-12-09] [retest due]

- `quest-plan` -> `planned`: not shown to the player. `quest-init` -> `available`: a "New Quest" card with Reject and Accept and a journal entry under Available. `quest-accept` -> `accepted`: under In Progress, active, objective in the story. [validator 2026-12-26]
- A hidden quest listed in `StoryStart.startingQuests` was offered at the opening anyway: the story start wins. [tested prod v38 2026-12-09] [retest due]
- The `quest-accept` turn also accepted another quest that was on offer, and an "I offer to help ..." action accepted an open offer by itself; an action that only asked a question did not. Keep trigger keywords away from phrases like "I'll help" when other offers are open. [tested prod v38 2026-12-09] [retest due]
- `quest-complete` on a quest that was only `available`: the trigger fired but the quest stayed available and the offer card came back; after the player accepted it, the same trigger completed it. Completing gave XP (357 in the test) and a "Quest Completed" card. `quest-plan` on an accepted quest changed nothing. [tested prod v38 2026-12-09] [retest due]
- An authored arc with two quests: the server re-id'd the arc, added its own quest, and completing both authored quests left the arc active. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the authored `nextStep` showed above the action box as "Objective: ..." once the quest was accepted. `quest-accept` on a `hidden` quest put it straight under In Progress with no offer card; the journal added an automatic "Travel to ..." step. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `onCompleteEffects` `quest-init` offered the next quest; a quest with `completionCondition` `narrative-event-completed` completed with its event; `win-game` in `onCompleteEffects` ended the game. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): one `quest-progress` completed the whole quest ("Quest Completed"), though the story said the task was not done. [tested prod v38 2026-12-09] [retest due]

Not tested yet: the Alpha Dec 7 timing change for story-based checks; how any `destination` kind plays. [not yet tested]

### Pitfalls

- Dropping `Template` makes the record fail as an unowned entity (`game-state.invariant.unowned-entity`). [validator 2026-12-26]
- Starting as `completed`, `expired`, `abandoned` or `rejected` fails. [validator 2026-12-26]
- `objectives` as an array fails; use `{ "obj00001": true }`. [validator 2026-12-26]
- Missing ids in `questSource`, `questLocation`, `arcId` drew no diagnostic (December 8); a missing location, area or region id inside `destination` is a warning (December 24); ids in effects and `startingQuests` draw `invalid-reference` warnings. Check them. [validator 2026-12-26]
- No effect fails, abandons, expires or rejects a quest; there is no `failed` status. [validator 2026-12-26]
- Saving from an older-layout backup validated with warnings and stored quests empty; count quests before and after each save. [validator 2026-12-26]

### Branch notes

- `Name.name` and `destination`: alpha since December 17, beta since December 21, prod since December 22, 2026 (revision 24). Same `destination` answers on all branches. Rollout: quest-destination-kinds. [validator 2026-12-22]
- A title left in `Quest.name` with no `Name` fails on prod ("Quest requires Name."). On beta (revision 30) and alpha (revision 32) it is only an unknown-field warning, so the title can be lost. [validator 2026-12-26]
- Other fields are the same on prod, beta and alpha. Alpha's Dec 7 notes change when story-based quest checks run (untested). Studio gives new quests a default `completionCondition` (Prod Aug 25). [validator 2026-12-26]

Evidence:
- Validator: empty Quest (all branches), optional-field and starting-status probes, Dec 8, 2026; survey 421 quests.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (quests-and-arcs article).
- Patch notes: Prod Aug 25, Sep 21, Oct 5; Beta Jun 29, Jul 7; Alpha Sep 10, Dec 7.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 2, 7, 9, 10, 11: nextStep display, onCompleteEffects chain, event completion, win-game.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-25). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
