---
title: "When a party member or companion is missing from the scene"
section: guides
branches: [prod, beta]
verified: 2026-12-09
evidence:
  - "Test builds on a private copy, Dec 2026: 20 NPCs placed in the party's area, 9-14 shown on the strip; moveHere put 10 of 11 missing NPCs on the strip; a script that pushed 11 moves applied 10"
  - "Test world in the earlier v37 format, Oct 2026: NPCs outside the party stayed behind when the party traveled; planning-phase placement triggers then passed 3 live runs"
  - "Live beta test, Dec 2026: a script's party-location check returned the location id, not its name"
  - "State Editor test on a test world, Nov 2026: edits to an NPC's currentLocation and currentArea were overwritten by the engine after the turn"
  - "Validator probes per branch, 2026-12-08: npc-placement (moveHere, moveAway, moveTo) and npc-in-party effects; npc-in-party, npc-location and npc-area conditions"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production Aug 12, Aug 25, Sep 21, Sep 28, Dec 2 and Dec 5, 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: npc-in-party set true added three NPCs to the member list but did not keep them on the strip; a planning-phase moveHere showed the NPC the same turn (first player turn, not the opening); moveTo moved an NPC to the party"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a companion at 0 health stayed behind when the party moved; party-location took the party member along and left a non-member; moveAway did nothing on a named NPC; allPartyNPCs moveHere brought party members back"
summary: "How to find out why an NPC companion or a whole group is not in the scene, and how to bring them in."
---
Players sometimes report that a companion is missing from the scene, even though the NPC's stored location matches the party's. Others report that a whole group, such as a class or a crew, stayed behind when the party moved. This guide helps you find which part of the game state is wrong and fix it. The engine details are in [The scene strip and NPC placement](scene-strip.md); this page puts them in the order you need when you debug.

## Quick checklist

