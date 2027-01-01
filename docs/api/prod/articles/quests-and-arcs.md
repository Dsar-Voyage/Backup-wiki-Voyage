---
title: "Quests and story arcs"
section: guides
branches: [prod, beta, alpha]
verified: 2027-01-01
evidence:
  - "POST /validate on the starter world, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 34), 2026-12-29 UTC, draft and publish, nothing saved: an Arc with and without Template"
  - "Official draft validator, empty Quest, QuestTrigger and Arc components on a blank world, each branch, fetched 2026-12-08"
  - "POST /validate probes on the starter world (draft, and publish for the full example), prod, beta and alpha, 2026-12-08: optional Quest fields, objectives, starting status, Arc fields, bad links"
  - "Validator condition and effect lists for TriggerDefinition and QuestTrigger, each branch, 2026-12-08"
  - "Official agent guide for each branch, World content shape section, fetched 2026-12-08"
  - "Field survey of 2 real worlds per branch (421 quests, 505 quest triggers, 67 objectives, 0 arcs)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Aug 25, Sep 21, Oct 5), Beta (Jun 29, Jul 7), Alpha (May 7, Jul 13, Sep 10, Sep 27, Dec 7)"
  - "A save from an older-layout backup that validated with warnings only but stored quests, quest triggers and arcs empty, Nov 2026"
  - "POST /validate of win-game in a quest's onCompleteEffects and item-add in onCompleteEffects, draft and publish, prod, beta and alpha, 2026-12-08, recorded in Endings, death and permadeath and in Items"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: quest-plan set a hidden quest to planned (not shown), quest-init to available (card and journal), quest-accept to accepted (In Progress); the accept turn also accepted another offered quest"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: a hidden quest listed in startingQuests was offered at the opening; an 'I offer to help' action accepted an open offer along with a quest-accept, an asking action did not"
  - "Live play on a private production test world (engine v38), round 3, Dec 9, 2026: an authored arc got a new id, gained an engine quest and stayed active after all its quests completed; quest-complete did nothing on an offered quest until it was accepted"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: the Next Step line showed the authored nextStep and one line at a time; quest-objective-reveal showed a New objective card; one quest-progress completed the whole quest; quest-accept on a hidden quest went straight to In Progress; quest-status and quests-completed matched ids, never names; onCompleteEffects quest-init and narrative-event-completed completion worked; an Arc probe without escalationLevel and creationTick named only four missing fields"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), story-based quest checks wait for acceptance and run at most once per turn; Beta (Dec 9, 2026) lists the same fix"
  - "Official alpha agent guide and OpenAPI description, fetched 2026-12-16 UTC, alpha blank world at v39 compatibility revision 14 (revision 11 the day before): the components list adds GameMode (required Name, Description), Quest (required Name) and Arc (optional Name), and the game modes section puts a mode's display name in components.Name.name and its summary in components.Description.text"
  - "POST /validate on the starter world, 2026-12-16 UTC, prod and beta at revision 9, alpha at revision 14, draft and publish: the complete example below was valid on prod and beta and failed on alpha (\"Quest requires Name.\" for each quest, game-state.entity.invariant, plus an unknown-field warning for each name); with each quest's name in Name.name it was valid on alpha with 0 errors and 0 warnings and failed on prod and beta (\"Expecting string at entities.ques0001.components.Quest.0.0.name\"); on alpha an arc with a Name component validated with 0 errors and 0 warnings, and a name field inside Arc drew an unknown-field warning; nothing was saved"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32), 2026-12-24 UTC, nothing saved: every destination kind with both detail types, missing location, area and region ids, and a quest name in the old place"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 33), 2026-12-28 UTC, draft and publish, nothing saved: an Arc with each field left out in turn, and one without escalationLevel and creationTick; an Arc with and without a Name component"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2027-01-01, draft and publish, nothing saved: the ten quest and next-step effects with real, blank, unknown and wrong-quest ids, blank and 3,000-character next-step text, both source values, and several quest effects on one quest in the same trigger"
