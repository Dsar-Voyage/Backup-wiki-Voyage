---
id: component/Resource
kind: component
title: "Resource"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# Resource

## What it is

A resource is a bar the character spends and recovers: health, mana, stamina. The blank world has one, `health`. Its id is what traits, requirements and triggers reference. One resource carries `isHealth`.

## Where it lives

- Entity with a `Resource` component plus `Template` (world definition; replaces the old `resourceSettings`). 7 surveyed. The blank world ships `health`.
- Referenced by `Trait.resources`, `Ability.requirements`, `ItemDefinition.bonuses`, effect and condition `player-resource`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `initialValue`, `maxValue` | number | yes | |
| `rechargeRate` | integer | yes | `0.5` fails ("Expecting Int"); a negative value validated. |
| `restRechargeMultiplier` | number | yes | `0` validated. |
| `color` | string | yes | Hex, e.g. `#ef4444`. |
| `gainPerLevel` | number | yes | |
| `isHealth` | boolean | no | Marks the health resource (5 of 7 surveyed). |
| `usageInstructions` | string | no (7 of 7) | AI guidance. |
| `description` | string | no | Player-facing help text. |

Blank-world `health`: `initialValue` and `maxValue` 80, `rechargeRate` 1, `restRechargeMultiplier` 1, `gainPerLevel` 10, `isHealth` true, about 800 characters of `usageInstructions`.

Example (a second resource, validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"res00001": {
  "id": "res00001",
  "components": {
    "Resource": {
      "name": "Mana", "initialValue": 20, "maxValue": 20, "rechargeRate": 1,
      "restRechargeMultiplier": 1, "color": "#3b82f6", "gainPerLevel": 5, "isHealth": false,
      "description": "Spent to cast spells.",
      "usageInstructions": "Casting a spell costs 2 to 8 Mana."
    },
    "Template": {}
  }
}
```

## How it works in play

Tested as a record in round 6 (below). Facts from tests that touched it: a "health keeps draining" report traced to the health resource's `usageInstructions` (test world, 2026); narrator-applied resource changes land after state-phase triggers (see [Trigger phases and same-turn order](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)); level-up grants `+10` max health per level in the Dec 8-9, 2026 prod v38 test, matching `gainPerLevel` 10. Test next: `rechargeRate`, `restRechargeMultiplier` on rest, a second resource bar.

Patch notes (not tested): description shows on an info icon (Prod Nov 9); a world update no longer changes resources in running games (Prod Dec 5); rest respects resources set not to recover (Beta Jun 4, field not named).

- Tested (v38, prod, round 6, Dec 9, 2026): a custom resource (Grit, max 20, `rechargeRate` 3, `restRechargeMultiplier` 0) showed as a second bar. Its starting value varied (5-11 by turn 0/1) and it rose by 3 each turn up to 20. `player-resource` `subtract` 5 took it 20 to 15. The rest multiplier was not settled: the narrator refused to let the character sleep.

## Pitfalls

- Ids are case-sensitive in references: `"resource": "Health"` warns `invalid-reference`, `"health"` is clean.
- Keep one `isHealth` resource and avoid ids that differ only in case (alpha fixed this Nov 13; prod/beta notes silent).
- Test changes in a new game: running games keep their old resources.
- A clamp on a narrator-changed resource belongs in the planning phase of the next turn.

## Branch notes

- Same on all branches. Alpha-only notes: health-bar styling follows the health flag (Nov 13), fewer broken bars on renames (Dec 1).

## Related

[`Trait` record](trait.md), [`Ability` record](ability.md), [`ItemDefinition` record](item-definition.md), [`Template` record](template.md), [`player-resource` effect](../effects/player-resource.md), [`player-resource` condition](../conditions/player-resource.md), [Levels, XP, abilities and resources](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)

## Evidence

- Validator probe of empty Resource, example validated, Dec 8, 2026; blank-world snapshot (`health`); survey 7 records.
- Wiki progression article ("Resources"); live level-up test Dec 8-9, 2026 (prod v38).
- Patch notes: Prod Nov 9, Nov 17, Dec 5; Alpha Nov 7, Nov 13, Dec 1; Beta Jun 4.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 1 and 8: second bar, rechargeRate.