1. Is the NPC in the party? Party membership and being in the scene are separate.
2. Do the NPC's stored location and area match the party's? In v38, compare ids, not names.
3. Is the NPC on the scene strip (`partyState.sceneNPCs`)? Placement alone does not put them there.
4. Did your trigger run in the state phase? Its moves show on the next turn.
5. Did one trigger try to apply more than 10 effects? The extra moves are lost.
6. Is the NPC dead or downed? Voyage fixed dead NPCs following the party to the next scene ([Production, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). In a round 6 test (December 2026), a companion at 0 health (Near Death, then Dying) stayed behind when the party moved.

## Three things the game tracks separately

An NPC can be in the party, can be in the party's place, and can be on the scene strip. These are three different facts, and each one can be true while the others are false.

| What | How to check it |
| --- | --- |
| Party membership | The [`npc-in-party`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-in-party) condition |
| Stored location and area | The [`npc-location`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-location) and [`npc-area`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-area) conditions, or the NPC's `currentLocation` and `currentArea` in the State Editor |
| The scene strip | `partyState.sceneNPCs` in the game state |

Voyage's own notes confirm that the party and the scene are separate. Off-scene companions stay in the party without being treated as present in the scene ([Production, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).

To see the strip and the party's place at the moment a player reported the problem, download the report's game state with `GET /feedback/{id}/state`. See [Reading your world's analytics](world-analytics.md#player-feedback).

> **Warning**: In v38, location values are ids. In a live test, a script's `check({ type: "party-location" })` returned the location id, not its name. A script that compares an NPC's place to a location name never matches.

## Cause 1: the NPC is placed but not on the strip

In v38, an NPC joins the scene strip when the story names them. Placement alone does not show them. In a test with 20 NPCs placed in the party's area, only 9 to 14 appeared on the strip.

**Fix:** move the NPC onto the strip with [`npc-placement`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-npc-placement):

```json
{ "type": "npc-placement", "npc": "<id>", "operation": "moveHere" }
```

In testing, this put 10 of 11 missing NPCs on the strip. The 11th was lost to the effect cap (see Cause 3). See [The scene strip and NPC placement](scene-strip.md).

Voyage's notes also say they "reduced cases where characters appeared in the story but not in the scene" ([Production, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). So a named NPC missing from the strip is a case Voyage knows about, not always a mistake in your world. `moveHere` is still the tool to try.

## Cause 2: the group was never in the party

Voyage's notes say NPC companions who are present when the party travels move with the party ([Production, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). NPCs who stay behind remain at their previous location ([Production, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)). In a test world in the earlier v37 format, only party members traveled with the player; everyone else moved only through placement effects.

So a group that is not in the party stays where it was when the party leaves. A round 6 prod test (December 2026) matched: after a `party-location` effect, the party member followed and an NPC outside the party stayed behind.

**Fix:** after the party arrives, move each group member with `moveHere`. Gate the trigger on the arrival, for example with a [`party-location`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-party-location) condition. Key one-shot moves on `party-location` rather than the old `party-area`, because the engine applies the player's own movement before triggers run. See [Trigger phases and same-turn order](trigger-phases.md).

**Not a fix on its own:** [`npc-in-party`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-npc-in-party) (`"operator": "set", "value": true`) adds the NPCs to the party ([Production, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)), but in a December 2026 prod test that was not enough to keep them in the scene. Three NPCs added this way were all in the party's member list, though the story had them refuse. They followed to the next area and showed on the strip, but two turns later they were gone from it. After the party boarded a ship with `party-location`, one of them had no location or area at all while still listed as a party member. Move them with `moveHere` as well. Party NPCs also level with the party, which may not suit a large cast. See [NPC records](npc-records.md).

## Cause 3: too many moves in one trigger

One trigger applies at most 10 effects in a turn, including effects its script pushes. In a test, a script pushed 11 moves and a story note; 10 moves applied, and the 11th move and the note were lost.

**Fix:** put the story note first and hand the rest to follower triggers that read the leftover ids from `storage`. See [Trigger recipes](trigger-recipes.md#3-stay-under-10-effects-per-trigger) or open the example in the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html#ex-npc-moves-here).

## Cause 4: the move landed a turn late

A trigger without an `action`, `action-text`, or `action-success-level` condition runs in the state phase, after the turn. Its moves show on the next turn, so the arrival scene is written without the group.

**Fix:** if one late turn is acceptable, leave it. In the earlier v37 test world, a design built on planning-phase placement triggers (`"phase": "planning"`) brought the cast into the scene on the same turn and passed 3 live runs. On the v38 strip in December 2026, a planning-phase one-shot `moveHere` put the NPC on the strip on the same turn. It fired on the first player turn, not at the opening.

## Cause 5: the NPC has a location but no area

Since September 21, NPCs assigned only to a Location can appear anywhere within it, and Studio warns when an NPC's Location has Areas but none is assigned ([Production, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)).

**Fix:** give the NPC an area, or move them with `moveHere` when the scene needs them.

## What not to rely on

- **`moveAway`.** In a round 6 prod test it did nothing visible on a named NPC, and `allSceneNPCs` `moveAway` removed a party member while a generated NPC stayed. See [The scene strip](scene-strip.md#moveaway-and-the-group-selectors-in-play). `allPartyNPCs` `moveHere` did bring absent party members back.

- **Editing the location in the State Editor.** In a test, edits to an NPC's `currentLocation` and `currentArea` were overwritten by the engine after the turn.
- **Removing an NPC from the party to show them nearby.** Voyage's notes say a clear party-only removal leaves the NPC nearby ([Production, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). That does not put them on the strip.
- **`moveTo`.** The validator also accepts `{"type": "npc-placement", "npc": "<id>", "operation": "moveTo", "location": "<id>", "area": "<id>"}`. In a December 2026 prod test it moved the NPC there at once, and the NPC showed on the strip when the party was in the same place. It is a way to bring someone to the party, not a way to keep them there.

## Summary

- Party membership, stored location, and the scene strip are three separate facts. Check each one.
- Placement alone does not put an NPC on the strip in v38. Use `npc-placement` with `moveHere`.
- NPCs outside the party stay behind when the party travels. Move them after arrival.
- Stay under 10 effects per trigger, and expect state-phase moves on the next turn.
- In v38, compare location ids, not names.

**Read more:** [The scene strip and NPC placement](scene-strip.md), [Trigger recipe 11: act only on the NPCs that matched](trigger-recipes.md#11-act-only-on-the-npcs-that-matched), [Places: hidden, discovered and moving](places.md), [Trigger recipes](trigger-recipes.md), [Troubleshooting](troubleshooting.md).
