---
id: component/CombatModifiers
kind: component
title: "CombatModifiers"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-26
published_because: [official, patch-note]
---
# CombatModifiers

## What it is

`CombatModifiers` holds an NPC's own combat tuning: a bonus to its rolls and small changes to the damage it deals and takes.

## Where it lives

On an NPC entity, beside `NPC` and `Name`, on beta and alpha. It replaces `NPC.successBonus`, `NPC.damageModifier` and `NPC.damageReductionModifier`. The full field table is in [`NPC` record](npc.md).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `successBonus` | number | no | Overrides the `successBonus` of the NPC's type. |
| `damageModifier` | number | no | Damage the NPC deals. No range is checked (0 and -1 validate). |
| `damageReductionModifier` | number | no | Damage the NPC shrugs off. No range is checked (2 and -1 validate). |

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

Not tested yet in this component form. On prod the same values were small nudges, not multipliers: `damageModifier` 2 logged as x 1.02 and `damageReductionModifier` 0.5 as x 0.99 (see [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)).

## Pitfalls

- Do not read the damage values as multipliers. On prod a value of 2 gave 1.02, not double damage.
- Keep a type-wide bonus in `NPCType.successBonus`, not in this component on the type. See [`NPCType` record](npc-type.md).
- **The old field is lost without an error.** `NPC.successBonus` left on `NPC` draws only: "Unknown field 'successBonus' is not defined by the current GameState schema and may have no effect."
- An unknown field fails with `game-state.invariant.spatial-edit`: "CombatModifiers.zzz is managed by the game for this entity."
- Beta and alpha accept `CombatModifiers` on an NPC type, a premade, a trait and a location with no message. No source says it does anything there.

## Branch notes

- alpha: since compatibility revision 30 (December 22, 2026); the same at revision 32 on 2026-12-26.
- beta: at revision 30 since 2026-12-24, with no beta patch note imported. Same answers as alpha.
- prod (revision 24): not available. It fails with "Unknown component: CombatModifiers". Write the three fields on `NPC`.
- Rollout: npc-shared-components.

## Related

[`NPC` record](npc.md), [`NPCType` record](npc-type.md), [`DamageAffinities` record](damage-affinities.md), [`NPCScaling` record](npc-scaling.md), [Skill checks, success tiers and skills](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html)

## Evidence

- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`npc_probes_1226.py` and its per-branch result files, kept with the wiki tools). Every beta answer matched alpha's.
- Agent guides of all three branches, fetched Dec 26, 2026 UTC. Beta and alpha list this component as optional for `NPC`; prod does not list it.
- Patch note: [Alpha] December 22nd, 2026 (wiki changelog `alpha/changelog.html#r-manual-5182bfa56874`): gives Combat Modifiers its own group in the Studio NPC editor.