summary: "How Quest, Objective, QuestTrigger and Arc records fit together, which fields the validator requires, and the trigger conditions and effects that read or change quests."
---
A Voyage world can ship its own quests instead of leaving every quest to the AI. Four record types work together: `Quest` holds the quest itself, `Objective` holds its steps, `QuestTrigger` moves it forward, and `Arc` describes a larger storyline. This guide covers what each one holds, what the validator requires, and how quests start, advance and end.

Since September, creators can choose when authored quests become available or accepted, make quests trigger-only, and start follow-up quests or [narrative events](narrative-events.md) when a quest completes ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)).

## The records at a glance

| Record | What it holds | Template | Reference page |
| --- | --- | --- | --- |
| `Quest` | Name, giver, place, starting status, objectives, completion rule | yes | [Quest](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Quest.html) |
| `Objective` | One step of a quest: its text and status | no | (owned by a quest) |
| `QuestTrigger` | Conditions and effects that change a quest | yes | [QuestTrigger](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/QuestTrigger.html) |
| `Arc` | A storyline: its theme, premise, expected ending and status | yes | [Arc](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Arc.html) |

Quests, quest triggers and arcs are world definitions: keep `"Template": {}` on each, as downloaded worlds do. Objectives in surveyed worlds carry only their `Objective` component.

## Quest

The validator reports these fields as missing on an empty `Quest`:

| Field | Type | Notes |
| --- | --- | --- |
| `Name.name` | string | The quest's title, in its own component |
| `questSource` | string | Who gives the quest; the starter world uses an NPC id |
| `questLocation` | string | Where it happens; the starter world uses a Location id. Not needed when `destination` is set |
| `destination` | object | Where the quest sends the party: `{ "kind": "existing", "location": id, "area": id }` (`area` optional), `{ "kind": "tracking" }` for no map target, or `kind` `newLocation` with a `region` and `name` ([Alpha, December 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-354e77f5d0e0)). See below |
| `creationTick` | number | The starter world uses `0` |
| `detailType` | `basic` or `detailed` | |
| `status` | see below | The quest's starting state |

A quest's name sits in `Name.name` on the same entity, for example `"Name": { "name": "Fresh Nets" }` next to the `Quest` component. The other fields stay in `Quest`. Production has used this layout since December 22, 2026 (compatibility revision 24, [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) and beta since December 21. Alpha moved first. On prod a quest with `name` still inside `Quest` fails with "Quest requires Name." ([`game-state.entity.invariant`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-entity-invariant)). On alpha, and on beta since December 24 (revision 30), it is only an unknown-field warning, so the title can be lost.

When the rest of a quest was filled in, leaving out `questLocation` or `creationTick` still validated on every branch, which matches the September note that `questLocation` became optional "when appropriate" ([Alpha, September 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547748972137807934)). Keep both, as the starter world does, unless you have a reason not to.

On December 23, 2026 all three validators answered the same way about `destination`: `existing` with a location, with or without an area, validated in place of `questLocation`; a location id that does not exist was only a warning (`game-state.invariant.invalid-reference`). A `basic` quest with neither field, or with `kind` `tracking`, failed with "Quest "ques0001" with destination tracking requires detailType "detailed"." (`game-state.invariant.invalid-choice`). On December 24 `newLocation` with a region id and a name validated on all three branches with `detailType` `basic`; with `detailed` it failed ("requires detailType "basic"."). `existing` accepts both. A region or area id that does not exist is only a warning. We have not tested how any of these play.

These optional fields are known to the validator (no unknown-field warning) on all three branches:

