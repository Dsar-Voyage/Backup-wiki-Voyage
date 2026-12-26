---
id: component/Level
kind: component
title: "Level"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-26
published_because: [official, patch-note]
---
# Level

## What it is

`Level` holds an NPC's level.

## Where it lives

On an NPC entity, beside `NPC` and `Name`, on beta and alpha. It replaces `NPC.level`. The full field table is in [`NPC` record](npc.md).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `level` | number | no | No range is checked: 0, -1, 2.5 and 1,000,000 all validate. |

An empty component validates. `null` and a string fail ("Expecting number").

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

Not tested yet in this component form. On prod, an NPC with no `level` gets its stats when it first appears, and no trigger effect changes an NPC's level (see [NPC records: what can change in play](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html)). NPCs the story creates take their level from [`NPCLevelRange` record](npc-level-range.md).

## Pitfalls

- Use a whole number of 1 or more. The validator does not catch a zero, negative or fractional level here, although it does in `NPCLevelRange`.
- **The old field is lost without an error.** `NPC.level` left on `NPC` draws only: "Unknown field 'level' is not defined by the current GameState schema and may have no effect."
- An unknown field fails with `game-state.invariant.spatial-edit`: "Level.zzz is managed by the game for this entity."
- Beta and alpha accept `Level` on an NPC type, a premade, a trait and a location with no message. No source says it does anything there.
- The agent guide lists this component as required for an NPC and says Voyage fills in required components you leave out when you create a record. The validator says nothing when it is missing, at draft or publish. What gets filled in has not been tested.

## Branch notes

- alpha: since compatibility revision 30 (December 22, 2026); the same at revision 32 on 2026-12-26.
- beta: at revision 30 since 2026-12-24, with no beta patch note imported. Same answers as alpha.
- prod (revision 24): keep the value in `NPC.level`. Prod knows a component named `Level`, so `Level` on an NPC draws no message there, but its agent guide does not list it for `NPC`, and no test shows that it sets the level.
- Rollout: npc-shared-components.

## Related

[`NPC` record](npc.md), [`NPCLevelRange` record](npc-level-range.md), [`NPCScaling` record](npc-scaling.md), [`Health` record](health.md), [`player-level` condition](../conditions/player-level.md) (the player's level, not an NPC's)

## Evidence

- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`npc_probes_1226.py` and its per-branch result files, kept with the wiki tools). Every beta answer matched alpha's.
- Agent guides of all three branches, fetched Dec 26, 2026 UTC. Beta and alpha list this component as required for `NPC`; prod does not list it.
- Patch note: [Alpha] December 22nd, 2026 (wiki changelog `alpha/changelog.html#r-manual-5182bfa56874`): moves NPC settings under `entities[id].components`; it does not name `Level`.
