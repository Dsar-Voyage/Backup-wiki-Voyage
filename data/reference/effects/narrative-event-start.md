---
id: effect/narrative-event-start
kind: effect
title: "narrative-event-start"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrative-events.html
---
# narrative-event-start

## What it is

Starts a narrative event, a multi-turn scripted scene with beats for the narrator. Use it to launch the next event from a trigger, a quest or another event.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects, and in `onCompleteEffects` of a `Quest` or `NarrativeEvent`. `eventId` is a `NarrativeEvent` record id. Read progress with the `narrative-event-status` condition. No effect stops or completes an event.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"narrative-event-start"` |
| `eventId` | string | yes | `NarrativeEvent` id |

```json
{ "type": "narrative-event-start", "eventId": "evnt0001" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. On the bare starter world the probe example draws one warning because `evnt0001` does not exist; with the event added it validates cleanly. A full chain with events starting each other validated at the draft and publish stages on all three branches. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Live prod v38 test, Dec 8-9, 2026: a recurring trigger restarted a completed event; a one-time trigger did not. An event with a story completion check started and completed on the same turn (`turnsActive` 1 of 2).
- Large test worlds (Oct-Nov 2026): when the engine resumed events it re-ran only triggers whose typed effects held `narrative-event-start`; starts pushed by a trigger script were invisible to it. Give every scripted start a typed resume twin.
- A stopped event skipped its `onCompleteEffects`.
- Tested (v38, prod, round 6, Dec 9, 2026): two `narrative-event-start` effects in one trigger, fired while another event was running and completing, started neither (turnsActive 0, no card).
- Not tested yet: starting an event that is already running (the test event had completed on its start turn).

## Pitfalls

- **Missing event id:** warning `game-state.invariant.invalid-reference`, `references missing narrative-events "evnt0001"`. Check ids yourself.
- **Script-pushed starts** are not resumed by Voyage's auto-resume; use the typed effect.
- **A start that needs the party on site** misses players who are elsewhere; start the event wherever the player is for events they must attend.
- **No stop effect:** plan for a live event to finish.

## Branch notes

Same on prod, beta and alpha. Quest completion can launch follow-up quests or events (beta Sep 15, prod Sep 21, 2026).

## Related

- [`narrative-event-status` condition](../conditions/narrative-event-status.md)
- [`NarrativeEvent` component](../components/narrative-event.md)
- [Narrative events](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrative-events.html)
- [Trigger scripts](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-scripts.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes of `QuestTrigger`, event `onCompleteEffects`, bad ids, prod, beta, alpha, Dec 8, 2026 (the “Narrative events” article).
- Patch notes: beta Sep 15, prod Sep 21, 2026 (quests launch follow-ups).
- Live test: private production test world, engine v38, Dec 8-9, 2026 (recurring versus one-time restart; same-turn completion).
- Live test: large test worlds, Oct-Nov 2026; field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 steps 4-5.
