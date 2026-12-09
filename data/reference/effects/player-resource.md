---
id: effect/player-resource
kind: effect
title: "player-resource"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-resource

## What it is

A trigger effect that changes the player's current value of a resource such as health, stamina or mana. A creator uses it for healing, costs and refills that the narrator does not handle.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md); the validator gives [`QuestTrigger`](../components/quest-trigger.md) the same list, and a quest's `onCompleteEffects` takes the same shapes. `resource` is the id of a [`Resource`](../components/resource.md) record; the blank world has one, `health`.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"player-resource"` |
| `resource` | string | yes | a Resource id |
| `operator` | enum | yes | `add`, `subtract`, `multiply`, `divide`, `set` |
| `value` | number | yes | a number |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

```json
{ "type": "player-resource", "resource": "health", "operator": "add", "value": 15 }
```

The probe example with `"resource": "stamina"` validated at draft on prod, beta and alpha but with the warning `game-state.invariant.invalid-reference`: `triggerDefinitions.trig0001 references missing resources "stamina".` The `health` form (id of the blank world's resource) validated clean in the wiki's starter-world check at draft and publish on all three (2026-12-08).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): health `set` 40; `add` 100 stopped at the max (80); `multiply` 0.5 gave 40; `divide` 4 gave 10. A custom resource `subtract` 5 took 20 to 15. Health regenerated +1 per turn.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): health `set` 500 validates (no cap check).

Not tested yet: multiplayer `target`.

Related live facts: narrator-applied resource changes land after state-phase triggers, so a clamp belongs in the planning phase of the next turn (wiki, [Same-turn order and resource clamps]). A `player-resource` check from a script can return an object keyed by player instead of a number (v37, 2026-11-24). A resource's `gainPerLevel` also raises its current value on level-up.

## Pitfalls

- Resource ids are case-sensitive in references: `"Health"` validates but warns `invalid-reference` ("references missing resources"); `"health"` is clean.
- A "health keeps draining" report was traced in one world to the health resource's `usageInstructions`, not to a trigger; read that text first when a resource moves unexpectedly.
- `value` is a number only; `multiply` and `divide` exist for this effect but not for `player-level`.
- A world update does not change resources in games already running, so test in a new game.

## Branch notes

Same shape on prod, beta and alpha. Alpha-only fixes announced in notes: health-bar styling follows `isHealth`, and ids that differ only in capitalization no longer mix up bonuses or recharging ([alpha 2026-11-13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)); neither is in the stored prod or beta notes.

## Related

- [``Resource` record`](../components/resource.md)
- [``player-resource` condition`](../conditions/player-resource.md)
- [`player-level`](player-level.md)
- [`Levels, XP, abilities and resources`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)
- [`Trigger phases and same-turn order`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026, including the `invalid-reference` warning.
- Wiki "Levels, XP, abilities and resources": starter-world triggers validated at draft and publish, Dec 8, 2026; case-sensitivity probe.
- Field notes: object-keyed check (v37, Nov 24, 2026), `gainPerLevel` note.
- Live play of the effect itself: none.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 7-8, probe P21.
