---
id: component/NPCType
kind: component
title: "NPCType"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-25
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html
---
# NPCType

## What it is

An NPC type is a kind of character (Townsfolk, Sea Wraith). It gives every NPC of that kind a damage profile (vulnerabilities, resistances, immunities) and a default `successBonus`. Everything else about a character belongs on the NPC.

## Where it lives

- Entity with an `NPCType` component plus `Template` (world definition). Same on all branches. 99 surveyed.
- `NPC.type` holds the type's entity id. The `npc-type` condition checks an NPC's type by id.
- Damage types come from `combatSettings.damageTypes`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| [Name](name.md)`.name` | string | yes | Its own component. |
| [Description](description.md)`.text` | string | yes | Its own component. An empty string validated. 8,000 characters at publish, 12,000 in a draft (`game-state.limit.npc-type-description`). |
| [DamageAffinities](damage-affinities.md)`.vulnerabilities` | array of strings | no | Damage types, lowercase (`"Fire"` drew a warning listing `arcane`, `bludgeoning`, `dark`, `fire` ...). |
| `DamageAffinities.resistances` | array of strings | no | |
| `DamageAffinities.immunities` | array of strings | no | |
| `NPCType.successBonus` | number | no | Default for NPCs of this type; an NPC's own value overrides it (Prod Oct 19). |

`tier`, `level`, `faction`, `initialRelationship`, `basicInfo`, `hiddenInfo`, `gender`, `visualDescription`, `personality`, `damageModifier`, `damageReductionModifier` on `NPCType` all drew `game-state.schema.unknown-field` on every branch.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-25):

```json
"ntyp0001": {
  "id": "ntyp0001",
  "components": {
    "NPCType": { "successBonus": 3 },
    "Name": { "name": "Sea Wraith" },
    "Description": { "text": "Drowned sailors who walk the marsh at the Grey Tide." },
    "DamageAffinities": { "vulnerabilities": ["fire"], "resistances": ["water"], "immunities": ["poisoning"] },
    "Template": {}
  }
}
```

## How it works in play

Only partial live evidence: NPCs inherit their type's damage arrays at runtime (see [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html)). Sep 2026: an encounter NPC got a type the world did not define, and players saw location, faction and tier in the NPC popup, not the type. A December 2026 prod v38 run checked `npc-type` as a condition: it matched when the value was the type id (`ntyp0001`) and never with a name.

Not tested yet: damage effect of `vulnerabilities`/`resistances`/`immunities` values on a hit; `successBonus` default vs NPC override in a skill check.

- Round 6 (Dec 9, 2026) did not settle it: no fire or club hit landed on the golems, so vulnerability, resistance and `successBonus` were not seen. The NPC details panel shows no resistances or vulnerabilities.

## Pitfalls

- **Prod is stricter than beta and alpha.** On prod a record with no `Name` or no `Description` fails (`game-state.entity.invariant`, "NPCType requires Name."), and so does the old layout. On beta (revision 30) and alpha (revision 32) both validate, the old fields with only unknown-field warnings, so a name can be lost without an error.
- Damage lists left on `NPCType` are only unknown-field warnings on every branch, so the damage profile is lost without an error.
- Keep `successBonus` on `NPCType`. Beta and alpha also accept a `CombatModifiers` component here with no message, but no agent guide lists it for this type, and prod refuses it ("Unknown component: CombatModifiers").
- `NPC.type` with a name (`"Townsfolk"`) draws `game-state.invariant.invalid-reference` and lists the allowed ids. Use the id.
- `npc-type` condition with a name warns `references missing npc-types`; use the id.
- No effect changes an NPC's type.
- On converted v38 worlds an NPC and an NPC type with the same name got generated ids; link by id.

## Branch notes

- Production has used this layout since compatibility revision 24 (December 22, 2026). Alpha moved first (December 14). Rollout: record-names-in-components.
- Same fields on prod, beta, alpha. Patch notes: narrator-created NPCs use the world's types (Prod Aug 24); `npc-type` condition value is a type key (Prod Sep 28).

## Related

[`NPC` record](npc.md), [`Template` record](template.md), [`npc-type` condition](../conditions/npc-type.md), [`combatSettings` setting](../settings/combat-settings.md), [How damage and healing are calculated](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/combat-damage.html), [Skill checks, success tiers and skills](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/skill-checks.html), [Factions, NPC types, lore and relationships](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html)

## Evidence

- Validator probe of empty NPCType (all branches) and starter world cases, Dec 8, 2026; survey 99 records.
- Live play: Sep 2026 play; Dec 8-9, 2026 prod v38 `npc-type` condition test (trigger-phases article).
- Patch notes: Prod Aug 24, Sep 28, Oct 19, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 1, 5, 6 (not settled).
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Patch note for the component layout: [Alpha] December 14th, 2026 (wiki changelog `alpha/changelog.html#r-manual-eb776cf4d3a9`).
