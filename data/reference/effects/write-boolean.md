---
id: effect/write-boolean
kind: effect
title: "write-boolean"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# write-boolean

## What it is

A trigger effect that stores a true or false flag under a key of your choosing. A creator uses it as a done flag or a switch that other triggers read with a `read-boolean` condition.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), in a [`NarrativeEvent`](../components/narrative-event.md)'s `onCompleteEffects` (the most common use there), or pushed by a script. The matching condition is [`read-boolean`](../conditions/read-boolean.md).

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"write-boolean"` |
| `key` | string | yes | the storage key |
| `operator` | enum | yes | `set`, `toggle` |
| `value` | boolean | no | `true` or `false` (used by `set`) |

```json
{ "type": "write-boolean", "key": "festivalOpened", "operator": "set", "value": true }
```

Validated alone at the draft stage on prod, beta and alpha; the wiki's trigger-builder and event examples validated at draft and publish on all three (2026-12-08).

## How it works in play

Tested (Nov-Dec 2026):

- A flag written with a typed `write-boolean` is not visible to other triggers' conditions in the same turn; a follow-up gated on it sees false (25-tester rounds on one event chain). A flag set by a script-based dispatcher did chain within the turn.
- A key nothing has written reads as false: `equals false` fired, `notEquals true` fired, `equals true` did not (Dec 2026, prod). The key does not appear in storage until something writes it.
- A typed `write-boolean` applies after all scripts, so a later script's storage write cannot overwrite it.
- Over the 10-effect cap, extra flags are dropped: a long skip that pushed one `write-boolean` per done flag lost every flag past the tenth.

- Tested (v38, prod, round 6, Dec 9, 2026): `toggle` on a never-written key gave true; a second toggle gave false. Same-turn readers did not see either.

## Pitfalls

- Do not gate a follow-up trigger on a flag written by its starter in the same turn. Gate it on the starter's conditions, or let it act next turn.
- Stay within 10 effects per trigger; write bulk flags to `storage` in a script instead.
- Event `onCompleteEffects` do not run when an event ends stopped instead of completed, so flags written there stay unset.
- Gate one-shot triggers with a `read-boolean ... equals false` condition and set the flag in the same run that does the work (recipe 7).

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`write-number`](write-number.md), [`write-string`](write-string.md), [`write-array`](write-array.md)
- [``read-boolean` condition`](../conditions/read-boolean.md)
- [``NarrativeEvent` record`](../components/narrative-event.md)
- [`Trigger phases and same-turn order`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html), [`Trigger recipes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026; trigger-builder and event examples validated at draft and publish.
- Wiki "Trigger phases" and "Trigger recipes": same-turn visibility, unwritten key tests (Nov-Dec 2026, prod and beta).
- Field notes and field notes: effect objects apply after scripts; 10-effect cap lost flags (v36, v37).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2, 4.
