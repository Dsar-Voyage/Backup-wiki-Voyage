---
title: "The scene strip and NPC placement (v38)"
section: engine
branches: [prod, beta]
verified: 2026-12-09
evidence:
  - "Validator probes on prod, beta and alpha, 2026-12-08: npc-placement accepts moveHere, moveAway and moveTo"
  - "POST /validate of moveTo with and without area, and with an area outside the location, starter world, draft and publish, prod, beta and alpha, 2026-12-08"
  - "Voyage patch notes: Alpha (Sep 14, 2026), which names the moveTo fields"
  - "Test builds on a private copy, Dec 2026: 20 NPCs placed in the party's area, 9-14 shown; moveHere put 10 of 11 missing NPCs on the strip"
  - "location-move effect shape from the validator probe (effects.json) and the patch notes, as recorded in Places: hidden, discovered and moving, 2026-12-08"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: npc-placement moveTo moved an NPC to the party's location and area that turn and onto the strip"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: moveAway on a named NPC left it on the strip; allSceneNPCs moveAway removed a party member but not a generated NPC; allPartyNPCs moveHere brought absent party members back; moveTo with an area showed the NPC, but npc-area did not match the area"
summary: "The scene strip is the row of NPC portraits shown in a scene."
---
The scene strip is the row of NPC portraits shown in a scene. In a save, this row is `partyState.sceneNPCs`. When you build a world in v38, you need to know how NPCs enter this strip. Placing an NPC in the party's location/area is not enough on its own.

## How NPCs join and stay on the strip

In v38, an NPC joins the scene strip when the story names them. Once they join, they stay on the strip while they remain in the same place as the party.

Matching an NPC's location/area to the party's does not show them in `partyState.sceneNPCs` by itself. In a test with 20 placed NPCs, only 9-14 were shown on the strip.

> **Warning**: Placement alone does not show an NPC on the scene strip. Setting an NPC's location/area equal to the party's is not enough on its own. An NPC joins when the story names them, or when you put them on the strip with `npc-placement`.

If a companion or a whole group is missing from a scene, [When a party member or companion is missing from the scene](../guides/party-member-missing.md) walks through the checks.

## Using the `npc-placement` effect

When you want to put an NPC on the strip yourself, use the `npc-placement` effect. This effect is valid in v38:

```json
{ "type": "npc-placement", "npc": "<id>", "operation": "moveHere" }
```

The effect uses these fields:

| Field | Value | What it does |
| --- | --- | --- |
| `type` | `"npc-placement"` | Runs the scene placement effect in v38. |
| `npc` | `"<id>"` | Targets the NPC by ID. |
| `operation` | `"moveHere"`, `"moveAway"` or `"moveTo"` | `"moveHere"` puts the NPC on the strip; `"moveAway"` is meant as its counterpart, but see below. `"moveTo"` needs `location` and `area` as well and moves the NPC there (see below). |

`moveHere` has a counterpart, `moveAway`. The validator also accepts `moveTo`. The alpha notes that introduced `npc-placement` say `moveTo` requires `location` and `area` ([Alpha, September 14](../alpha/changelog.html#r-1549224253537263636)), and the validator agrees. On prod, beta and alpha, at draft and publish, `moveTo` with `loc00001` and `area0002` validated. Leaving out `area` failed with `game-state.invariant.trigger-npc-placement` (``destination is unusable: Area "" not found in location "loc00001"``), and an area id the location does not have failed with the same code. In a December 2026 prod test, `moveTo` moved an NPC from another location to the inn where the party stood, at once: its location, area and coordinates changed that turn, and it appeared on the strip. No other v38 effect puts an NPC on or off the strip. A different effect, `location-move`, moves a whole location; in our test a party aboard a moved ship stayed aboard. See [Places: hidden, discovered and moving](../guides/places.md#moving-a-location).

### moveAway and the group selectors in play

Round 6 tests on prod (December 2026):

- **`moveAway` on a named NPC did nothing visible.** The effect was logged as applied, but the NPC stayed on the strip and at the party's location the next turn.
- **`allSceneNPCs` with `moveAway`** removed a party member from the strip but left an NPC the game had generated.
- **`allPartyNPCs` with `moveHere`** brought party members who were elsewhere back to the strip. An NPC taken out of the party just before did not come.
- **`moveTo` with an `area`** put the NPC on the strip at the party's location, but an `npc-area` condition for the named area did not match afterward. A condition in the same turn did not see the move.

To take an NPC out of a scene, don't rely on `moveAway`; move them somewhere else with `moveTo`.

## Trigger timing and moving a whole group

If you use `npc-placement` effects inside triggers, account for trigger timing and effect caps:

- **State-phase timing:** A state-phase trigger's moves show on the NEXT turn. Plan around that timing when you use a state-phase trigger to update the strip.
- **Effect cap per trigger:** Triggers have a 10-effects-per-trigger cap. Mind this cap when you are moving a whole group of NPCs.
- **Follower triggers for groups:** When you move a whole group, split the moves across follower triggers instead of putting all the moves in a single trigger.

## Summary

- The row of NPC portraits shown in a scene is the save's `partyState.sceneNPCs`.
- In v38, an NPC joins the strip when the story names them and stays while they are in the same place as the party.
- Placement alone (an NPC's location/area equal to the party's) does not show them; in a test with 20 placed NPCs, only 9-14 were shown.
- The effect `{ "type": "npc-placement", "npc": "<id>", "operation": "moveHere" }` is valid in v38 and puts the NPC on the strip; its counterpart `moveAway` did nothing visible on a named NPC in our tests (`moveTo` with a `location` and an `area` of it moves the NPC there), and no other effect puts an NPC on or off the strip (`location-move` moves a whole location; see [Places](../guides/places.md#moving-a-location)).
- A state-phase trigger's moves show on the NEXT turn. When moving a whole group, split the moves across follower triggers to respect the 10-effects-per-trigger cap.

**Read more:** [When a party member or companion is missing from the scene](../guides/party-member-missing.md), [Places: hidden, discovered and moving](../guides/places.md), [Working with the v38 entity format](../guides/v38-entities.md), [Trigger phases and same-turn order](../engine/trigger-phases.md).
