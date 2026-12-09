---
id: effect/player-abilities
kind: effect
title: "player-abilities"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-abilities

## What it is

A trigger effect that gives the player an ability or takes one away. A creator uses it to unlock a power at a story beat or a level, or to remove one after a curse or a loss.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md). The validator gives a [`QuestTrigger`](../components/quest-trigger.md) the same effect list, and a quest's `onCompleteEffects` takes the same shapes ([`Quest` record](../components/quest.md)). `value` is the id of an [`Ability`](../components/ability.md) record.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"player-abilities"` |
| `operator` | enum | yes | `add`, `remove` |
| `value` | string | yes | an Ability id |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

No source says which players an effect reaches when `target` is left out. It only matters with more than one player.

```json
{ "type": "player-abilities", "operator": "add", "value": "abil0001" }
```

Validated alone at the draft stage on prod, beta and alpha (probe 2026-12-08). A starter-world trigger with `"target": "satisfyingPlayers"` and a `player-level` condition validated at draft and publish on all three branches (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): `add` showed the ability unlocked with a Use button even with a `characterLevel` 10 requirement at level 1; no tier label. Use applied the ability's own bonus and showed its cooldown. `remove` took it off.

Not tested yet: `satisfyingPlayers` against `allPlayers` (multiplayer).

## Pitfalls

- A `value` that is not an Ability id is not an error. The validator warns `game-state.invariant.invalid-reference`; check the id yourself.
- `player-abilities` is not a condition type. The validator rejects it there (conditions for the player side are `player-level`, `skill-value`, `player-resource`, `player-traits`).
- JSON has no function type, so the `<function1>` value the validator lists for other `player-*` effects does not apply here (`value` is a plain string).

## Branch notes

Same shape on prod, beta and alpha. The patch notes say triggers can grant and remove abilities ([prod 2026-10-27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)), for all players or only players who meet the trigger's conditions ([alpha 2026-10-28](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1565176408903389375)).

## Related

- [``Ability` record`](../components/ability.md)
- [`player-level` effect](player-level.md), [`player-traits` effect](player-traits.md)
- [``player-level` condition`](../conditions/player-level.md)
- [`Levels, XP, abilities and resources`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026: shape, operators `add`/`remove`, optional `target`.
- Wiki article "Levels, XP, abilities and resources": starter-world records and triggers validated, draft and publish, all branches, Dec 8, 2026.
- Patch notes: prod Oct 27, 2026, alpha Oct 28, 2026 (see links above).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 5.
