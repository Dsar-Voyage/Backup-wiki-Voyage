---
id: component/NPCScaling
kind: component
title: "NPCScaling"
branches: [beta, alpha]
status: documented
tested: none
updated: 2026-12-26
published_because: [official, patch-note]
---
# NPCScaling

## What it is

`NPCScaling` says how strong an NPC is for its level: a tier and a health multiplier.

## Where it lives

On an NPC entity, beside `NPC` and `Name`, on beta and alpha. It replaces `NPC.tier` and `NPC.healthMultiplier`. The full field table is in [`NPC` record](npc.md).

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `tier` | string | no | `trivial`, `weak`, `average`, `strong`, `elite`, `boss` or `mythic`. |
| `healthMultiplier` | number | no | No range is checked: 0 and -1 validate. |

An empty component validates.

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

Not tested yet in this component form, and `healthMultiplier` has never been tested in either form. On prod, tier scaled health: `weak` 0.5 and `trivial` 0.15 were confirmed. No trigger effect changes an NPC's tier. Both are in [NPC records: what can change in play](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html).

## Pitfalls

- Any other tier, or `null`, is an error, `game-state.schema.invalid-value`: "Expecting one of: "trivial" "weak" "average" "strong" "elite" "boss" "mythic"".
- Keep `healthMultiplier` above 0. The validator does not catch 0 or a negative number.
- **The old field is lost without an error.** `NPC.tier` left on `NPC` draws only: "Unknown field 'tier' is not defined by the current GameState schema and may have no effect."
- An unknown field fails with `game-state.invariant.spatial-edit`: "NPCScaling.zzz is managed by the game for this entity."
- Beta and alpha accept `NPCScaling` on an NPC type, a premade, a trait and a location with no message. No source says it does anything there.
- The agent guide lists this component as required for an NPC and says Voyage fills in required components you leave out when you create a record. The validator says nothing when it is missing, at draft or publish. What gets filled in has not been tested.

## Branch notes

- alpha: since compatibility revision 30 (December 22, 2026); the same at revision 32 on 2026-12-26.
- beta: at revision 30 since 2026-12-24, with no beta patch note imported. Same answers as alpha.
- prod (revision 24): not available. It fails with "Unknown component: NPCScaling". Write `tier` and `healthMultiplier` on `NPC`.
- Rollout: npc-shared-components.

## Related

[`NPC` record](npc.md), [`Level` record](level.md), [`Health` record](health.md), [`CombatModifiers` record](combat-modifiers.md), [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)

## Evidence

- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`npc_probes_1226.py` and its per-branch result files, kept with the wiki tools). Every beta answer matched alpha's.
- Agent guides of all three branches, fetched Dec 26, 2026 UTC. Beta and alpha list this component as required for `NPC`; prod does not list it.
- Patch note: [Alpha] December 22nd, 2026 (wiki changelog `alpha/changelog.html#r-manual-5182bfa56874`): gives Scaling its own group in the Studio NPC editor.
