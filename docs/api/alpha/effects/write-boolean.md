# Trigger effect `write-boolean` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-19 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## write-boolean

- <a id="f-effects-write-boolean-key"></a>`key`: string, required [validator]
- <a id="f-effects-write-boolean-operator"></a>`operator`: `set` | `toggle`, required [validator]
- <a id="f-effects-write-boolean-value"></a>`value`: boolean, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "write-boolean", "key": "festivalOpened", "operator": "set", "value": true}
```

### What it is

A trigger effect that stores a true or false flag under a key of your choosing. A creator uses it as a done flag or a switch that other triggers read with a `read-boolean` condition. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`, in a `NarrativeEvent`'s `onCompleteEffects` (the most common use there), or pushed by a script. The matching condition is `read-boolean`. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha; the wiki's trigger-builder and event examples validated at draft and publish on all three (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested (Nov-Dec 2026): [tested prod v38 2026-12] [retest due]

- A flag written with a typed `write-boolean` is not visible to other triggers' conditions in the same turn; a follow-up gated on it sees false (25-tester rounds on one event chain). A flag set by a script-based dispatcher did chain within the turn. [tested prod v38 2026-12-09] [retest due]
- A key nothing has written reads as false: `equals false` fired, `notEquals true` fired, `equals true` did not (Dec 2026, prod). The key does not appear in storage until something writes it. [tested prod v38 2026-12] [retest due]
- A typed `write-boolean` applies after all scripts, so a later script's storage write cannot overwrite it. [tested prod v38 2026-12-09] [retest due]
- Over the 10-effect cap, extra flags are dropped: a long skip that pushed one `write-boolean` per done flag lost every flag past the tenth. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `toggle` on a never-written key gave true; a second toggle gave false. Same-turn readers did not see either. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Do not gate a follow-up trigger on a flag written by its starter in the same turn. Gate it on the starter's conditions, or let it act next turn. [tested prod v38 2026-12-09] [retest due]
- Stay within 10 effects per trigger; write bulk flags to `storage` in a script instead. [tested prod v38 2026-12-09] [retest due]
- Event `onCompleteEffects` do not run when an event ends stopped instead of completed, so flags written there stay unset. [tested prod v38 2026-12-09] [retest due]
- Gate one-shot triggers with a `read-boolean ... equals false` condition and set the flag in the same run that does the work (recipe 7). [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-19]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026; trigger-builder and event examples validated at draft and publish.
- Wiki "Trigger phases" and "Trigger recipes": same-turn visibility, unwritten key tests (Nov-Dec 2026, prod and beta).
- Field notes and field notes: effect objects apply after scripts; 10-effect cap lost flags (v36, v37).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2, 4.