| Field | Shape |
| --- | --- |
| `mainObjective` | string |
| `questStatement` | string |
| `questDesignBrief` | string |
| `conclusive` | boolean |
| `completionCondition` | `{ "type": "story", "query": "…" }` or `{ "type": "narrative-event-completed", "eventId": "…" }`; see [Narrative events](narrative-events.md#events-and-quests) |
| `objectives` | a map of objective ids to `true`, such as `{ "obj00001": true }` |
| `nextStep` | `{ "text": "…", "source": "objective" }` (source is `objective` or `narrative-event`) |
| `onCompleteEffects` | a list of effects, in the same shapes as trigger effects, including [`item-add` and `item-remove`](items.md#example-quest-and-event-rewards) and the [ending effects](endings-and-death.md#the-ending-effects) |
| `arcId` | string |

In the surveyed worlds every quest carried `mainObjective`, `questStatement`, `completionCondition` and `conclusive`, and 181 of 421 carried `questDesignBrief`. Studio gives new quests a `completionCondition` by default ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).

### Starting status

`status` accepts eight values: `hidden`, `planned`, `available`, `expired`, `accepted`, `completed`, `abandoned` and `rejected`. A world may only start a quest as `hidden`, `planned`, `available` or `accepted`. Any other starting value fails with `game-state.invariant.invalid-quest-starting-status` ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)).

Older JSON used `initialStatus`. The validator now flags it as an unknown field that "may have no effect", so move the value to `status`.

## Objectives

An objective is its own entity with an `Objective` component. It needs `text` (string) and `status`: `hidden`, `active` or `completed`. The quest lists it in `objectives` as `{ "<objectiveId>": true }`. A list such as `["obj00001"]` fails validation, and an objective that no quest lists fails as "not a world record or listed by any owner".

Objectives have no create operation in the API. In a full-document upload, put a new objective under any unused key and use that key in the quest's `objectives`; the server gives it an id and returns the mapping in `data.entityIds` (official agent guide).

## QuestTrigger

A `QuestTrigger` needs `conditions` and `effects`, plus a `Name` component. It validated without `recurring`, but every surveyed quest trigger had it. Its effect list is the same one the validator gives for `TriggerDefinition`. In surveyed worlds, quest triggers used `quest-progress` (418 times), `quest-init` (62), `quest-objective-reveal` (48) and `quest-objective-complete` (25).

A quest trigger with a `story` condition and a `quest-status` condition validated on every branch. The validator's full condition list for quest triggers is cut short in its answer, so we can't list every condition it takes.

The server may regenerate quest-progress triggers on its own. When you check a save, compare the triggers you wrote; see [Saving and publishing safely](safe-saves.md).

## Arc

Five fields are required and two are optional. We left out each field in turn on December 28, 2026, and prod, beta and alpha gave the same answers at the draft and publish stages. `closed` as a status is an error. The fields:

| Field | Type | Required |
| --- | --- | --- |
| `theme` | string | yes |
| `surfacePremise` | string | yes |
| `expectedConclusion` | string | yes |
| `status` | `active`, `resolved` or `dormant` | yes |
| `minQuestsForConclusion` | number | yes |
| `escalationLevel` | number | no |
| `creationTick` | number | no |

The two optional fields are optional only when the entity also has `"Template": {}`. Without it, the validator fails the arc for both: "Expecting number at ... escalationLevel but instead got: undefined" (checked on all three branches on December 29, 2026).

An arc has no `name` field; the validator warns that it is unknown. To name an arc, add an optional `Name` component. A quest points at its arc with `arcId`.

Patch notes describe storylines in the same terms. Abandoning a storyline's last active quest makes it dormant ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)), unresolved arcs act as continuity rather than a complication that must happen now ([Alpha, July 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1526332385954893985)), and finishing a conclusive storyline gives the party an extra level-up ([Alpha, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1502078625938149466)). In a December 2026 prod test, an authored arc (status `active`, `minQuestsForConclusion` 1) with two quests behaved like this:

