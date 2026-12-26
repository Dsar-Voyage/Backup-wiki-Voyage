---
id: effect/player-attribute
kind: effect
title: "player-attribute"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-attribute

## What it is

A trigger effect that raises, lowers or sets one of the player's attributes (strength and so on). A creator uses it for training rewards, curses or fixed builds.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md); the validator gives [`QuestTrigger`](../components/quest-trigger.md) the same list, and a quest's `onCompleteEffects` takes the same shapes. `attribute` names an attribute of the world.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"player-attribute"` |
| `operator` | enum | yes | `add`, `subtract`, `set` |
| `value` | number | yes | a number |
| `attribute` | string | yes | attribute name, for example `strength` |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

The validator's type also lists a function (`<function1>`) as `value`. JSON has no function type, so a world file can only use a number. No source says which players an effect reaches when `target` is left out.

```json
{ "type": "player-attribute", "operator": "add", "value": 1, "attribute": "strength" }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08); a starter-world trigger with the same effect validated at draft and publish on all three.

## How it works in play

Tested on prod, engine v38 (Dec 8-9, 2026): with `progressionSettings.maxAttributeValue` set to 20, a `set` of 40 gave 20. So the setting caps the value. (`maxAttributeValue` is separate from `attributeSettings.maxStartingAttribute`, which caps premade characters' starting attributes.)

- Tested (v38, prod, round 6, Dec 9, 2026): `add` 3 took strength 8 to 11 and `subtract` 2 took dexterity 8 to 6 on the sheet at once; the strength check modifier went from -5 to +2.

Not tested yet: interaction with attribute points the player already spent, and `target`.

## Pitfalls

- `player-attribute` is not a condition type; the validator rejects it there.
- A string or object `value` fails with `game-state.schema.invalid-value` (seen for `player-level`; the validator lists the same value type here).
- Do not rely on exceeding `maxAttributeValue`; the engine clamps (default 999).

## Branch notes

Same shape on prod, beta and alpha. The patch notes say progression triggers can change level, XP, existing skills or attributes, "including normal level-up rewards" ([prod 2026-09-14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)).

## Related

- [`player-skill`](player-skill.md), [`player-level`](player-level.md), [`player-resource`](player-resource.md)
- [`Levels, XP, abilities and resources`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)
- [``progressionSettings` setting`](../settings/progression-settings.md)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Levels, XP, abilities and resources": starter-world validation (draft and publish, Dec 8, 2026).
- Live play, private production test world, engine v38, Dec 8-9, 2026: `maxAttributeValue` 20 capped a `set` of 40.
- Patch note prod Sep 14, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 8.
