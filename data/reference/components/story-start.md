---
id: component/StoryStart
kind: component
title: "StoryStart"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# StoryStart

## What it is

A story start is an opening a player picks when a game begins. It names the starting locations and areas, the guidance for the opening scene, and can add starting quests, party NPCs and items. It can also carry a fixed written opening.

## Where it lives

- Entity with a `StoryStart` component plus `Template` (world definition). 112 surveyed. The blank world ships one, `Random`.
- Links: `locations`, `locationAreas`, `startingQuests`, `startingPartyNPCs`, `startingItems`; trait `unlockedBy` and `excludedBy` can name a story start id; the `story-start` condition checks which one a game began from.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `description` | string | yes | |
| `storyStart` | string | yes | Guidance for the opening the AI writes. |
| `locations` | array of location ids | yes | Empty = chance (the `Random` start opened in an arbitrary region). |
| `locationAreas` | array of area ids | yes | |
| `startingQuests` | array | no (110) | |
| `startingPartyNPCs` | array | no (109) | |
| `startingItems` | `[{ item, quantity }]` | no | |
| `isDefault` | boolean | no (112) | |
| `questGenerationGuidance` | string | no (111) | |
| `authoredOpening` | `{ text, sceneNPCs, locationOpenings? }` | no | Replaces the generated opening with fixed prose; `locationOpenings` is `[{ location, text }]`. |

A story start holds up to 8,000 characters at publish, 12,000 in a draft, counted over the whole record as compact JSON (`game-state.limit.story-start`); up to 101 starts. The name `Write Your Own` is reserved. Names in the `storyStart` text are placed into the start area before any trigger runs (field notes, v37).

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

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

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): a quest whose `status` was `hidden` but which the story start listed in `startingQuests` was offered at the opening (the start wins). Items in `startingItems` arrived equipped. Oct 2026: a start with an empty `locations` list opened in an arbitrary region; a Nov 2026 test world showed 19 Level Up cards when `player-level` was set at tick 0 on one start (granting XP with `player-experience` showed one card).

Patch notes (not tested): authored openings are read as written and the whole party sees the same one (Prod Nov 19); `Write Your Own` shows only when the world defines it (Alpha Aug 19).

Not tested yet: `authoredOpening` rendering, `isDefault`, `questGenerationGuidance`.

## Pitfalls

- Broken ids in `locations`, `locationAreas`, `startingQuests`, `startingItems` are warnings only.
- If every location in a start is hidden, warning `game-state.invariant.invalid-choice`: it becomes hidden after the party leaves unless a trigger reveals it. Field notes: set hidden state with triggers on the first turn.
- The whole record counts toward 8,000 characters at publish.
- On v38, check `story-start` through typed triggers.

## Branch notes

- Same on all branches. Alpha place layout only changes how the referenced places are stored.

## Related

[`Location` record](location.md), [`Area` record](area.md), [`Quest` record](quest.md), [`NPC` record](npc.md), [`ItemDefinition` record](item-definition.md), [`Trait` record](trait.md), [`Template` record](template.md), [`story-start` condition](../conditions/story-start.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html), [Limits](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/limits.html)

## Evidence

- Validator: empty StoryStart, `authoredOpening` example, limits, Dec 8, 2026; blank-world `Random` start; survey 112 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (quests-and-arcs article); Oct and Nov 2026 test worlds.
- Patch notes: Beta Jun 18; Prod Aug 24, Aug 25, Nov 19; Alpha Aug 18, Aug 19, Nov 16, 2026.