- The server gave the arc a new id and kept the authored one as its "Origin Id". Its creation tick read -1 and its escalation level 0.
- The engine attached a quest of its own to the arc ("Arc Quest Ordinal 1"), which later expired.
- Completing both authored quests left the arc `active` at escalation 0, two turns later too. No storyline card, no level-up and no ending line appeared; the narrator kept opening new jobs.

So `minQuestsForConclusion` did not close the arc on its own. We have not found what does; a second arc test in round 6 did not settle it either.

The notes also mention creator triggers named `arcSurfacing_<arcId>`. The engine no longer consumes or deletes them ([Alpha, September 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1553890119054917744)), and recurring ones no longer stop after their first use ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)). Neither note, the agent guide nor the OpenAPI says what the name itself does.

## How a quest starts, advances and ends

**Start.** A quest can start in the world with its `status`, or be listed in a story start's `startingQuests`. The story start wins: in a December 2026 prod test, a quest whose `status` was `hidden` but which the story start listed was offered at the opening anyway. Triggers and `onCompleteEffects` can start quests with these effects, each `{ "operator": "set", "value": "<questId>" }`:

- [`quest-accept`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-accept)
- [`quest-plan`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-plan)
- [`quest-init`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-init)

The patch notes pair `quest-plan` with reserved questlines and `quest-accept` with quests that start accepted ([Alpha, September 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1547748972137807934)). A December 2026 prod test on hidden quests showed the status each one sets:

| Effect | Status | What the player saw |
|---|---|---|
| `quest-plan` | `planned` | Nothing. Planned quests are not in the journal. |
| `quest-init` | `available` | A "New Quest" card with Reject and Accept, and the quest under Available in the journal. |
| `quest-accept` | `accepted` | The quest under In Progress, set active, with its objective in the story. |

On the same turn as `quest-accept`, another authored quest that was on offer also became accepted, and an offer the narrator had made expired. A second test narrowed it down. The player's action that turn was "I offer to help Oswin with his oar", and the other quest's offer card was on screen; it was accepted along with the trigger's quest in both tests. A later `quest-accept` on an action that only asked a question ("I ask Bram about the lost buoy") left another open offer alone. So the player's words can accept an open offer on their own. Keep trigger keywords away from phrases like "I'll help" if other quests are on offer. `quest-plan` on a quest that was already accepted changed nothing.

**Advance.** These effects take a `questId`:

- [`quest-progress`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-progress)
- [`quest-objective-reveal`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-objective-reveal) and [`quest-objective-complete`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-objective-complete), which also take an `objectiveId`
- [`quest-next-step-set`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-next-step-set), with `text` and `source` like the quest's `nextStep`, and [`quest-next-step-clear`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-next-step-clear)

[`party-next-step-set`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-party-next-step-set) and [`party-next-step-clear`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-party-next-step-clear) work without a quest id. Players see the current objective above the action box as "Next Step" ([Beta, June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971)).

**In play (round 6, December 2026, prod), one effect at a time on an accepted quest with a hidden second objective:**

- **The line above the action box.** It reads "Objective: …". It showed the quest's authored `nextStep` once the quest was accepted. Only one line shows: `quest-next-step-set` replaced the text with no card, and a later `party-next-step-set` replaced the quest's line. `quest-next-step-clear` brought back the open objective's text, and the party line went too. A `party-next-step-clear` after that changed nothing visible.
- **`quest-objective-reveal`.** A "Quest Update: New objective" card appeared, the journal then listed only the revealed objective, and the line switched to it. Hidden objectives were not listed before.
- **`quest-progress` finished the quest.** One `quest-progress` completed the main objective and the whole quest at once, with a "Quest Completed" card, although the story said the task was not done. A second call showed the objective-completed card again. Use it only when the quest really is over.
- **`quest-objective-complete`.** On the already-completed quest, its card listed both objectives as completed, including the one never revealed.
- **A hidden quest accepted directly.** `quest-accept` on a `hidden` quest put it straight under In Progress, with no offer card. The journal also listed an automatic travel step ("Travel to …") beside the main objective.


