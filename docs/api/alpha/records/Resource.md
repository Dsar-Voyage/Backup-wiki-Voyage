# Record `Resource` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Resource

### What it is

A resource is a bar the character spends and recovers: health, mana, stamina. The blank world has one, `health`. Its id is what traits, requirements and triggers reference. One resource carries `isHealth`. [official]

### Where it lives

- Entity with a `Resource` component plus `Template` (world definition; replaces the old `resourceSettings`). 7 surveyed. The blank world ships `health`. [survey]
- Referenced by `Trait.resources`, `Ability.requirements`, `ItemDefinition.bonuses`, effect and condition `player-resource`. [official]
### Fields

- <a id="f-record-Resource-color"></a>`color` (string; required [validator]; seen in 7 surveyed records [survey]): Hex, e.g. `#ef4444`.
- <a id="f-record-Resource-gainPerLevel"></a>`gainPerLevel` (number; required [validator]; seen in 7 surveyed records [survey])
- <a id="f-record-Resource-initialValue"></a>`initialValue` (number; required [validator]; seen in 7 surveyed records [survey])
- <a id="f-record-Resource-maxValue"></a>`maxValue` (number; required [validator]; seen in 7 surveyed records [survey])
- <a id="f-record-Resource-rechargeRate"></a>`rechargeRate` (number; required [validator]; seen in 7 surveyed records [survey]): `0.5` fails ("Expecting Int"); a negative value validated.
- <a id="f-record-Resource-restRechargeMultiplier"></a>`restRechargeMultiplier` (number; required [validator]; seen in 7 surveyed records [survey]): `0` validated.
- <a id="f-record-Resource-isHealth"></a>`isHealth` (boolean; optional; seen in 5 surveyed records [survey]): Marks the health resource (5 of 7 surveyed).
- <a id="f-record-Resource-usageInstructions"></a>`usageInstructions` (string; optional; seen in 7 surveyed records [survey]): AI guidance.
- <a id="f-record-Resource-name"></a>`name` (string; optional)
- <a id="f-record-Resource-description"></a>`description` (string; optional): Player-facing help text.
- Required companion components: Resource requires Name. [validator]

### Shape

Blank-world `health`: `initialValue` and `maxValue` 80, `rechargeRate` 1, `restRechargeMultiplier` 1, `gainPerLevel` 10, `isHealth` true, about 800 characters of `usageInstructions`. [official]

Example (a second resource, validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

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

### How it works in play

Tested as a record in round 6 (below). Facts from tests that touched it: a "health keeps draining" report traced to the health resource's `usageInstructions` (test world, 2026); narrator-applied resource changes land after state-phase triggers (see Trigger phases and same-turn order); level-up grants `+10` max health per level in the Dec 8-9, 2026 prod v38 test, matching `gainPerLevel` 10. Test next: `rechargeRate`, `restRechargeMultiplier` on rest, a second resource bar. [tested prod v38 2026-12-09] [retest due]

Patch notes (not tested): description shows on an info icon (Prod Nov 9); a world update no longer changes resources in running games (Prod Dec 5); rest respects resources set not to recover (Beta Jun 4, field not named). [patch note, untested]

- Tested (v38, prod, round 6, Dec 9, 2026): a custom resource (Grit, max 20, `rechargeRate` 3, `restRechargeMultiplier` 0) showed as a second bar. Its starting value varied (5-11 by turn 0/1) and it rose by 3 each turn up to 20. `player-resource` `subtract` 5 took it 20 to 15. The rest multiplier was not settled: the narrator refused to let the character sleep. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Ids are case-sensitive in references: `"resource": "Health"` warns `invalid-reference`, `"health"` is clean. [validator 2026-12-17]
- Keep one `isHealth` resource and avoid ids that differ only in case (alpha fixed this Nov 13; prod/beta notes silent). [tested prod v38 2026-12-09] [retest due]
- Test changes in a new game: running games keep their old resources. [tested prod v38 2026-12-09] [retest due]
- A clamp on a narrator-changed resource belongs in the planning phase of the next turn. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Same on all branches. Alpha-only notes: health-bar styling follows the health flag (Nov 13), fewer broken bars on renames (Dec 1). [validator 2026-12-17]

Evidence:
- Validator probe of empty Resource, example validated, Dec 8, 2026; blank-world snapshot (`health`); survey 7 records.
- Wiki progression article ("Resources"); live level-up test Dec 8-9, 2026 (prod v38).
- Patch notes: Prod Nov 9, Nov 17, Dec 5; Alpha Nov 7, Nov 13, Dec 1; Beta Jun 4.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 1 and 8: second bar, rechargeRate.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-17). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
