# Record `NarrativeEvent` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## NarrativeEvent

### What it is

A narrative event is a multi-turn story moment written ahead of time: a title and a list of beats. A trigger starts it, the beats steer the narrator and NPC intents while it runs, and it ends completed or stopped. Quests can wait for an event to complete and start the next one. [tested prod v38 2026-12-09] [retest due]

### Where it lives

- Entity with a `NarrativeEvent` component plus `Template` (world definition). 299 surveyed. Same on all branches. In Studio: World, Advanced, Narrative Events. [survey]
- Started by the `narrative-event-start` effect (`eventId`); read by the `narrative-event-status` condition. Linked from `Quest.completionCondition` (`narrative-event-completed`), `Quest.nextStep` and `party-next-step-set` (`source: "narrative-event"`), and `Quest.onCompleteEffects`. [official]
### Fields

- <a id="f-record-NarrativeEvent-beats"></a>`beats` (string; required [validator]; seen in 299 surveyed records [survey])
- <a id="f-record-NarrativeEvent-status"></a>`status` (type not recorded; required [validator]; one of `inactive`, `active`, `stopped`, `completed` [validator])
- <a id="f-record-NarrativeEvent-turnsActive"></a>`turnsActive` (type not recorded; required [validator])
- <a id="f-record-NarrativeEvent-onCompleteEffects"></a>`onCompleteEffects` (array; optional; seen in 299 surveyed records [survey])
- <a id="f-record-NarrativeEvent-targetTurns"></a>`targetTurns` (number; optional; seen in 299 surveyed records [survey])
- Required companion components: NarrativeEvent requires Name. [validator]

### Shape

`status` (`inactive`, `active`, `stopped`, `completed`) and `turnsActive` are runtime fields. The empty-record probe asks for them only when `Template` is missing (and then still fails as unowned). With `Template` the validator ignores them. Do not write them. `completionCondition` on an event is an unknown field. An `Order` component is accepted. [validator 2026-12-26]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-26): [validator 2026-12-26]

```json
"evnt0001": {
  "id": "evnt0001",
  "components": {
    "NarrativeEvent": {
      "beats": "1. The sea around Gullhaven turns grey and the nets come up empty.\n2. Worried fishers crowd the Lantern Inn.\n3. On the last day the color drains from the water and the fish return.",
      "targetTurns": 4,
      "onCompleteEffects": [
        { "type": "write-boolean", "key": "greyTideOver", "operator": "set", "value": true }
      ]
    },
    "Name": { "name": "The Grey Tide" },
    "Template": {}
  }
}
```

### How it works in play

The layout itself is not tested in play: all play below is from v38, where these were flat fields. [tested prod v38 2026-12-09] [retest due]

Live play on a private production test world (v38, Dec 8-9, 2026): a recurring trigger restarted a completed event; a one-time trigger aimed at a completed event logged its effect but the event stayed completed. An event with a story completion check started and completed on the same turn (`turnsActive` 1 of `targetTurns` 2); a state-phase `narrative-event-status` trigger still saw `active` that turn and `completed` the next. [tested prod v38 2026-12-09] [retest due]

Large test worlds, Oct-Nov 2026: one event ended `stopped` (the engine judged the player had turned away) and did not run `onCompleteEffects`; events completed close to `targetTurns` once the story showed the end (12 of 12 in one series); a "complete on any day after" beat did not work, rewording the end as a story moment did; when the engine resumed events it re-ran only triggers with a typed `narrative-event-start`, not starts pushed from a script; long structured events (tournaments, exams) needed a step counter and a story note per step. [tested 2026-11] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): an event's `onCompleteEffects` started the next event on the same turn it completed; its storage writes landed. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `party-next-step-set` with `source: "narrative-event"` showed above the action box as "Objective: ..." with an "Open active quest" button and stayed after the event ended. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): events completed early: one at 2 of `targetTurns` 2, one after 1 turn, two on the turn they started. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a trigger with two `narrative-event-start` effects, fired while another event was running and completing, started neither (turnsActive 0, no card). [tested prod v38 2026-12-09] [retest due]

Not tested yet: `storyVideoId` in play; stop and resume on v38; starting an event that is already running; `Quest.nextStep` with `source: narrative-event`. [not yet tested]

### Pitfalls

- **Prod is stricter than beta and alpha.** On prod (revision 24) a narrative event without its name component, or in the old layout, fails: `game-state.entity.invariant`, "NarrativeEvent requires Name.". On beta (revision 30) and alpha (revision 32) both validate, `title` with only an unknown-field warning, so a name can be lost without an error. [validator 2026-12-26]
- Dropping `Template`: errors for missing `status`, `turnsActive` and `game-state.invariant.unowned-entity`. [validator 2026-12-26]
- No effect stops or completes an event: `narrative-event-stop` and `narrative-event-complete` are unknown. Only `narrative-event-start` exists. [validator 2026-12-26]
- A misspelled status value in the condition (`"finished"`) validates and never matches. A missing `eventId` is a warning or nothing. [validator 2026-12-26]
- If later content depends on flags written by `onCompleteEffects`, also handle `stopped`. [tested prod v38 2026-12-09] [retest due]
- Copying a saved game's event (with `status`, `turnsActive`, `originId`) into the world record is wrong. [tested prod v38 2026-12-09] [retest due]
- A save from an older layout once stored events empty; count before and after. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Layout: all three branches use this layout: prod at compatibility revision 24, beta at 30, alpha at 32 (checked 2026-12-26). [validator 2026-12-26]
- Production's stored notes start in August; introduction notes are in Beta Jul 7 and Alpha Jul 1, recurring behavior in Beta Jul 10 and Alpha Jul 8, 2026. [validator 2026-07-08]

Evidence:
- Validator: empty NarrativeEvent with and without `Template`, Dec 8, 2026, all branches; survey 299 events.
- Live play: private production test world, engine v38, Dec 8-9, 2026; large test worlds Oct-Nov 2026.
- Patch notes: Beta Jul 7, Jul 10, Aug 25, Sep 15; Alpha Jul 1, Jul 8, Sep 10, Oct 16; Prod Aug 25, Sep 21.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 steps 3-7, M1 step 10: chain, Next Step from an event, early completion, two starts.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC (component list per record type).
- Patch notes for the video: [Alpha] December 20th, [Beta] December 21st and [Prod] December 22nd, 2026 (links in the rollout file).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-25). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
