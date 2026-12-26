---
id: component/StoryStart
kind: component
title: "StoryStart"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-26
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# StoryStart

## What it is

A story start is an opening a player picks when a game begins. It names the starting locations and areas, the guidance for the opening scene, and can add starting quests, party NPCs and items. It can also carry a fixed written opening.

## Where it lives

- Entity with a `StoryStart` component plus `Template` (world definition). 112 surveyed. The blank world ships one, `Random`.
- Links: `locations`, `locationAreas`, `startingQuests`, `startingPartyNPCs`, and the items in the [StartingItems](starting-items.md) component; trait `unlockedBy` and `excludedBy` can name a story start id; the `story-start` condition checks which one a game began from.

## Shape

Fields without a component name are in `StoryStart`.

| Field | Type | Required | Notes |
|---|---|---|---|
| [Name](name.md)`.name` | string | yes | Its own component. |
| [Description](description.md)`.text` | string | yes | Its own component. |
| `storyStart` | string | yes | Guidance for the opening the AI writes. |
| `locations` | array of location ids | yes | Empty = chance (the `Random` start opened in an arbitrary region). |
| `locationAreas` | array of area ids | yes | |
| `startingQuests` | array | no (110) | |
| `startingPartyNPCs` | array | no (109) | |
| [StartingItems](starting-items.md)`.items` | `[{ item, quantity }]` | no | Its own component. |
| `isDefault` | boolean | no (112) | |
| `questGenerationGuidance` | string | no (111) | |
| `storyVideoId` | a saved clip's UUID, or `trailer` | no | A skippable video. `trailer` and any UUID validated on all three branches on 2026-12-26; other text, an 8-character id and a number fail: "Expecting StoryVideoId". The validator does not check that the clip exists. See story-videos. |
| `authoredOpening` | `{ text, sceneNPCs, locationOpenings? }` | no | Replaces the generated opening with fixed prose; `locationOpenings` is `[{ location, text }]`. |

A story start holds up to 8,000 characters at publish, 12,000 in a draft, counted over the whole record as compact JSON, with the `Description` text included (`game-state.limit.story-start`); up to 101 starts. The name `Write Your Own` is reserved. Names in the `storyStart` text are placed into the start area before any trigger runs (field notes, v37).

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-25):

```json
"strt0001": {
  "id": "strt0001",
  "components": {
    "StoryStart": {
      "storyStart": "The ferry bumps against the dock as gulls scream overhead.",
      "locations": ["loc00001"],
      "locationAreas": ["area0001"],
      "startingQuests": ["ques0001"],
      "startingPartyNPCs": ["npc00001"]
    },
    "Name": { "name": "Arrival" },
    "Description": { "text": "You arrive in Gullhaven by boat." },
    "StartingItems": { "items": [{ "item": "item0001", "quantity": 1 }] },
    "Template": {}
  }
}
```

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): a quest whose `status` was `hidden` but which the story start listed in `startingQuests` was offered at the opening (the start wins). Items in `startingItems` arrived equipped. Oct 2026: a start with an empty `locations` list opened in an arbitrary region; a Nov 2026 test world showed 19 Level Up cards when `player-level` was set at tick 0 on one start (granting XP with `player-experience` showed one card).

Patch notes (not tested): authored openings are read as written and the whole party sees the same one (Prod Nov 19); `Write Your Own` shows only when the world defines it (Alpha Aug 19).

- Tested (v38, prod, round 6, Dec 9, 2026): a start with an `authoredOpening.text` and a `locationOpenings` entry for its location showed only the location opening; the default text did not appear, though it was in the game state. `startingPartyNPCs` (Lio) and `startingItems` (Healing Draught x3) arrived.
- Tested (v38, prod, round 6, Dec 9, 2026): the `story-start` condition by id fired at tick 0; by name never.
- Round 6 (Dec 9, 2026) did not settle it: `isDefault`: the default start was listed second, after another start; preselection could not be read.

Not tested yet: `isDefault` on the setup screen; `authoredOpening.text` without `locationOpenings`; a start's own `questGenerationGuidance`; `storyVideoId` in play; anything in the component layout (all play above is from v38, where the name, description and items were flat fields).

## Pitfalls

- **Prod is stricter than beta and alpha.** On prod a record with no `Name` or no `Description` fails (`game-state.entity.invariant`, "StoryStart requires Name."), and so does the old layout. On beta (revision 30) and alpha (revision 32) both validate, the old fields with only unknown-field warnings, so a name can be lost without an error.
- `startingItems` left on `StoryStart` is only an unknown-field warning on every branch, so the items are lost without an error.
- Broken ids in `locations`, `locationAreas`, `startingQuests`, `startingItems` are warnings only.
- If every location in a start is hidden, warning `game-state.invariant.invalid-choice`: it becomes hidden after the party leaves unless a trigger reveals it. Field notes: set hidden state with triggers on the first turn.
- The whole record counts toward 8,000 characters at publish.
- On v38, check `story-start` through typed triggers.

## Branch notes

- Production has used this layout since compatibility revision 24 (December 22, 2026). Alpha moved first (December 14). Rollout: record-names-in-components.
- `storyVideoId`: on alpha since December 20, beta since December 21 and prod since December 22, 2026 (patch notes; only the alpha note names the field). Rollout: story-videos.

## Related

[`Location` record](location.md), [`Area` record](area.md), [`Quest` record](quest.md), [`NPC` record](npc.md), [`ItemDefinition` record](item-definition.md), [`Trait` record](trait.md), [`Template` record](template.md), [`story-start` condition](../conditions/story-start.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html), [Limits](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/limits.html)

## Evidence

- Validator: empty StoryStart, `authoredOpening` example, limits, Dec 8, 2026; blank-world `Random` start; survey 112 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (quests-and-arcs article); Oct and Nov 2026 test worlds.
- Patch notes: Beta Jun 18; Prod Aug 24, Aug 25, Nov 19; Alpha Aug 18, Aug 19, Nov 16, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 steps 0-1, M1 step 1: location opening shown, default text not; story-start by id at tick 0.
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Patch notes: [Alpha] December 14th (component layout) and December 20th, 2026 (`storyVideoId`), wiki changelog `alpha/changelog.html#r-manual-eb776cf4d3a9` and `alpha/changelog.html#r-manual-636068607db1`.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
