# Companion component `DamageAffinities` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC.

## What it is

`DamageAffinities` lists the damage types a character takes more, less or no damage from. A creator puts it on an NPC type to give every NPC of that kind the same profile, or on a trait to give it to the player character. On alpha an NPC can carry its own. [official]

## Where it lives

- `initialGameState.entities.<id>.components.DamageAffinities`, next to `NPCType` or `Trait`. On alpha also next to `NPC`. [official]
- Values are damage types from `combatSettings.damageTypes`. [official]
- `NPC.type` links an NPC to its type. [official]

## Shape

The blank world's damage types: `piercing`, `slashing`, `bludgeoning`, `poisoning`, `fire`, `lightning`, `wind`, `water`, `arcane`, `light`, `dark`, `psychic`. [official]

Example (validated on prod, beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-23): [validator 2026-12-23]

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

One list alone, an empty component and no component at all also validate. [validator 2026-12-26]

## How it works in play

Not tested yet in this component form. Earlier evidence for the same values in the old fields: NPCs inherit their type's lists at runtime (combat logs read `x 0.50 (typeModifier)` for a resisted type), and an NPC-level immunity beats the type's resistance. The notes give immune 0, resisted 50% and vulnerable 150% (Beta, June 29, 2026). See How damage and healing are calculated. [not yet tested]

Not tested yet: any of the three lists on a trait; the 0 and 150% multipliers. [not yet tested]

## Pitfalls

- A wrong or capitalized damage type is only a warning, `game-state.invariant.invalid-reference`: "Invalid vulnerabilities "Piercing" at ... Allowed IDs: arcane, bludgeoning, dark, fire, light, lightning, piercing, poisoning, psychic, slashing, water, wind." Write the values in lowercase and read the warnings. [validator 2026-12-26]
- Lists left inside `NPCType` or `Trait` (the old shape) are only a `game-state.schema.unknown-field` warning ("may have no effect"). The world validates and publishes, so the profile can be lost without an error. [validator 2026-12-26]
- The validator does not object to one damage type in all three lists. [validator 2026-12-26]
- A string instead of a list fails: "Expecting Array<string>". [validator 2026-12-26]
- On an item, location, story start or faction (and on an NPC on prod and beta) it fails with `game-state.invariant.spatial-edit`: "DamageAffinities.vulnerabilities is managed by the game for this entity." [validator 2026-12-26]

## Branch notes

- prod: since revision 24 and the December 22, 2026 patch notes (2.69.3): NPC types and traits. An NPC keeps `resistances` inside `NPC`, which validated with no warning. [patch note, untested]
- beta: revision 24, the same answers as prod to every probe. [validator 2026-12-26]
- alpha: first here (NPC types in the December 14 note, traits in the December 17 note). Since revision 30 (December 22) also on NPCs, where the old `NPC.resistances` draws an unknown-field warning. [validator 2026-12-26]
- Before that, prod and beta kept the lists inside `NPCType` (required) and `Trait` (optional). [validator 2026-12-26]

Evidence:
- `POST /validate`, Dec 23, 2026, prod and beta at v39 compatibility revision 24, alpha at revision 30 (`component_probes_1223.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, Dec 23, 2026: optional on `NPCType` and `Trait`; on `NPC` in alpha's only.
- Field survey, 2 worlds: `resistances` 197 and `vulnerabilities` 189 records on prod and beta, 291 and 219 on alpha.
- Patch notes: Alpha December 14 and 17, 2026; Production December 22, 2026, wiki changelog `prod/changelog.html#r-manual-c204e3a73bd5` (names and descriptions in their own sections; the older flat layout no longer saves).
