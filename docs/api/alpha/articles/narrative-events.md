---
title: "Narrative events"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-26
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 11, 2026), narrative event title in components.Name.name"
  - "Official draft validator, empty NarrativeEvent component on a blank world, each branch"
  - "POST /validate probes on the starter world, prod, beta and alpha, 2026-12-08: required and optional NarrativeEvent fields with and without Template, status and turnsActive, targetTurns, onCompleteEffects, start/stop/complete effects, bad references; full example at draft and publish"
  - "Validator condition and effect lists for TriggerDefinition and QuestTrigger, each branch"
  - "Official agent guide for each branch, World content shape and JSON key order sections"
  - "Field survey of 2 real worlds per branch (299 narrative events)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Beta (Jul 7, Jul 10, Aug 25, Sep 15), Alpha (Jul 1, Jul 8, Sep 10, Oct 16), Prod (Aug 25, Sep 21)"
  - "Live play in large test worlds, Oct-Nov 2026: stopped events, completion timing, a saved game's event records"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: a recurring trigger restarted a completed event; a one-time trigger did not; an event with a story completion check started and completed on the same turn (turnsActive 1 of 2)"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: narrative-event-status read the state from before that turn's changes; events completed after 0 to 2 turns; two starts in one trigger started neither; an event's onCompleteEffects started the next event the same turn; a narrative-event Next Step showed with an Open active quest button and outlived the event; a quest completed with its event"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the minimal-record probes repeated with the title in Name.name, the old title field, a record without Name, targetTurns as a string, completionCondition and Order; the complete example at draft and publish, 0 errors and 0 warnings on all three; Beta patch notes of December 14, 2026 (2.67.0)"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, prod (v39 revision 24), beta (revision 30) and alpha (revision 32), 2026-12-26, nothing saved: storyVideoId on StoryStart and NarrativeEvent as trailer, a UUID, other text, an 8-character id and a number; Voyage patch notes of December 20 (Alpha), 21 (Beta) and 22 (Prod), 2026"
summary: "How the NarrativeEvent record works, how triggers start and read events, and how quests complete or continue when an event ends."
---
A narrative event is a multi-turn story moment you write ahead of time: a title and a list of beats. A trigger starts it, the beats steer the story while it runs, and it ends as completed or stopped. Quests can wait for an event to complete and can start the next one.

The patch notes introduced them this way: creators can make "multi-turn Narrative Events with titles and beats, starting them with triggers," and the beats "continuously guide the storyteller and NPC intents, until the event completes or stops" ([Beta, July 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1524068287045177515); [Alpha, July 1](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1521988394748743821)). In Studio they are under World, Advanced, Narrative Events. Record page: [NarrativeEvent](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NarrativeEvent.html).

## The NarrativeEvent record

A narrative event is a world definition. Keep `"Template": {}` on it, as surveyed worlds do. The agent guide lists `NarrativeEvent` as the component that replaced the old `narrativeEvents` list. Since Voyage 2.67 the event's title is its `Name.name`, in a `Name` component next to `NarrativeEvent` ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)); on December 15, 2026 the agent guides of all three branches list `Name` as required for `NarrativeEvent`.

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `Name.name` | string | yes | The event's name, in the `Name` component. Before 2.67 it was `NarrativeEvent.title`, which now fails: "NarrativeEvent requires Name." (`game-state.entity.invariant`) plus an unknown-field warning for `title` |
| `beats` | string | yes | One string, not a list. Surveyed worlds number the beats on separate lines |
| `targetTurns` | number | no | A string such as `"3"` fails validation |
| `onCompleteEffects` | list of effects | no | Same shapes as trigger effects; an unknown effect type fails validation |
| `storyVideoId` | string | no | A saved clip's id (a UUID), or the word `trailer` to use the world's public trailer. The clip is a skippable video ([Alpha, December 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-636068607db1)). Any other text fails: "Expecting StoryVideoId". The validator does not check that the clip exists. From the patch notes and the validator; not tested in play |

In Studio you can upload an MP4, MOV or WebM of up to 250 MB for an event, pick one from your library or generate one from a prompt. Videos start muted, and each player can skip them ([Beta, December 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-e41416524e65); [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)).

Studio has a multiline editor for `beats` ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).

### Why the empty-record probe asks for status and turnsActive

