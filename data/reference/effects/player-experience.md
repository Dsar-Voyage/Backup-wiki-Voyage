---
id: effect/player-experience
kind: effect
title: "player-experience"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-experience

## What it is

A trigger effect that adds, subtracts or sets the player's character XP. A creator uses it to reward story beats that the normal quest and combat XP do not cover.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md); the validator gives [`QuestTrigger`](../components/quest-trigger.md) the same list, and a quest's `onCompleteEffects` takes the same shapes. The XP curve it feeds is set by [`progressionSettings`](../settings/progression-settings.md).

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"player-experience"` |
| `operator` | enum | yes | `add`, `subtract`, `set` |
| `value` | number | yes | a number |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

The validator's type also lists a function (`<function1>`) as `value`; a world file can only send a number. No source says which players an effect reaches when `target` is left out.

```json
{ "type": "player-experience", "operator": "add", "value": 100 }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08); a starter-world trigger with `add` 300 validated at draft and publish on all three.

## How it works in play

Partly tested. In a Nov 2026 test world (v37), granting the XP with `player-experience` at tick 0 showed a single Level Up card, where a `player-level set` at the same moment showed 19 cards. the field notes' field notes list the effect as confirmed (v37, 2026-11-17). The XP bar counts XP inside the current level; the default curve is 1,000 XP for level 2 and 400 more per level after that.

- Tested (v38, prod, round 6, Dec 9, 2026): `add` 500 worked; `add` 600 crossed level 3 to 4, kept the remainder (514) and showed a Level Up card; `subtract` 800 from 514 stopped at 0 with no level lost; `set` 50 set the bar to 50 with no level change.

Not tested yet: `target`.

## Pitfalls

- The old field note "there is no XP effect on production (`player-xp` is rejected)" is still right about the name: `player-xp` is not a type. Use `player-experience`.
- `player-experience` is not a condition type; the validator rejects it there. Read levels with the `player-level` condition.
- Quest and event steps give about 150 to 190 XP each (September 2026 play); size trigger XP against that.
- Skills raised by a `player-skill` trigger give no character XP, so do not expect this effect to be implied.

## Branch notes

Same shape on prod, beta and alpha. the field notes' v37 field note (2026-11-12) that no XP effect existed on production predates the validator probe of 2026-12-08, which accepts `player-experience`; the wiki and the 2026-11-17 field note agree that it exists.

## Related

- [`player-level`](player-level.md), [`player-skill`](player-skill.md)
- [``player-level` condition`](../conditions/player-level.md)
- [`Levels, XP, abilities and resources`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)
- [``progressionSettings` setting`](../settings/progression-settings.md)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Levels, XP, abilities and resources": starter-world validation, draft and publish, Dec 8, 2026; Nov 2026 test world (one Level Up card).
- Field notes: "Trigger effects confirmed" (v37, Nov 17, 2026); the older note that `player-xp` is rejected.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 6.
