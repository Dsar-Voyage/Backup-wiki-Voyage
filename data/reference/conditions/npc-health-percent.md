---
id: condition/npc-health-percent
kind: condition
title: "npc-health-percent"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html
---
# npc-health-percent

## What it is

Compares an NPC's health as a percent of its maximum. Use it for "below half health" behavior that must scale with level.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)).

## Shape

- `type`: `"npc-health-percent"`.
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`).
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required.
- `value`: number, required. The probed example uses 50. Whether the scale is 0-100 is inferred from that example; it is not verified.

Minimal example (probed condition):

```json
{
  "type": "npc-health-percent",
  "npc": "npc00001",
  "operator": "lessThan",
  "value": 50
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested yet. Test: damage an NPC to a known fraction and check `lessThan 50` fires, and whether 0.5 or 50 is the right scale.

- Tested (v38, prod, round 6, Dec 9, 2026): the scale is 0-100: `equals` 100 at full health, `<= 50` at half, `> 1` in both; `<= 0.5` and `equals 1` never matched.

## Pitfalls

- A percent versus fraction mistake would make the condition never or always match. Fix: test the scale before relying on it.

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

- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-health-percent` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 2-3: 0-100 scale.
