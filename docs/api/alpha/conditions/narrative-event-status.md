# Trigger condition `narrative-event-status` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## narrative-event-status

- <a id="f-conditions-narrative-event-status-eventId"></a>`eventId`: string, required [validator]
- <a id="f-conditions-narrative-event-status-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-narrative-event-status-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "narrative-event-status", "eventId": "evnt0001", "operator": "equals", "value": "active"}
```

### What it is

Compares the status of a narrative event. Use it to chain events, close stopped events, or run follow-ups after an event ends. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). References `NarrativeEvent` entities (see `NarrativeEvent` record). [validator 2026-12-18]

### Shape

- `type`: `"narrative-event-status"`. [validator 2026-12-18]
- `eventId`: string, required. A narrative event id (probed example `evnt0001`). A missing event is a reference warning (the probe example warned `references missing narrative-events "evnt0001"`). [validator 2026-12-18]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-18]
- `value`: string, required. One of `inactive`, `active`, `stopped`, `completed`. The validator does not check the value: `"finished"` validated and never matches. [validator 2026-12-18]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. It drew the warning `game-state.invariant.invalid-reference`: the trigger references missing narrative-events "evnt0001" (the example ids do not exist in the probe world). [validator 2026-12-08]

### How it works in play

- Tested (v37 and v38): an event can end `stopped` instead of `completed` when the engine judges the player turned away; a stopped event skips `onCompleteEffects`, so flags they write are never set. Handle `stopped` with a settle trigger (field notes, v37, 2026-10-24). [tested prod v37 2026-10-24] [retest due]
- Tested (v38, prod, Dec 8-9, 2026): a recurring trigger restarted a completed event; a one-time trigger did not (it logged applied, status stayed completed). An event whose completion check reads the story can finish on the turn it starts. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `active`, `inactive` and `completed` matched as expected. A reader sees the state from before that turn's event changes (on a start turn it still read `inactive`). [tested prod v38 2026-12-09] [retest due]

Still needs a live test: the `stopped` value. [not yet tested]

### Pitfalls

- A typo in `value` never matches and gives no warning. Fix: use only the four statuses. [validator 2026-12-18]
- Relying on `completed` only; a `stopped` event never completes. Fix: also check `stopped`. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `narrative-event-status` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`). The probe example drew the missing-reference warning above.
- Live play in large test worlds, Oct-Nov 2026 (the “Narrative events” article).
- Live play, private production test world (engine v38), Dec 8-9, 2026: restart and same-turn completion.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 steps 3-6: typed readers.
