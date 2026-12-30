# Companion component `Placement` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-30 UTC.

## What it is

`Placement` says where an NPC starts: the location and the area inside it. [official]

## Where it lives

On an NPC entity, beside `NPC` and `Name`, on beta and alpha. It replaces `NPC.currentLocation` and `NPC.currentArea`. The full field table is in `NPC` record. [official]

## Shape

Empty strings and an empty component validate. `null` and numbers fail ("Expecting string"). [validator 2026-12-27]

Example (validated on beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-26; it fails on prod): [validator 2026-12-26]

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

Not tested yet in this component form. With the prod fields, placing an NPC in the party's area did not by itself put them on the scene strip (see The scene strip and NPC placement (v38)). The effect `npc-placement` effect moves an NPC during play. [not yet tested]

## Pitfalls

- Bad ids are only warnings, `game-state.invariant.invalid-reference`: "Invalid currentLocation "zzz" at entities > npc00001 > components > Placement > currentLocation. Allowed IDs: Gullhaven (loc00001)." [validator 2026-12-27]
- A location with no area is a warning when that location has areas: "Choose one, or the NPC can be found anywhere in that location." [validator 2026-12-27]
- An area with no location is a warning too: "Invalid currentArea "area0002" ... No allowed IDs exist yet." Always set both. [validator 2026-12-27]
- Do not add a region. `currentRegion` fails with `game-state.invariant.spatial-edit`: "Placement.currentRegion is managed by the game for this entity." [validator 2026-12-27]
- Only NPCs may carry it. On an NPC type, premade, trait or location it fails: "Placement.currentLocation is managed by the game for this entity." [validator 2026-12-27]
- **The old field is lost without an error.** `NPC.currentLocation` left on `NPC` draws only: "Unknown field 'currentLocation' is not defined by the current GameState schema and may have no effect." [validator 2026-12-27]
- The agent guide lists this component as required for an NPC and says Voyage fills in required components you leave out when you create a record. The validator says nothing when it is missing, at draft or publish. What gets filled in has not been tested. [not yet tested]

## Branch notes

- alpha: since compatibility revision 30 (December 22, 2026); the same at revision 32 on 2026-12-26. [validator 2026-12-26]
- beta: at revision 30 since 2026-12-24, with no beta patch note imported. Same answers as alpha. [patch note, untested]
- prod (revision 24): not available. It fails with "Unknown component: Placement". Write `currentLocation` and `currentArea` on `NPC`. [validator 2026-12-27]
- Rollout: npc-shared-components. [validator 2026-12-27]

Evidence:
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`npc_probes_1226.py` and its per-branch result files, kept with the wiki tools). Every beta answer matched alpha's.
- Agent guides of all three branches, fetched Dec 26, 2026 UTC. Beta and alpha list this component as required for `NPC`; prod does not list it.
- Patch note: [Alpha] December 22nd, 2026 (wiki changelog `alpha/changelog.html#r-manual-5182bfa56874`): groups location and area under Placement in the Studio NPC editor.
