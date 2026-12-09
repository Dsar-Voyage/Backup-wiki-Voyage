---
id: condition/npc-health
kind: condition
title: "npc-health"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# npc-health

## What it is

Compares an NPC's current health points. Use it to revive a downed companion, make a wounded enemy retreat, or end a fight.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-health"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required.

Minimal example (probed condition):

```json
{
  "type": "npc-health",
  "npc": "npc00001",
  "operator": "lessThan",
  "value": 20
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Tested (v38, prod, round 4, 2026-12-09): the revive-companion recipe (`npc-health` on `anyPartyNPC` `lessThanOrEqual 0`, then `npc-health` `set 10` on `satisfyingNPCs`) fired in the same turn a trigger set the companion's health to 0 and then to 10.
- Field notes (v37): NPC health is `(npcHealthPerLevel x level + npcMinHealth) x tier`, filled in at game start. Narrated wounds are often not in engine health, and the engine's heal can already refill the patient.
- A typed planning guard `npc-health anySceneNPC <= 0` then `set` works (field notes). Prod Oct 19, 2026 fixed companions shown as Near Death after a trigger healed them the same turn.

- Tested (v38, prod, round 6, Dec 9, 2026): `value` is hit points: a weak level 3 golem had 51, a trivial one 15 (tier multipliers 0.5 and 0.15). Fractions are kept (multiply 0.5 gave 25.5).

Still needs a live test: multiple NPCs matching at once.

## Pitfalls

- `satisfyingNPCs` without an `anySceneNPC` or `anyPartyNPC` condition: `game-state.invariant.trigger-npc-selector` ("uses satisfyingNPCs without an anySceneNPC or anyPartyNPC condition to select them.").
- Assuming narrated wounds change health. Fix: read health, not the prose.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).
- Patch note: alpha, Sep 15, 2026.

## Related

- [`NPC` record](../components/npc.md)
- [npc-health effect](../effects/npc-health.md)
- [`npc-in-party` condition](npc-in-party.md)
- [`npc-in-scene` condition](npc-in-scene.md)
- [endings-and-death](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-health` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), round 4, Dec 9, 2026: revive recipe (the “Trigger recipes” article recipe 11).
- Field notes (v37) health formula.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 1-4.
