---
id: condition/narrative-event-status
kind: condition
title: "narrative-event-status"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-10 prod v37
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrative-events.html
---
# narrative-event-status

## What it is

Compares the status of a narrative event. Use it to chain events, close stopped events, or run follow-ups after an event ends.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). References `NarrativeEvent` entities (see [`NarrativeEvent` record](../components/narrative-event.md)).

## Shape

- `type`: `"narrative-event-status"`.
- `eventId`: string, required. A narrative event id (probed example `evnt0001`). A missing event is a reference warning (the probe example warned `references missing narrative-events "evnt0001"`).
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. One of `inactive`, `active`, `stopped`, `completed`. The validator does not check the value: `"finished"` validated and never matches.

Minimal example (probed condition):

```json
{
  "type": "narrative-event-status",
  "eventId": "evnt0001",
  "operator": "equals",
  "value": "active"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. It drew the warning `game-state.invariant.invalid-reference`: the trigger references missing narrative-events "evnt0001" (the example ids do not exist in the probe world).

## How it works in play

- Tested (v37 and v38): an event can end `stopped` instead of `completed` when the engine judges the player turned away; a stopped event skips `onCompleteEffects`, so flags they write are never set. Handle `stopped` with a settle trigger (field notes, v37, 2026-10-24).
- Tested (v38, prod, Dec 8-9, 2026): a recurring trigger restarted a completed event; a one-time trigger did not (it logged applied, status stayed completed). An event whose completion check reads the story can finish on the turn it starts.

- Tested (v38, prod, round 6, Dec 9, 2026): `active`, `inactive` and `completed` matched as expected. A reader sees the state from before that turn's event changes (on a start turn it still read `inactive`).

Still needs a live test: the `stopped` value.

## Pitfalls

- A typo in `value` never matches and gives no warning. Fix: use only the four statuses.
- Relying on `completed` only; a `stopped` event never completes. Fix: also check `stopped`.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [`narrative-event-start` effect](../effects/narrative-event-start.md)
- [`NarrativeEvent` record](../components/narrative-event.md)
- [narrative-events](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrative-events.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `narrative-event-status` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`). The probe example drew the missing-reference warning above.
- Live play in large test worlds, Oct-Nov 2026 (the “Narrative events” article).
- Live play, private production test world (engine v38), Dec 8-9, 2026: restart and same-turn completion.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 steps 3-6: typed readers.
