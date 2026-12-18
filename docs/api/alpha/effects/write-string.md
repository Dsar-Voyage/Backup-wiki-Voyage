# Trigger effect `write-string` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## write-string

- <a id="f-effects-write-string-key"></a>`key`: string, required [validator]
- <a id="f-effects-write-string-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-write-string-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "write-string", "key": "festivalOpened", "operator": "set", "value": "harbor"}
```

### What it is

A trigger effect that stores a text value under a key of your choosing. A creator uses it to remember a name, a path or a state word that other triggers read with a `read-string` condition. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`, or pushed by a script. The matching condition is `read-string`. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

Limit: the `value` is counted as a JSON string with its quotes, so 100 characters, or 98 characters of text. 98 passed and 99 failed with `game-state.limit.trigger-item-value`; 200 passed in a draft. The check runs only at publish. [validator 2026-12-17]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): a written string read back next turn; reads are case-sensitive (exact, `contains` "Bell" and an anchored regex matched; lowercase did not). An unwritten key reads as "". Same-turn readers did not see the write. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A value over 98 characters passes a draft validation and fails at publish. Keep it short; store long text in script `storage` or use a `story` effect for prose. [validator 2026-12-17]
- An unwritten key reads as false (boolean) or 0 (number) in tests; what a `read-string` condition sees for an unwritten key was not tested. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape and limit on prod, beta and alpha. [validator 2026-12-17]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026; limit probe (98 / 99 / 200 in a draft), Dec 8, 2026.
- Wiki "Limits": `write-string` value row.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-3.
