---
id: effect/write-number
kind: effect
title: "write-number"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# write-number

## What it is

A trigger effect that stores or changes a number under a key of your choosing. A creator uses it for counters (rounds, days, steps) that other triggers read with a `read-number` condition.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), or pushed by a script. The matching condition is [`read-number`](../conditions/read-number.md).

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"write-number"` |
| `key` | string | yes | the storage key |
| `operator` | enum | yes | `add`, `subtract`, `multiply`, `divide`, `set` |
| `value` | number | yes | a number |

```json
{ "type": "write-number", "key": "round", "operator": "set", "value": 3 }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08; the probe example used `add` 1). The step-counter recipe in the wiki uses `set` with a `read-number equals` condition.

## How it works in play

Tested (Oct-Dec 2026, about 50 test games of a multi-round event, plus date-tracking runs): a step counter advanced by one end-of-step trigger per step (`write-number set` to the next step) with a note trigger per step gated on `read-number equals`. A missing storage key reads as 0. Typed writes are not visible to same-turn conditions (see [`write-boolean`](write-boolean.md)). A script that must decide should write storage and also push the same `write-number` as an effect object; effect objects apply after all scripts.

- Tested (v38, prod, round 6, Dec 9, 2026): `multiply` 2.5 took 10 to 25; `divide` 4 gave 6.25; `divide` by 0 left the key `null` with no error line, and readers stopped matching; `set` -3.5 then `add` 0.25 gave -3.25.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `divide` by 0 validates.

## Pitfalls

- The counter moves on the next turn for other triggers' conditions, not the same turn.
- A script's direct storage write can be lost when a later script in the phase is killed; push the effect object too.
- Do not run narrator rules for multi-turn rosters; a counter plus per-step notes held where rules did not.

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`write-boolean`](write-boolean.md), [`write-string`](write-string.md), [`write-array`](write-array.md)
- [``read-number` condition`](../conditions/read-number.md)
- [`Trigger recipes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html), [`Trigger scripts: how they run and how they fail`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-scripts.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Trigger recipes" (step-counter recipe, about 50 test games, Nov 2026; date tracking Oct-Nov 2026).
- Field notes: "A missing storage key reads as 0 or false" (v37, Nov 17, 2026); effect objects vs storage writes (v36, v37); field notes counter patterns.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 4-7, probe P21.
