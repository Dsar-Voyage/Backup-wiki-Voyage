---
title: "Story starts and openings"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Validator probe of an empty StoryStart component and the blank world's Random start on prod, beta and alpha, fetched 2026-12-08"
  - "POST /validate on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: allowPlayerInput true, false and a string; a Write Your Own start with empty storyStart text; two starts with isDefault true; authoredOpening without sceneNPCs, with a missing NPC, with a locationOpenings entry outside locations, with empty text, and the full example on this page; a story-start setup trigger; a story-start condition naming a start by name; a start with empty locations"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 24, Aug 25, Sep 21, Sep 28, Oct 19, Nov 17, Nov 19), Beta (May 13, May 29, Jun 18, Jul 10, Aug 20), Alpha (Aug 18, Aug 19, Oct 14, Nov 16, Dec 7), 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: the setup screens in order, the opening as tick 0, a hidden quest listed in startingQuests offered at the opening, startingItems arriving equipped"
  - "Our field notes from test worlds on engine v37, Oct-Nov 2026: names in the opening text placed before triggers ran, a turn-0 random roll repeating across new games, loaders killed on the opening turn, a Random start opening in an arbitrary region"
  - "A November 2026 test world: player-level set at the opening showed 19 Level Up cards (see Levels, XP, abilities and resources)"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a start with a default text and a location opening showed only the location opening; story-start by id fired at tick 0, by name never; the default start was listed second"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the three starts on this page (the third with its trigger) validated at draft and publish on prod and beta with 0 errors and 0 warnings and failed on alpha (\"StoryStart requires Name.\", \"StoryStart requires Description.\"); the alpha versions with Name, Description and StartingItems validated on alpha with 0 errors and 0 warnings and failed on prod and beta (\"Expecting string at ...StoryStart...name\")"
summary: "What a story start holds, what happens between the player's last setup screen and their first turn, fixed openings, Write Your Own, per-start setup triggers and the mistakes that cost the most."
---
A story start is the opening a player picks before the game begins. It decides where the party wakes up, what the narrator is told about the first scene, and what the party starts with. You can also replace the generated opening with your own prose. This page covers the record, the order things happen at the start of a game, and what we have and have not seen work.

Traits, premade characters and the character creator are covered in [Character creation](character-creation.md). This page links there instead of repeating it.

## What a story start holds

