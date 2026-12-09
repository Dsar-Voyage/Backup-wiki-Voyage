---
id: effect/write-array
kind: effect
title: "write-array"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# write-array

## What it is

A trigger effect that stores or changes a list value under a key of your choosing. A creator uses it for lists of flags, names or ids that other triggers read with a `read-array` condition.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md); scripts can push it with `effects.push(...)`. The matching condition is [`read-array`](../conditions/read-array.md). The sibling storage effects are [`write-boolean`](write-boolean.md), [`write-number`](write-number.md) and [`write-string`](write-string.md).

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"write-array"` |
| `key` | string | yes | the storage key |
| `operator` | enum | yes | `set`, `add`, `remove` |
| `value` | string, number, boolean, or an array of those | yes | the item or the list |

```json
{ "type": "write-array", "key": "festivalOpened", "operator": "add", "value": "harbor" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): `add` "Salt" and 7 kept separate entries; `remove` "salt" removed only the lowercase entry; `set` ["rope","tar"] replaced the list. Reads are case-sensitive and type-sensitive (7 is not "7"). Same-turn readers did not see the write.

## Pitfalls

- A typed `write-boolean` is not visible to other triggers' conditions in the same turn; this has not been tested for arrays, so assume the same until a test says otherwise.
- Script `storage` arrays count toward the script isolate's object budget; many small arrays raised script kills (0.94 per turn at about 470 KB as small arrays vs 0.24 at about 600 KB as long strings). Pack storage into few objects.
- A script's direct `storage` write can be lost when a later script in the same phase is killed; a typed effect is not.

## Branch notes

Same shape on prod, beta and alpha.

## Related

- [`write-boolean`](write-boolean.md), [`write-number`](write-number.md), [`write-string`](write-string.md)
- [``read-array` condition`](../conditions/read-array.md)
- [`Trigger scripts: how they run and how they fail`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-scripts.html), [`Script kills and the object budget`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Script kills and the object budget" (isolate object count test, Oct 2026) and field notes.
- Live play of the effect itself: none.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 steps 2-6.
