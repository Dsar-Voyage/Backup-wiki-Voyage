# Trigger effect `write-number` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## write-number

- <a id="f-effects-write-number-key"></a>`key`: string, required [validator]
- <a id="f-effects-write-number-operator"></a>`operator`: `add` | `subtract` | `multiply` | `divide` | `set`, required [validator]
- <a id="f-effects-write-number-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "write-number", "key": "festivalOpened", "operator": "add", "value": 1}
```

### What it is

A trigger effect that stores or changes a number under a key of your choosing. A creator uses it for counters (rounds, days, steps) that other triggers read with a `read-number` condition. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`, or pushed by a script. The matching condition is `read-number`. [official]

### Shape

```json
{ "type": "write-number", "key": "round", "operator": "set", "value": 3 }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08; the probe example used `add` 1). The step-counter recipe in the wiki uses `set` with a `read-number equals` condition. [validator 2026-12-08]

### How it works in play

Tested (Oct-Dec 2026, about 50 test games of a multi-round event, plus date-tracking runs): a step counter advanced by one end-of-step trigger per step (`write-number set` to the next step) with a note trigger per step gated on `read-number equals`. A missing storage key reads as 0. Typed writes are not visible to same-turn conditions (see `write-boolean`). A script that must decide should write storage and also push the same `write-number` as an effect object; effect objects apply after all scripts. [tested prod v38 2026-12] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): `multiply` 2.5 took 10 to 25; `divide` 4 gave 6.25; `divide` by 0 left the key `null` with no error line, and readers stopped matching; `set` -3.5 then `add` 0.25 gave -3.25. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `divide` by 0 validates. [validator 2026-12-09]

### Pitfalls

- The counter moves on the next turn for other triggers' conditions, not the same turn. [tested prod v38 2026-12-09] [retest due]
- A script's direct storage write can be lost when a later script in the phase is killed; push the effect object too. [tested prod v38 2026-12-09] [retest due]
- Do not run narrator rules for multi-turn rosters; a counter plus per-step notes held where rules did not. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-23]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Trigger recipes" (step-counter recipe, about 50 test games, Nov 2026; date tracking Oct-Nov 2026).
- Field notes: "A missing storage key reads as 0 or false" (v37, Nov 17, 2026); effect objects vs storage writes (v36, v37); field notes counter patterns.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 4-7, probe P21.
