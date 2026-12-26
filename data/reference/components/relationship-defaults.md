---
id: component/RelationshipDefaults
kind: component
title: "RelationshipDefaults"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-26
published_because: [official, patch-note]
---
# RelationshipDefaults

## What it is

`RelationshipDefaults` sets how an NPC feels about the player at the start.

## Where it lives

On an NPC entity, beside `NPC` and `Name`, on beta and alpha. It replaces `NPC.initialRelationship`. The full field table is in [`NPC` record](npc.md).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `initialRelationship` | number | yes | -100 to 100. Fractions such as 1.5 validate. |

To let the AI pick the starting value, leave out the whole component. An empty `RelationshipDefaults` fails: "Expecting number at ... initialRelationship but instead got: undefined".

Example (validated on beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-26; it fails on prod):

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": { "type": "ntyp0001", "factionId": "fact0001" },
    "Name": { "name": "Mara" },
    "Description": { "text": "The innkeeper." },
    "Placement": { "currentLocation": "loc00001", "currentArea": "area0002" },
    "Level": { "level": 5 },
    "Health": { "hpMax": 120, "hpCurrent": 120 },
    "NPCScaling": { "tier": "strong", "healthMultiplier": 1.5 },
    "CombatModifiers": { "successBonus": 5, "damageModifier": 1.2, "damageReductionModifier": 0.1 },
    "RelationshipDefaults": { "initialRelationship": 40 },
    "DetailGeneration": { "detailType": "basic" }
  }
}
```

## How it works in play

Not tested yet in this component form. By the prod patch note of September 14, a blank value lets the AI pick and an explicit 0 stays neutral (see [NPC records: what can change in play](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html)). The effect [`npc-relationship` effect](../effects/npc-relationship.md) changes the value in play.

## Pitfalls

- 101 and -101 fail with `game-state.invariant.npc-relationship-range`: "NPC "npc00001" relationship must stay within -100 to 100."
- `null` fails. "Blank" means no component at all.
- **The old field is lost without an error.** `NPC.initialRelationship` left on `NPC` draws only: "Unknown field 'initialRelationship' is not defined by the current GameState schema and may have no effect."
- An unknown field fails with `game-state.invariant.spatial-edit`: "RelationshipDefaults.zzz is managed by the game for this entity."
- Beta and alpha accept `RelationshipDefaults` on an NPC type, a premade, a trait and a location with no message. No source says it does anything there.

## Branch notes

- alpha: since compatibility revision 30 (December 22, 2026); the same at revision 32 on 2026-12-26.
- beta: at revision 30 since 2026-12-24, with no beta patch note imported. Same answers as alpha.
- prod (revision 24): keep the value in `NPC.initialRelationship`. Prod knows a component named `RelationshipDefaults`, so it draws no message on an NPC there, but its agent guide does not list it for `NPC`, prod does not check its range (101 passes), and no test shows that it sets the relationship.
- Rollout: npc-shared-components.

## Related

[`NPC` record](npc.md), [`npc-relationship` effect](../effects/npc-relationship.md), [`npc-relationship` condition](../conditions/npc-relationship.md), [`npc-relationship-stage` condition](../conditions/npc-relationship-stage.md)

## Evidence

- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`npc_probes_1226.py` and its per-branch result files, kept with the wiki tools). Every beta answer matched alpha's.
- Agent guides of all three branches, fetched Dec 26, 2026 UTC. Beta and alpha list this component as optional for `NPC`; prod does not list it.
- Patch note: [Alpha] December 22nd, 2026 (wiki changelog `alpha/changelog.html#r-manual-5182bfa56874`): names `RelationshipDefaults.initialRelationship` for the starting relationship.