**End.** [`quest-complete`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-complete) completes an accepted quest. On a quest that was only on offer (`available`), the trigger fired but the quest stayed `available` and its offer card came back; after the player accepted it, the same trigger completed it. Completing gave XP (357 for one quest in that test) and a "Quest Completed" card. `onCompleteEffects` then lets the completion start what comes next. A `win-game` effect there ends the whole game; see [Endings, death and permadeath](endings-and-death.md#win-when-a-quest-completes). No effect ends a quest any other way: the validator's effect lists do not include `quest-fail`, `quest-abandon`, `quest-expire` or `quest-reject`, and there is no `failed` status. Players can reject and abandon authored quests themselves ([Beta, July 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1524068287045177515)), and an offer stays up until it is accepted, rejected, dismissed or expires ([Beta, June 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1521265243857223971)).

**Read.** Two conditions read quests:

- [`quest-status`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-quest-status): `questId`, an operator (`equals`, `notEquals`, `contains`, `notContains` or `regex`) and a status as `value`
- [`quests-completed`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-quests-completed): `contains` or `notContains` and a quest id as `value`

In round 6 play, both read completed quests by id: `quest-status` `equals` `completed` and the regex `^(accepted|completed)$` matched, and `quests-completed` `contains` the id matched. `quests-completed` with the quest's name never matched, and `notContains` the id stayed silent once the quest was done.

**Chains that worked in play (round 6).** A quest's `onCompleteEffects` offered the next quest (`quest-init`). A quest whose `completionCondition` was `narrative-event-completed` completed when its event did. A `win-game` there ended the game ([Endings, death and permadeath](endings-and-death.md#the-ending-effects)).

The validator does not know `arc-status` or `objective-status` conditions.

## A complete example

This chain validated with no errors or warnings at the draft and publish stages on prod, beta and alpha on December 23, 2026. It adds an arc, an objective, a follow-up quest and a quest trigger to the starter world's quest. Build it on the [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/build.html#starter), which holds `npc00001` and `loc00001`.

```json
{
  "arc00001": { "id": "arc00001", "components": { "Arc": {
    "theme": "Trouble on the water",
    "surfacePremise": "Boats keep going missing from Gullhaven.",
    "expectedConclusion": "The thieves are found and the harbor is safe again.",
    "status": "active", "escalationLevel": 0, "creationTick": 0, "minQuestsForConclusion": 2
  }, "Template": {} } },
  "ques0001": { "id": "ques0001", "components": { "Quest": {
    "questSource": "npc00001", "questLocation": "loc00001",
    "creationTick": 0, "detailType": "basic", "status": "available",
    "mainObjective": "Bring Mara new nets.", "arcId": "arc00001",
    "objectives": { "obj00001": true },
    "completionCondition": { "type": "story", "query": "The player gives Mara Venn the new nets." },
    "onCompleteEffects": [ { "type": "quest-accept", "operator": "set", "value": "ques0002" } ]
  }, "Name": { "name": "Fresh Nets" }, "Template": {} } },
  "obj00001": { "id": "obj00001", "components": { "Objective": {
    "text": "Buy new nets at the market.", "status": "active"
  } } },
  "ques0002": { "id": "ques0002", "components": { "Quest": {
    "questSource": "npc00001", "questLocation": "loc00001",
    "creationTick": 0, "detailType": "basic", "status": "hidden",
    "mainObjective": "Find out who took the harbor skiff.", "arcId": "arc00001"
  }, "Name": { "name": "The Missing Skiff" }, "Template": {} } },
  "qtrg0001": { "id": "qtrg0001", "components": { "QuestTrigger": {
    "recurring": false,
    "conditions": [
      { "type": "quest-status", "questId": "ques0001", "operator": "equals", "value": "accepted" },
      { "type": "story", "query": "The player buys new nets at the market." }
    ],
    "effects": [
      { "type": "quest-objective-complete", "questId": "ques0001", "objectiveId": "obj00001" },
      { "type": "quest-next-step-set", "questId": "ques0001", "text": "Take the nets to Mara Venn.", "source": "objective" }
    ]
  }, "Name": { "name": "Nets bought" }, "Template": {} } }
}
```

Validation shows the records are well formed. It does not show how the chain plays.

**Names in this example.** Quests and quest triggers carry their name in a `Name` component. An `Arc` may carry an optional `Name` too, which the agent guides of all three branches list; a `name` field inside `Arc` drew an unknown-field warning on alpha (December 16).

## Common mistakes

- **Trusting the validator on links.** A missing id in `questSource`, `questLocation` or `arcId` drew no diagnostic. A missing quest or objective id in an effect, or in `startingQuests`, is only a warning (`game-state.invariant.invalid-reference`), and so is an objective paired with the wrong quest. A blank quest or objective id can pass with no message at all. Check these ids yourself; the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) lists the blank ones.
- **Leaving a Next Step blank.** Both next-step effects accept an empty `text` with no message. To remove the line, use `quest-next-step-clear` or `party-next-step-clear`.
- **Aiming `quest-progress` at one objective.** It takes only a `questId`; an `objectiveId` there is an unknown field. Use `quest-objective-complete`.
- **Stacking status effects.** `quest-init`, `quest-plan` and `quest-accept` on the same quest in one trigger pass with no message. Which one wins is untested, so use one.
- **Using `initialStatus`.** It is an unknown field now; use `status`.
- **Starting a quest as `completed`, `expired`, `abandoned` or `rejected`.** That fails validation.
- **Listing objectives as an array.** Use `{ "<id>": true }`, and list every objective in its quest.
- **Dropping `Template`.** In testing, a quest without it failed as an unowned entity.
- **Naming an effect or condition that doesn't exist.** `quest-fail`, `quest-abandon`, `quest-expire`, `quest-reject`, `arc-status` and `objective-status` are not in the validator's lists.
- **Saving quests in an old layout.** A current-format upload with old top-level lists is rejected with 400 (official agent guide). Before v38, a save from an older-layout backup validated with warnings only and stored every quest, quest trigger and arc empty. Count quests and quest triggers before and after each save; see [Saving and publishing safely](safe-saves.md).