A story start is an entity with a `StoryStart` component and `"Template": {}`, like every world definition ([StoryStart record](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/StoryStart.html)). The validator requires the first five fields below on all three branches. On alpha (compatibility revision 11, December 15, 2026), `name` and `description` live in the `Name` and `Description` components and `startingItems` in a `StartingItems` component; see [On alpha: Name, Description and StartingItems](#on-alpha-name-description-and-startingitems). Prod and beta (revision 9) keep them in `StoryStart`, as in the table and examples below.

| Field | Required | What the evidence says |
| --- | --- | --- |
| `name` | yes | Shown to the player. The name `Write Your Own` is reserved (see below). |
| `description` | yes | The one-line pitch on the Story Start screen. |
| `storyStart` | yes | Guidance for the opening the AI writes. The blank world's `Random` start uses it as instructions ("Generate a story start appropriate to the player's chosen traits ..."). An empty string validated in a `Write Your Own` start. |
| `locations` | yes | Location ids. An empty list validates; see [the pitfalls](#pitfalls). |
| `locationAreas` | yes | Area ids. |
| `startingQuests` | no | Quest ids offered at the opening. |
| `startingPartyNPCs` | no | NPC ids who start in the party. |
| `startingItems` | no | `[{ "item": id, "quantity": number }]`. |
| `isDefault` | no | A boolean. The blank world's `Random` start has `false`. |
| `questGenerationGuidance` | no | A string. No source says how it differs from the world-wide `storySettings.questGenerationGuidance`. |
| `authoredOpening` | no | A fixed opening; see [Fixed openings](#fixed-openings). |
| `allowPlayerInput` | no | A boolean; see [Write Your Own](#write-your-own-and-allowplayerinput). |

A world can have up to 101 story starts ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). One start can hold up to 8,000 characters at publish and 12,000 in a draft, and the validator counts the whole record as compact JSON, not only the `storyStart` text ([Beta, June 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1517269517967823010); details in [Limits](limits.md#text-fields)). Story starts are included when Voyage judges publishing moderation ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525261016592683159)).

Most bad ids in a start draw only a warning (`game-state.invariant.invalid-reference`), so the world still validates. The fixed opening is the exception, as shown below.

## Before the first turn

In live play on production (engine v38, December 2026), a new single-player game showed five setup screens in this order: Singleplayer or Multiplayer, Game Settings (the game mode), Story Start, Character (Custom or a premade), and Review. An October 2026 test showed the same order without the first screen. Players see your story starts in the order you set in Studio ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)), and pasting a whole world's JSON keeps the order you supplied ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)). Alpha added a setup overview that opens Story Start and Settings ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)), so expect these screens to change.

The chosen start can change the character creator. Traits can be unlocked or excluded by the selected start, and the options update when the player changes their start ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)). See [Designing traits](designing-traits.md#gating-by-story-start).

## What happens at the opening

Voyage does not publish a startup order. This is what our evidence shows, in the order a game runs. Each line says how we know it.

1. **The opening is turn 0.** In December 2026 tests on production, the opening scene was tick 0 and the first player action was tick 1. Studio AI Playtests also call the opening turn 0 and do not charge for it (official agent guide; see [Studio AI Playtests](ai-playtests.md)).
2. **Named people are placed first.** In our v37 test worlds, characters named in a start's text were placed into the start area before any trigger ran. We have not rechecked this on v38.
3. **The opening is written, or read as you wrote it.** Without `authoredOpening`, the AI writes the opening from the `storyStart` text and the `generateInitialStart` task (see [Writing the AI task instructions](writing-ai-instructions.md#generateinitialstart)). With it, players see your prose exactly as written, with no generation wait ([Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044); [Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). In a round 6 prod test (December 2026), a start with both a default `text` and a `locationOpenings` entry for its location showed only the location opening; the default `text` did not appear, though it was in the game state.
4. **Starting quests and items arrive.** A quest listed in `startingQuests` was offered at the opening even though its own `status` was `hidden`: the start wins ([Quests and story arcs](quests-and-arcs.md)). Items in `startingItems` arrived already equipped ([Items](items.md)). Starting companions placed in another area appear in the opening scene, according to [Beta, May 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1510036095545376889).
5. **Setup triggers run after the opening narration.** The notes say story-start conditions let you give each start its own resources, quests or other setup "after the opening narration" ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)). We have not timed this ourselves.

Two warnings from our tests belong here. A trigger gated on `game-tick` = 0 once failed to fire in a fresh game ([Time and the clock](time-and-clock.md#pitfalls)). And a `player-level` `set` at the opening showed 19 Level Up cards on one start, where `player-experience` showed one ([Levels, XP, abilities and resources](progression.md)). Check every start's first turn in a new game.

## Fixed openings

`authoredOpening` replaces the generated opening with your own text. Creators can write one default opening per start plus an opening for each starting location ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)). Everyone in the party sees the same text, and starts without one keep generating openings ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)).

| Field | Required | Validator answer, all three branches, draft and publish |
| --- | --- | --- |
| `text` | yes | An empty string validated. |
| `sceneNPCs` | yes | Leaving it out is an error, `game-state.schema.invalid-value` ("Expecting Array<string> ... sceneNPCs"). An empty list validated. A missing NPC id is an **error**: "Opening NPC "…" does not exist.", plus an `invalid-reference` warning. |
| `locationOpenings` | no | `[{ "location": id, "text": string }]`. A location that is not in the start's `locations` is an **error**: "Opening location "…" must be selected in Locations." |

Unlike most links in a start, these two are errors, so a broken fixed opening blocks both a draft save and a publish.

This start, with the starter world's records, validated at the draft and publish stages on prod, beta and alpha on 2026-12-09, and on prod and beta again on 2026-12-15 (alpha needs [its own shape](#on-alpha-name-description-and-startingitems)):

```json
"strt0002": {
  "id": "strt0002",
  "components": {
    "StoryStart": {
      "name": "Fixed opening",
      "description": "You arrive in Gullhaven by boat.",
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"],
      "startingPartyNPCs": ["npc00001"],
      "startingItems": [{ "item": "item0001", "quantity": 1 }],
      "isDefault": true,
      "questGenerationGuidance": "Start quests from harbor trouble.",
      "authoredOpening": {
        "text": "The ferry bumps the dock. Mara Venn waves from the pier.",
        "sceneNPCs": ["npc00001"],
        "locationOpenings": [
          { "location": "loc00001", "text": "Gulls scream over Gullhaven's stilts." }
        ]
      }
    },
    "Template": {}
  }
}
```

Validation shows the record is well formed. We have not yet played a fixed opening, so we can't say how `sceneNPCs` and `locationOpenings` look on screen, or whether the `storyStart` text is still used when a fixed opening is present.

## Write Your Own and allowPlayerInput

