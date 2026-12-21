# Trigger effect `write-array` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## write-array

- <a id="f-effects-write-array-key"></a>`key`: string, required [validator]
- <a id="f-effects-write-array-operator"></a>`operator`: `set` | `add` | `remove`, required [validator]
- <a id="f-effects-write-array-value"></a>`value`: any, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "write-array", "key": "festivalOpened", "operator": "add", "value": "harbor"}
```

### What it is

A trigger effect that stores or changes a list value under a key of your choosing. A creator uses it for lists of flags, names or ids that other triggers read with a `read-array` condition. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; scripts can push it with `effects.push(...)`. The matching condition is `read-array`. The sibling storage effects are `write-boolean`, `write-number` and `write-string`. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): `add` "Salt" and 7 kept separate entries; `remove` "salt" removed only the lowercase entry; `set` ["rope","tar"] replaced the list. Reads are case-sensitive and type-sensitive (7 is not "7"). Same-turn readers did not see the write. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A typed `write-boolean` is not visible to other triggers' conditions in the same turn; this has not been tested for arrays, so assume the same until a test says otherwise. [tested prod v38 2026-12-09] [retest due]
- Script `storage` arrays count toward the script isolate's object budget; many small arrays raised script kills (0.94 per turn at about 470 KB as small arrays vs 0.24 at about 600 KB as long strings). Pack storage into few objects. [tested prod v38 2026-12-09] [retest due]
- A script's direct `storage` write can be lost when a later script in the same phase is killed; a typed effect is not. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. [validator 2026-12-21]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Script kills and the object budget" (isolate object count test, Oct 2026) and field notes.
- Live play of the effect itself: none.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-6.
