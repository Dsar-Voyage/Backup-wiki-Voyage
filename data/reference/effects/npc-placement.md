---
id: effect/npc-placement
kind: effect
title: "npc-placement"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html
---
# npc-placement

## What it is

Puts an NPC on the scene strip, moves it away, or moves it to a given location and area. It is the only effect that places NPCs.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. `npc` is an NPC id. The scene strip is `partyState.sceneNPCs` in a save. Related conditions: `npc-in-scene`, `npc-location`, `npc-area`.

## Shape

Two shapes (the validator prints both):

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"npc-placement"` |
| `npc` | string | yes | NPC id |
| `operation` | enum | yes | `moveHere`, `moveAway`, or `moveTo` |
| `location` | string | with `moveTo` | Location id |
| `area` | string | with `moveTo` | An area id of that location |

```json
{ "type": "npc-placement", "npc": "npc00001", "operation": "moveHere" }
```

```json
{ "type": "npc-placement", "npc": "npc00001", "location": "loc00001", "operation": "moveTo", "area": "area0002" }
```

Both validated on prod, beta and alpha (draft and publish, 2026-12-08). The alpha patch note adds group selectors `allSceneNPCs` and `allPartyNPCs` for effects; they were not probed here. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Live prod v38 test, Dec 8-9, 2026: a planning-phase one-shot `moveHere` put the NPC on the strip the same turn (it fired on the first player turn, not the opening). `moveTo` moved an NPC from another location to the inn where the party stood at once: its location, area and coordinates changed that turn and it appeared on the strip. `moveTo` brings someone to the party; it does not keep them there.
- Test builds on a private copy: 20 NPCs placed in the party's area, only 9 to 14 shown; `moveHere` put 10 of 11 missing NPCs on the strip; a script pushed 11 moves and 10 applied.
- A state-phase trigger's moves show on the next turn.
- v37 notes: only party members travel with the player, everyone else moves through this effect; `moveAway` was ignored on the tick the NPC reached 0 health.
- Tested (v38, prod, round 6, Dec 9, 2026): `moveAway` on a named NPC was logged as applied but did nothing: the NPC stayed on the strip and at the party's location next turn.
- Tested (v38, prod, round 6, Dec 9, 2026): `allSceneNPCs` `moveAway` removed a party member from the strip but not a generated NPC. `allPartyNPCs` `moveHere` brought absent party members back; an NPC toggled out of the party did not come.
- Tested (v38, prod, round 6, Dec 9, 2026): `moveTo` with a location and area put the NPC in the party's scene; `npc-area` for the target area did not match.
- Not tested yet: why `moveAway` does nothing on a named NPC; `moveAway` on a generated NPC by id.

## Pitfalls

- **`moveTo` without a valid area:** error `game-state.invariant.trigger-npc-placement`: `destination is unusable: Area "" not found in location "loc00001"`. An area the location does not have fails the same way.
- **Placing is not showing:** setting an NPC's location and area equal to the party's does not put them on the strip; use `moveHere`.
- **Over 10 effects:** split big group moves across follower triggers; put the story note first.
- **State-phase timing:** the arrival scene is written without the group; use a planning-phase trigger if one late turn is not acceptable.
- **Compare ids, not names** when a script checks `party-location` in v38.

## Branch notes

Same on prod, beta and alpha. Source note: the wiki's `docs/api/effects.json` records only the `moveTo` example and enum, while `sources/<branch>/examples/effects.json` records both shapes (`moveHere` or `moveAway`, and `moveTo` with `location` and `area`); the latter matches the live probes. Announced alpha Sep 14, 2026 (`operation` accepts `moveHere`, `moveTo`, `moveAway`; `moveTo` requires `location` and `area`).

## Related

- [`npc-in-party`](npc-in-party.md)
- [`npc-in-scene` condition](../conditions/npc-in-scene.md)
- [`npc-location` condition](../conditions/npc-location.md) and [`npc-area` condition](../conditions/npc-area.md)
- [The scene strip](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html)
- [When a party member is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html)
- [Trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes of `moveTo` with and without area and with an outside area, draft and publish, prod, beta, alpha, Dec 8, 2026 (the “The scene strip and NPC placement (v38)” article).
- Patch note: alpha Sep 14, 2026.
- Live test: private production test world, engine v38, Dec 8-9, 2026 (`moveHere` same turn in planning phase; `moveTo`).
- Test builds on a private copy, Dec 2026: 20 NPCs placed, 9-14 shown; 10-effect cap.
- Field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 8, 9, 12.