The validator's answer for an empty `NarrativeEvent` without `Template` asks for four fields (in our December 8 probe, before 2.67): `title`, `beats`, `status` (`inactive`, `active`, `stopped` or `completed`) and `turnsActive` (number). It also fails the record as `game-state.invariant.unowned-entity`. The field survey shows the opposite: all 299 surveyed events carry `title`, `beats`, `targetTurns` and `onCompleteEffects`, and none carries `status` or `turnsActive`.

We sent minimal events to `POST /validate` on prod, beta and alpha to settle it, first on December 8 with `title` and again on December 15, 2026 with the title in `Name.name`. Every branch answered the same way, and both runs agreed apart from the title's place:

| Probe | Result |
| --- | --- |
| `Name` + `beats` + `Template` | valid, no warnings |
| Same, plus `targetTurns` and `onCompleteEffects` | valid, no warnings |
| Same, plus `status: "inactive"` and `turnsActive: 0` | valid, no warnings |
| `Name` + `beats` + `targetTurns` + `onCompleteEffects`, no `Template` | errors: missing `status`, missing `turnsActive`, unowned entity |
| Same with `status` and `turnsActive`, no `Template` | error: unowned entity |
| `Template` and `Name` only | error: missing `beats` |
| `beats` + `Template`, no `Name` (December 15) | error: "NarrativeEvent requires Name." |
| `Template`, `status: 5`, `turnsActive: "x"` | valid, no warnings |

So `status` and `turnsActive` belong to a running event, not to the world record. With `Template`, the validator does not check them at all, even a number in `status`. Without `Template`, it reads the record as a running event and still rejects it as unowned. In a saved game we inspected, each running event carried `status`, `turnsActive` and an `originId` pointing back to its world record, next to the authored fields.

Write world records with `Name`, `beats`, `targetTurns`, `onCompleteEffects` and `Template`. Leave `status` and `turnsActive` out.

An unknown field such as `completionCondition` validates with a `game-state.schema.unknown-field` warning: events have no completion condition field.

### Order

Surveyed events also carry an `Order` component, and a record with `"Order": { "order": 1 }` validated. The agent guide says world lists are sorted by `Order`, and `PATCH /worlds/{shortId}/order` accepts `NarrativeEvent` as a component to reorder.

### Survey notes

In the surveyed worlds, every event had `onCompleteEffects`. The 444 entries mostly write storage: 307 carry `operator: "set"`, 275 name a `key`, and their values are boolean (266), string (37) or number (4). Across the same worlds, 223 trigger conditions and 293 trigger effects carry an `eventId`.

## Starting an event

Use the [`narrative-event-start`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-narrative-event-start) effect:

```json
{ "type": "narrative-event-start", "eventId": "evnt0001" }
```

It is in the validator's effect lists for both `TriggerDefinition` and `QuestTrigger`, and a quest trigger that starts an event validated on all three branches. An `eventId` that names no event is only a warning: `game-state.invariant.invalid-reference`, "references missing narrative-events". Check event ids yourself.

There is no effect that stops or completes an event. `narrative-event-stop` and `narrative-event-complete` fail validation as unknown effect types on every branch.

See [Trigger phases](trigger-phases.md) for when a trigger runs within a turn.

### Recurring events

Per the notes, an event recurs when a recurring trigger starts it, "while one-time triggers still keep completed events closed" ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525247313079959623); [Alpha, July 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1524561466286670036)). A December 2026 prod test matched the notes. A recurring trigger started an event twice: after it completed, the second start made it active again. A one-time trigger aimed at an already-completed event logged its effect as applied, but the event stayed completed, with no warning. The test also showed that an event whose completion check reads the story can finish on the turn it starts: `turnsActive` was 1 of a `targetTurns` of 2, and the card read "Narrative Event Started" and "Narrative Event Completed" together. A state-phase trigger reading `narrative-event-status` that turn still saw `active`, and saw `completed` on the next turn.

## Reading an event's status

The [`narrative-event-status`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-narrative-event-status) condition takes an `eventId`, an operator (`equals`, `notEquals`, `contains`, `notContains` or `regex`) and a `value`:

```json
{ "type": "narrative-event-status", "eventId": "evnt0001", "operator": "equals", "value": "active" }
```

Compare against the four status values: `inactive`, `active`, `stopped`, `completed`. In round 6 play (December 2026, prod), `active`, `inactive` and `completed` all matched when expected. A reader saw the status from before that turn's event changes: on the turn an event started, it still read `inactive`. The validator does not check the value: `"finished"` validated without a warning on every branch, and would simply never match. A missing `eventId` is a reference warning, as with the start effect.

