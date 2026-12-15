# Record `NPCType` (beta)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch beta, host https://api-beta.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## NPCType

### What it is

An NPC type is a kind of character (Townsfolk, Sea Wraith). It gives every NPC of that kind a damage profile (vulnerabilities, resistances, immunities) and a default `successBonus`. Everything else about a character belongs on the NPC. [official]

### Where it lives

- Entity with an `NPCType` component plus `Template` (world definition). Same on all branches. 99 surveyed. [survey]
- `NPC.type` holds the type's entity id. The `npc-type` condition checks an NPC's type by id. [official]
- Damage types come from `combatSettings.damageTypes`. [official]
### Fields

- <a id="f-record-NPCType-description"></a>`description` (string; required [validator]; seen in 99 surveyed records [survey]): An empty string validated. 8,000 characters at publish (`game-state.limit.npc-type-description`).
- <a id="f-record-NPCType-immunities"></a>`immunities` (array; required [validator]; seen in 99 surveyed records [survey])
- <a id="f-record-NPCType-name"></a>`name` (string; required [validator]; seen in 99 surveyed records [survey])
- <a id="f-record-NPCType-resistances"></a>`resistances` (array; required [validator]; seen in 99 surveyed records [survey])
- <a id="f-record-NPCType-vulnerabilities"></a>`vulnerabilities` (array; required [validator]; seen in 99 surveyed records [survey]): Damage types, lowercase (`"Fire"` drew a warning listing `arcane`, `bludgeoning`, `dark`, `fire` ...).
- <a id="f-record-NPCType-successBonus"></a>`successBonus` (number; optional): Default for NPCs of this type; an NPC's own value overrides it (Prod Oct 19).

Starter example (validated with the starter world) [validator]:

```json
{
 "ntyp0001": {
  "id": "ntyp0001",
  "components": {
   "NPCType": {
    "name": "Townsfolk",
    "description": "Ordinary people of the coast.",
    "vulnerabilities": [],
    "resistances": [],
    "immunities": []
   },
   "Template": {}
  }
 }
}
```

### Shape

`tier`, `level`, `faction`, `initialRelationship`, `basicInfo`, `hiddenInfo`, `gender`, `visualDescription`, `personality`, `damageModifier`, `damageReductionModifier` on `NPCType` all drew `game-state.schema.unknown-field` on every branch. [validator 2026-12-15]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

```json
"ntyp0001": {
  "id": "ntyp0001",
  "components": {
    "NPCType": {
      "name": "Sea Wraith",
      "description": "Drowned sailors who walk the marsh at the Grey Tide.",
      "vulnerabilities": ["fire"],
      "resistances": ["water"],
      "immunities": ["poisoning"],
      "successBonus": 3
    },
    "Template": {}
  }
}
```

### How it works in play

Only partial live evidence: NPCs inherit their type's damage arrays at runtime (see How damage and healing are calculated). Sep 2026: an encounter NPC got a type the world did not define, and players saw location, faction and tier in the NPC popup, not the type. A December 2026 prod v38 run checked `npc-type` as a condition: it matched when the value was the type id (`ntyp0001`) and never with a name. [not yet tested]

Not tested yet: damage effect of `vulnerabilities`/`resistances`/`immunities` values on a hit; `successBonus` default vs NPC override in a skill check. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: no fire or club hit landed on the golems, so vulnerability, resistance and `successBonus` were not seen. The NPC details panel shows no resistances or vulnerabilities. [tested 2026-12-09] [retest due]

### Pitfalls

- `NPC.type` with a name (`"Townsfolk"`) draws `game-state.invariant.invalid-reference` and lists the allowed ids. Use the id. [validator 2026-12-15]
- `npc-type` condition with a name warns `references missing npc-types`; use the id. [not yet tested]
- No effect changes an NPC's type. [not yet tested]
- On converted v38 worlds an NPC and an NPC type with the same name got generated ids; link by id. [not yet tested]

### Branch notes

- Identical on prod, beta, alpha. Patch notes: narrator-created NPCs use the world's types (Prod Aug 24); `npc-type` condition value is a type key (Prod Sep 28). [patch note, untested]

Evidence:
- Validator probe of empty NPCType (all branches) and starter world cases, Dec 8, 2026; survey 99 records.
- Live play: Sep 2026 play; Dec 8-9, 2026 prod v38 `npc-type` condition test (trigger-phases article).
- Patch notes: Prod Aug 24, Sep 28, Oct 19, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 1, 5, 6 (not settled).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, beta, 2026-12-15). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