A start named `Write Your Own` lets the host type their own opening instructions, up to 8,000 characters, and pick a starting location when the start lists more than one ([Prod, August 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541504917217484951)). Games show it only when the world defines it; worlds with no story starts fall back to Quick Play, and new Studio worlds include the option by default ([Alpha, August 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539765243918684195)). The blank world made through the API has only the `Random` start.

The alpha note of [August 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539402429798293524) adds that creators customize this start by defining a story start named `Write Your Own`, that its `locations` supply the location `name` and `basicInfo` values, and that `allowPlayerInput` "is applied automatically". The validator knows the field on all three branches: `true` and `false` validated with no warning, and a string failed with "Expecting boolean". No source says what `allowPlayerInput` does on a start with another name, and we have not tested it.

This minimal start validated at the draft and publish stages on prod, beta and alpha on 2026-12-09, and on prod and beta again on 2026-12-15:

```json
"strt0003": {
  "id": "strt0003",
  "components": {
    "StoryStart": {
      "name": "Write Your Own",
      "description": "Describe your own opening.",
      "storyStart": "",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"]
    },
    "Template": {}
  }
}
```

An unfinished Write Your Own opening in an official public lobby no longer replaces the last valid shared opening ([Alpha, September 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1554678793690550272)).

## The default start

`isDefault` marks the default start. Studio keeps a default: deleting the default start from its open form now picks a new one ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). The validator does not: two starts with `isDefault: true` validated with no diagnostic on all three branches. Keep exactly one. What the setup screen does with the default is not settled: in one round 6 test, the default start was listed second, after another start, and we could not read whether it was preselected.

## Different setup for each start

Triggers can check which start a game began from with the [`story-start` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story-start) ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). Use the start's id. A start's name drew `game-state.invariant.invalid-reference` ("references missing story-starts") on all three branches.

This start and trigger validated at the draft and publish stages on prod, beta and alpha on 2026-12-09, and on prod and beta again on 2026-12-15. The trigger takes the starter item away, sets a flag other triggers can read, and adds a story note:

```json
"strt0004": {
  "id": "strt0004",
  "components": {
    "StoryStart": {
      "name": "Shipwrecked",
      "description": "You wash up on the docks with nothing.",
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"]
    },
    "Template": {}
  }
},
"trig0101": {
  "id": "trig0101",
  "components": {
    "TriggerDefinition": {
      "name": "Shipwrecked setup",
      "recurring": false,
      "conditions": [
        { "type": "story-start", "operator": "equals", "value": "strt0004" }
      ],
      "effects": [
        { "type": "item-remove", "item": "item0001", "quantity": 1 },
        { "type": "write-boolean", "key": "shipwrecked", "operator": "set", "value": true },
        { "type": "story", "instruction": "The player character lost everything in the wreck and owns nothing yet." }
      ]
    },
    "Template": {}
  }
}
```

Removing starting items once left broken "x0" or "x-1" stacks; that was fixed in [Beta, May 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1504211243676733490). In round 6 tests on prod (December 2026), a state-phase `story-start` trigger with the start's id fired at tick 0, the opening, in two different starts. The same trigger written with the start's name never fired.

Gating traits by start is often simpler than a trigger: a trait's `unlockedBy` and `excludedBy` accept story start ids. See [Designing traits](designing-traits.md#gating-by-story-start).

## On alpha: Name, Description and StartingItems

On December 15, 2026 alpha's agent guide and validator (compatibility revision 11) wanted a story start's name in `Name.name`, its description in `Description.text` and its starting items in `StartingItems.items`. Every other field stays in `StoryStart`. The three starts above failed on alpha with "StoryStart requires Name." and "StoryStart requires Description." (`game-state.entity.invariant`) plus unknown-field warnings. These alpha versions validated on alpha at the draft and publish stages with 0 errors and 0 warnings (the third together with the trigger `trig0101` above, unchanged), and failed on prod and beta, where `StoryStart` still requires `name` and `description`:

```json
"strt0002": {
  "id": "strt0002",
  "components": {
    "StoryStart": {
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"],
      "startingPartyNPCs": ["npc00001"],
      "isDefault": true,
      "questGenerationGuidance": "Start quests from harbor trouble.",
      "authoredOpening": {
        "text": "The ferry bumps the dock. Mara Venn waves from the pier.",
        "sceneNPCs": ["npc00001"],
        "locationOpenings": [
          { "location": "loc00001", "text": "Gulls scream over Gullhaven's stilts." }
        ]
      }
    },
    "Name": { "name": "Fixed opening" },
    "Description": { "text": "You arrive in Gullhaven by boat." },
    "StartingItems": { "items": [{ "item": "item0001", "quantity": 1 }] },
    "Template": {}
  }
},
"strt0003": {
  "id": "strt0003",
  "components": {
    "StoryStart": {
      "storyStart": "",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"]
    },
    "Name": { "name": "Write Your Own" },
    "Description": { "text": "Describe your own opening." },
    "Template": {}
  }
},
"strt0004": {
  "id": "strt0004",
  "components": {
    "StoryStart": {
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"]
    },
    "Name": { "name": "Shipwrecked" },
    "Description": { "text": "You wash up on the docks with nothing." },
    "Template": {}
  }
}
```