## Events and quests

A quest can wait for an event, point the player at it, and start one when it completes.

| Where | Shape |
| --- | --- |
| `Quest.completionCondition` | `{ "type": "narrative-event-completed", "eventId": "…" }` |
| `Quest.nextStep` | `{ "text": "…", "source": "narrative-event" }` |
| [`quest-next-step-set`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-quest-next-step-set) effect | `questId`, `text`, `source: "narrative-event"` |
| [`party-next-step-set`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-party-next-step-set) effect | `text`, `source: "narrative-event"` |
| `Quest.onCompleteEffects` | any effect, including `narrative-event-start` |

`source` is `objective` or `narrative-event` in every one of these shapes. A `completionCondition` that names a missing event drew no warning at all, so check that id yourself.

Since September, completing a quest can "launch follow-up quests or narrative events" ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636); [Beta, September 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1549568839099088936)). An event's own `onCompleteEffects` can start the next event too: `narrative-event-start` there validated. Alpha's notes add that "narrative-event rewards" can give and take items ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953)); an [`item-add`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-item-add) in `onCompleteEffects` validated on all three branches.

For quest fields, starting statuses and quest triggers, see [Quests and story arcs](quests-and-arcs.md).

## A complete example

This validated with no errors or warnings at the draft and publish stages on prod, beta and alpha on December 15, 2026. Build it on the [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/build.html#starter), which holds `npc00001` and `loc00001`.

- `trig0002` starts the event, accepts the quest and sets its Next Step.
- `ques0002` completes when `evnt0001` completes, then starts the follow-up event `evnt0002`.
- `trig0003` reacts only while the event is active.

```json
{
  "evnt0001": { "id": "evnt0001", "components": { "NarrativeEvent": {
    "beats": "1. The sea around Gullhaven turns grey and the nets come up empty.\n2. Worried fishers crowd the Lantern Inn; Mara Venn keeps the peace.\n3. On the last day the color drains from the water and the fish return.",
    "targetTurns": 4,
    "onCompleteEffects": [
      { "type": "write-boolean", "key": "greyTideOver", "operator": "set", "value": true }
    ]
  }, "Name": { "name": "The Grey Tide" }, "Template": {} } },
  "evnt0002": { "id": "evnt0002", "components": { "NarrativeEvent": {
    "beats": "1. The first boats leave at dawn.\n2. The docks fill with the day's catch.",
    "targetTurns": 2,
    "onCompleteEffects": []
  }, "Name": { "name": "Boats Go Out Again" }, "Template": {} } },
  "ques0002": { "id": "ques0002", "components": { "Quest": {
    "questSource": "npc00001", "questLocation": "loc00001",
    "creationTick": 0, "detailType": "basic", "status": "hidden",
    "mainObjective": "Help Gullhaven through the Grey Tide.",
    "completionCondition": { "type": "narrative-event-completed", "eventId": "evnt0001" },
    "nextStep": { "text": "Stay with the fishers until the sea clears.", "source": "narrative-event" },
    "onCompleteEffects": [
      { "type": "narrative-event-start", "eventId": "evnt0002" }
    ]
  }, "Name": { "name": "Weather the Grey Tide" }, "Template": {} } },
  "trig0002": { "id": "trig0002", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [
      { "type": "story", "query": "The sea around Gullhaven turns grey." }
    ],
    "effects": [
      { "type": "narrative-event-start", "eventId": "evnt0001" },
      { "type": "quest-accept", "operator": "set", "value": "ques0002" },
      { "type": "quest-next-step-set", "questId": "ques0002", "text": "Stay with the fishers until the sea clears.", "source": "narrative-event" }
    ]
  }, "Name": { "name": "Grey Tide begins" }, "Template": {} } },
  "trig0003": { "id": "trig0003", "components": { "TriggerDefinition": {
    "recurring": true,
    "conditions": [
      { "type": "narrative-event-status", "eventId": "evnt0001", "operator": "equals", "value": "active" },
      { "type": "story", "query": "The player casts a net into the sea." }
    ],
    "effects": [
      { "type": "story", "instruction": "The net comes up empty and grey with silt." }
    ]
  }, "Name": { "name": "Empty nets" }, "Template": {} } }
}
```

Validation shows the records are well formed. It does not show how the chain plays.

## What we saw in play

These come from live play in large test worlds. They are observations, not documented rules.

- **An event can end stopped instead of completed.** The engine stopped one event when it judged the player had turned away from it (the player asked about an injured character just as the event ended). The stopped event did not run its `onCompleteEffects`, so the flags they wrote were never set. If later content depends on those flags, also handle the `stopped` status, for example with a recurring trigger that reads `narrative-event-status` and checks the story.
- **Typed starts matter.** In the same world, when the engine resumed events it re-ran only triggers whose typed effects list held `narrative-event-start`. Starts pushed by a [trigger script](trigger-scripts.md) were invisible to it. Prefer the typed effect.
- **Completion timing.** Events completed close to their `targetTurns` once the story showed their end (12 of 12 in one series). The engine decides completion from the story: in another world it once closed an event earlier than the beats intended.
- **Events can end within their first turn (round 6, December 2026).** Of four events with `targetTurns` 2 to 4, one completed at 2 turns, one after 1 turn, and two on the very turn they started.
- **Two starts in one trigger started neither (round 6).** A trigger with two `narrative-event-start` effects, fired while another event was running and completing, left both new events inactive at 0 turns, with no card. Start one event per trigger.
- **`onCompleteEffects` chained (round 6).** One event's `onCompleteEffects` started the next event on the same turn it completed, and their storage writes landed.
- **A Next Step from an event (round 6).** `party-next-step-set` with `source: "narrative-event"` showed above the action box as "Objective: …" with an "Open active quest" button, and the line stayed after the event ended. A quest that waited on `narrative-event-completed` completed with its event.
- **Describe the end as a story moment.** Beats that told the engine to complete "on any day after" a date did not work. Rewording the end as something the story shows did.
- **Long structured events need triggers.** For tournaments, rotations or exams with many steps, rules alone did not keep the narrator on track. A step counter and a story note per step did; see [Narrator reliability](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

Beats guide the narrator and NPC intents, so they interact with your other AI instructions. See [Narrator instructions and NPC intents](narrator-and-intents.md).

## Common mistakes

- **Copying a saved game's events into a world.** `status`, `turnsActive` and `originId` belong to running events. Drop them from world records.
- **Dropping `Template`.** The record fails as unowned, with extra errors for `status` and `turnsActive`.
- **Writing `targetTurns` as a string.** It must be a number.
- **Trying to stop or complete an event with an effect.** `narrative-event-stop` and `narrative-event-complete` don't exist.
- **Trusting the validator on event ids and status values.** A missing `eventId` is a warning or nothing; a misspelled status value is accepted and never matches.
- **Losing events on save.** A save from an older-layout backup once validated with warnings only and stored every narrative event empty. Count events before and after each save; see [Saving and publishing safely](safe-saves.md).

## Branch differences

The [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369) notes moved the event title to `components.Name.name` and kept the details in `components.NarrativeEvent.beats`, `components.NarrativeEvent.targetTurns` and `components.NarrativeEvent.onCompleteEffects`; existing titles carry over. Beta followed with 2.67.0 ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)), and on December 15, 2026 the production validator wanted the same shape.

