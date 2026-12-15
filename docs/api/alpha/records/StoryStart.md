# Record `StoryStart` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## StoryStart

### What it is

A story start is an opening a player picks when a game begins. It names the starting locations and areas, the guidance for the opening scene, and can add starting quests, party NPCs and items. It can also carry a fixed written opening. [official]

### Where it lives

- Entity with a `StoryStart` component plus `Template` (world definition). 112 surveyed. The blank world ships one, `Random`. [survey]
- Links: `locations`, `locationAreas`, `startingQuests`, `startingPartyNPCs`, `startingItems`; trait `unlockedBy` and `excludedBy` can name a story start id; the `story-start` condition checks which one a game began from. [official]
### Fields

- <a id="f-record-StoryStart-locationAreas"></a>`locationAreas` (array; required [validator]; seen in 117 surveyed records [survey])
- <a id="f-record-StoryStart-locations"></a>`locations` (array; required [validator]; seen in 117 surveyed records [survey]): Empty = chance (the `Random` start opened in an arbitrary region).
- <a id="f-record-StoryStart-storyStart"></a>`storyStart` (string; required [validator]; seen in 117 surveyed records [survey]): Guidance for the opening the AI writes.
- <a id="f-record-StoryStart-isDefault"></a>`isDefault` (boolean; optional; seen in 117 surveyed records [survey])
- <a id="f-record-StoryStart-questGenerationGuidance"></a>`questGenerationGuidance` (string; optional; seen in 116 surveyed records [survey])
- <a id="f-record-StoryStart-startingPartyNPCs"></a>`startingPartyNPCs` (array; optional; seen in 114 surveyed records [survey])
- <a id="f-record-StoryStart-startingQuests"></a>`startingQuests` (array; optional; seen in 115 surveyed records [survey])
- <a id="f-record-StoryStart-name"></a>`name` (string; optional)
- <a id="f-record-StoryStart-description"></a>`description` (string; optional)
- <a id="f-record-StoryStart-startingItems"></a>`startingItems` (`[{ item, quantity }]`; optional)
- <a id="f-record-StoryStart-authoredOpening"></a>`authoredOpening` (`{ text, sceneNPCs, locationOpenings? }`; optional): Replaces the generated opening with fixed prose; `locationOpenings` is `[{ location, text }]`.
- Required companion components: StoryStart requires Name.; StoryStart requires Description. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "strt0001": {
  "id": "strt0001",
  "components": {
   "StoryStart": {
    "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
    "locations": [
     "loc00001"
    ],
    "locationAreas": [
     "area0001"
    ],
    "startingQuests": [
     "ques0001"
    ],
    "startingPartyNPCs": [
     "npc00001"
    ]
   },
   "Template": {},
   "Name": {
    "name": "Arrival"
   },
   "Description": {
    "text": "You arrive in Gullhaven by boat."
   },
   "StartingItems": {
    "items": [
     {
      "item": "item0001",
      "quantity": 1
     }
    ]
   }
  }
 }
}
```

### Shape

A story start holds up to 8,000 characters at publish, 12,000 in a draft, counted over the whole record as compact JSON (`game-state.limit.story-start`); up to 101 starts. The name `Write Your Own` is reserved. Names in the `storyStart` text are placed into the start area before any trigger runs (field notes, v37). [tested v37] [retest due]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

```json
"strt0001": {
  "id": "strt0001",
  "components": {
    "StoryStart": {
      "name": "Arrival",
      "description": "You arrive in Gullhaven by boat.",
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"],
      "startingQuests": ["ques0001"],
      "startingPartyNPCs": ["npc00001"],
      "startingItems": [ { "item": "item0001", "quantity": 1 } ]
    },
    "Template": {}
  }
}
```

### How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): a quest whose `status` was `hidden` but which the story start listed in `startingQuests` was offered at the opening (the start wins). Items in `startingItems` arrived equipped. Oct 2026: a start with an empty `locations` list opened in an arbitrary region; a Nov 2026 test world showed 19 Level Up cards when `player-level` was set at tick 0 on one start (granting XP with `player-experience` showed one card). [tested prod v38 2026-12-09] [retest due]

Patch notes (not tested): authored openings are read as written and the whole party sees the same one (Prod Nov 19); `Write Your Own` shows only when the world defines it (Alpha Aug 19). [patch note, untested]

- Tested (v38, prod, round 6, Dec 9, 2026): a start with an `authoredOpening.text` and a `locationOpenings` entry for its location showed only the location opening; the default text did not appear, though it was in the game state. `startingPartyNPCs` (Lio) and `startingItems` (Healing Draught x3) arrived. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the `story-start` condition by id fired at tick 0; by name never. [tested prod v38 2026-12-09] [retest due]
- Round 6 (Dec 9, 2026) did not settle it: `isDefault`: the default start was listed second, after another start; preselection could not be read. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `isDefault` on the setup screen; `authoredOpening.text` without `locationOpenings`; a start's own `questGenerationGuidance`. [not yet tested]

### Pitfalls

- Broken ids in `locations`, `locationAreas`, `startingQuests`, `startingItems` are warnings only. [tested prod v38 2026-12-09] [retest due]
- If every location in a start is hidden, warning `game-state.invariant.invalid-choice`: it becomes hidden after the party leaves unless a trigger reveals it. Field notes: set hidden state with triggers on the first turn. [tested prod v38 2026-12-09] [retest due]
- The whole record counts toward 8,000 characters at publish. [tested prod v38 2026-12-09] [retest due]
- On v38, check `story-start` through typed triggers. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Same on all branches. Alpha place layout only changes how the referenced places are stored. [validator 2026-12-15]

Evidence:
- Validator: empty StoryStart, `authoredOpening` example, limits, Dec 8, 2026; blank-world `Random` start; survey 112 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (quests-and-arcs article); Oct and Nov 2026 test worlds.
- Patch notes: Beta Jun 18; Prod Aug 24, Aug 25, Nov 19; Alpha Aug 18, Aug 19, Nov 16, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 steps 0-1, M1 step 1: location opening shown, default text not; story-start by id at tick 0.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-15). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
