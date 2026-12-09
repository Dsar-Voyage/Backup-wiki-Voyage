---
id: effect/write-string
kind: effect
title: "write-string"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# write-string

## What it is

A trigger effect that stores a text value under a key of your choosing. A creator uses it to remember a name, a path or a state word that other triggers read with a `read-string` condition.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), or pushed by a script. The matching condition is [`read-string`](../conditions/read-string.md).

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"write-string"` |
| `key` | string | yes | the storage key |
| `operator` | enum | yes | `set` |
| `value` | string | yes | the text, at most 98 characters at publish |

```json
{ "type": "write-string", "key": "festivalOpened", "operator": "set", "value": "harbor" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

Limit: the `value` is counted as a JSON string with its quotes, so 100 characters, or 98 characters of text. 98 passed and 99 failed with `game-state.limit.trigger-item-value`; 200 passed in a draft. The check runs only at publish.

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): a written string read back next turn; reads are case-sensitive (exact, `contains` "Bell" and an anchored regex matched; lowercase did not). An unwritten key reads as "". Same-turn readers did not see the write.

## Pitfalls

- A value over 98 characters passes a draft validation and fails at publish. Keep it short; store long text in script `storage` or use a [`story`](story.md) effect for prose.
- An unwritten key reads as false (boolean) or 0 (number) in tests; what a `read-string` condition sees for an unwritten key was not tested.

## Branch notes

Same shape and limit on prod, beta and alpha.

## Related

- [`write-boolean`](write-boolean.md), [`write-number`](write-number.md), [`write-array`](write-array.md)
- [``read-string` condition`](../conditions/read-string.md)
- [`Trigger recipes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026; limit probe (98 / 99 / 200 in a draft), Dec 8, 2026.
- Wiki "Limits": `write-string` value row.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-3.