Validation shows these records are well formed. We have not played a start in this shape on alpha. The blank world's `Random` start reads the same way on alpha. See [Record names live in Name and Description](save-a-world.md#record-names-live-in-name-and-description) for the other records that moved.

## Premade characters and the start

Premade characters are picked on the Character screen, after the story start. Their fields, the attribute cap and the save order are in [Character creation](character-creation.md#premadecharacter). Two facts matter for openings:

- A premade with `replacesNpc` left no NPC of that name in the game in a December 2026 prod test, so the opening could not show both.
- Starting companions come from the start's `startingPartyNPCs`, not from the character: the premade record has no party field.

## Opening variety

A generated opening differs from game to game. A fixed opening is the same every time by design. If you want variety at the start, our evidence points to these traps:

- **Random rolls repeat at turn 0.** In a v37 test world, a once-per-game `Math.random()` roll on the opening turn gave the same value in three new games of the same start. Rolling a few turns in, mixed with the story text, gave different results.
- **Heavy scripts on the opening turn get killed.** Data loaders that filled storage on turn 0 were killed and took the clock's start with them (v37). Start loaders at `game-tick` 1 or later, and make start triggers able to retry. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).
- **An empty `locations` list is left to chance.** In a v37 test world, a start like the blank world's `Random` opened in an arbitrary region. Give it a curated list.

## Pitfalls

- **Hidden starting places.** If every location in a start is hidden, the validator warns with `game-state.invariant.invalid-choice`. In our v37 test worlds, setting the hidden state with triggers on the first turn, rather than in the location data, kept a start at that place from beginning hidden. See [Places](places.md).
- **The size limit covers the whole record.** Lists, names and the fixed opening all count toward 8,000 characters at publish. A draft accepts more, so check at the publish stage.
- **Running games keep their world.** Test a changed start in a new game.
- **Ids, not names.** Use ids in `story-start` conditions and in every list.

## Branch differences

The fields, the required list and every validator answer on this page were the same on prod, beta and alpha on 2026-12-09. All three branches now store places in the v39 layout (alpha and beta since December 9, [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); production since December 15). That changed how the referenced locations and areas are stored, not the start itself. On December 15, 2026 the start itself differed on alpha only: alpha (revision 11) keeps the name, description and starting items in `Name`, `Description` and `StartingItems` ([above](#on-alpha-name-description-and-startingitems)), while prod and beta (revision 9) keep them in `StoryStart`. Features reached the branches on different dates: fixed openings on alpha November 16 and prod November 17-19; Write Your Own on alpha August 18, beta August 20 and prod August 24; `story-start` conditions on alpha October 14, beta October 16 and prod October 19.

## Not yet tested in play

- How a fixed opening shows `sceneNPCs`, whether `storyStart` is still read when one is present, and when the default `text` shows (one test showed only the location opening).
- What `allowPlayerInput` does, and what `isDefault` changes on the setup screen.
- Whether a start's `questGenerationGuidance` steers generated quests.

## Summary

- A story start needs `name`, `description`, `storyStart`, `locations` and `locationAreas`, plus `"Template": {}`. On alpha the name, description and starting items go in `Name`, `Description` and `StartingItems`. Up to 101 starts, 8,000 characters each at publish, counted over the whole record.
- The opening is turn 0. A hidden quest listed in `startingQuests` is offered, and starting items arrive equipped. The notes say story-start setup runs after the opening narration.
- `authoredOpening` needs `text` and `sceneNPCs`. A missing scene NPC, or an opening for a location not in `locations`, is a validation error.
- A start named `Write Your Own` lets the host type the opening. `allowPlayerInput` is a known boolean field; what it does elsewhere is untested.
- Check starts with the `story-start` condition by id (it fires at the opening; names never match), keep exactly one default, and test every start's first turn in a new game.

**Read more:** [Character creation](character-creation.md), [Designing traits](designing-traits.md), [Writing the AI task instructions](writing-ai-instructions.md), [Quests and story arcs](quests-and-arcs.md), [Time and the clock](time-and-clock.md), [Limits](limits.md).