The validator answered every probe in this guide the same way on prod, beta and alpha, on December 8 and again on December 15, and the empty-record probe is identical on all three. Production's stored notes start in August, so the July notes that introduced events and recurring events appear only in the beta and alpha changelogs. Alpha's newest notes change when story-based quest checks run ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)); see [Quests and story arcs](quests-and-arcs.md#branch-differences). We have not tested whether that touches quests that complete on an event.

## Summary

- A `NarrativeEvent` world record needs `beats` (one string), a `Name` component with the title (`title` before 2.67 now fails) and `Template`; add `targetTurns` (number) and `onCompleteEffects`.
- `status` and `turnsActive` are runtime fields. The validator asks for them only when `Template` is missing, and the record still fails as unowned.
- Start events with the typed `narrative-event-start` effect; no effect stops or completes one.
- Read them with `narrative-event-status` and the values `inactive`, `active`, `stopped`, `completed`.
- A quest can complete on `narrative-event-completed`, show a `narrative-event` Next Step, and start a follow-up event in `onCompleteEffects`.
- In play, a stopped event skips `onCompleteEffects`; plan for both endings.

**Read more:** [Quests and story arcs](quests-and-arcs.md) · [Trigger phases](trigger-phases.md) · [Narrator instructions and NPC intents](narrator-and-intents.md) · [Trigger recipes](trigger-recipes.md) · [Saving and publishing safely](safe-saves.md)