## Branch differences

Until alpha's compatibility revision 14 (December 16, 2026, UTC), the validator answered every probe in this guide the same way on prod, beta and alpha. That revision moved a quest's name to `Name.name` and allowed an optional `Name` on an arc ([Quest](#quest), [the complete example](#a-complete-example)); beta followed on December 21 and production on December 22. A December release changed the timing on every branch: story-based quest checks wait until the player accepts the quest and run at most once per turn, so a quest can no longer complete before it was offered ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Production's note adds that this leaves room for other world events. Our play tests on this page ran on production before this change (December 8-9).

## Summary

- A `Quest` needs a name, giver, detail type and starting status; objectives are owned entities listed in `objectives`.
- Start quests as `hidden`, `planned`, `available` or `accepted`, set in `status`.
- Quest triggers and `onCompleteEffects` start, advance and complete quests; no effect fails one.
- An `Arc` has five required fields, two optional ones and no name field; quests point to it with `arcId`. An arc may carry an optional `Name` component, and a quest's name lives in `Name.name`.
- Check quest, objective and arc ids yourself, and count quests after every save.
- An [AI playtest](ai-playtests.md) can stop when a quest completes (`stopWhen` `quest-completed`).

**Read more:** [Narrative events](narrative-events.md), [Endings, death and permadeath](endings-and-death.md), [Items: definitions, settings, shops and rewards](items.md), [Trigger recipes](trigger-recipes.md), [Saving and publishing safely](safe-saves.md).
