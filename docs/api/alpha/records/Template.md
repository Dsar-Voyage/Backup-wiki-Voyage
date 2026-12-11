# Companion component `Template` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-11 UTC.

## The rule

Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-11). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]

## What it is

`Template` is an empty marker on world definitions: records that define things the game later copies or instantiates (quests, traits, items, triggers, game modes ...). Downloaded worlds carry `"Template": {}` next to the record component. A creator sends it as `{}`. [official]

Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, prod, 2026-12-11). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator 2026-12-11]

## Where it lives

- `initialGameState.entities.<id>.components.Template`, value `{}`. [official]
- Present on 9,849 surveyed records. The agent guide marks these types as world definitions (they carry `Template`): `ItemDefinition`, `NPCType`, `Resource`, `Skill`, `Ability`, `StoryStart`, `GameMode`, `Trait`, `TraitCategory`, `PremadeCharacter`, `Quest`, `Arc`, `QuestTrigger`, `TriggerDefinition`, `NarrativeEvent`, `WorldVoice`. Not on `Realm`, `Region`, `Location`, `Area`, `Faction`, `NPC`, `WorldLore`, `Transform`, `Party`, `PlayerCharacter`. [survey]
- Its twin marker `Archived` (server managed, for hidden entities) is a different thing from a hidden location. [official]

## Shape

- No fields. Always `{}`. [validator 2026-12-11]
- Example: every world definition in the wiki's starter worlds, e.g. `"Template": {}` in the ability record (validated, all branches, 2026-12-08). [validator 2026-12-08]

## How it works in play

Not tested as a behavior. The validator behavior is documented: records of a definition type that lack `Template` fail as unowned entities (`game-state.invariant.unowned-entity`: "Entity ... is not a world record or listed by any owner") for `Quest`, `QuestTrigger`, `Trait`, `NarrativeEvent` and others; for `NarrativeEvent` the missing marker also makes the validator ask for `status` and `turnsActive`. `Skill` and `GameMode` records without `Template` still validated in the wiki probes, but the wiki advises keeping it on every definition. [not yet tested]

## Pitfalls

- Dropping `Template` on a quest, quest trigger, trait or event: unowned-entity error. [validator 2026-12-11]
- Do not add `Template` to `NPC`, `Location` and the like; they are not definitions. [not yet tested]

## Branch notes

- Same on all branches. [validator 2026-12-11]

Evidence:
- Official agent guide (component table, "Template for world definitions"), all branches, fetched Dec 8, 2026.
- Field survey: 9,849 `Template` records. Validator probes of empty Quest, QuestTrigger, Trait, NarrativeEvent (unowned-entity), Dec 8, 2026.
