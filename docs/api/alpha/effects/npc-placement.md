# Trigger effect `npc-placement` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-placement

Shape 1 of 2:
- <a id="f-effects-npc-placement-npc"></a>`npc`: string, required [validator]
- <a id="f-effects-npc-placement-operation"></a>`operation`: `moveHere` | `moveAway`, required [validator]

Shape 2 of 2:
- <a id="f-effects-npc-placement-npc"></a>`npc`: string, required [validator]
- <a id="f-effects-npc-placement-location"></a>`location`: string, required [validator]
- <a id="f-effects-npc-placement-operation"></a>`operation`: `moveTo`, required [validator]
- <a id="f-effects-npc-placement-area"></a>`area`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-placement", "npc": "npc00001", "operation": "moveHere"}
```

### What it is

Puts an NPC on the scene strip, moves it away, or moves it to a given location and area. It is the only effect that places NPCs. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. `npc` is an NPC id. The scene strip is `partyState.sceneNPCs` in a save. Related conditions: `npc-in-scene`, `npc-location`, `npc-area`. [official]

### Shape

Both validated on prod, beta and alpha (draft and publish, 2026-12-08). The alpha patch note adds group selectors `allSceneNPCs` and `allPartyNPCs` for effects; they were not probed here. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [patch note, untested]

### How it works in play

- Live prod v38 test, Dec 8-9, 2026: a planning-phase one-shot `moveHere` put the NPC on the strip the same turn (it fired on the first player turn, not the opening). `moveTo` moved an NPC from another location to the inn where the party stood at once: its location, area and coordinates changed that turn and it appeared on the strip. `moveTo` brings someone to the party; it does not keep them there. [tested prod v38 2026-12-09] [retest due]
- Test builds on a private copy: 20 NPCs placed in the party's area, only 9 to 14 shown; `moveHere` put 10 of 11 missing NPCs on the strip; a script pushed 11 moves and 10 applied. [tested prod v38 2026-12-09] [retest due]
- A state-phase trigger's moves show on the next turn. [tested prod v38 2026-12-09] [retest due]
- v37 notes: only party members travel with the player, everyone else moves through this effect; `moveAway` was ignored on the tick the NPC reached 0 health. [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `moveAway` on a named NPC was logged as applied but did nothing: the NPC stayed on the strip and at the party's location next turn. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `allSceneNPCs` `moveAway` removed a party member from the strip but not a generated NPC. `allPartyNPCs` `moveHere` brought absent party members back; an NPC toggled out of the party did not come. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `moveTo` with a location and area put the NPC in the party's scene; `npc-area` for the target area did not match. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: why `moveAway` does nothing on a named NPC; `moveAway` on a generated NPC by id. [not yet tested]

### Pitfalls

- **`moveTo` without a valid area:** error `game-state.invariant.trigger-npc-placement`: `destination is unusable: Area "" not found in location "loc00001"`. An area the location does not have fails the same way. [validator 2026-12-21]
- **Placing is not showing:** setting an NPC's location and area equal to the party's does not put them on the strip; use `moveHere`. [tested prod v38 2026-12-09] [retest due]
- **Over 10 effects:** split big group moves across follower triggers; put the story note first. [tested prod v38 2026-12-09] [retest due]
- **State-phase timing:** the arrival scene is written without the group; use a planning-phase trigger if one late turn is not acceptable. [tested prod v38 2026-12-09] [retest due]
- **Compare ids, not names** when a script checks `party-location` in v38. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha. Source note: the wiki's `docs/api/effects.json` records only the `moveTo` example and enum, while `sources/<branch>/examples/effects.json` records both shapes (`moveHere` or `moveAway`, and `moveTo` with `location` and `area`); the latter matches the live probes. Announced alpha Sep 14, 2026 (`operation` accepts `moveHere`, `moveTo`, `moveAway`; `moveTo` requires `location` and `area`). [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes of `moveTo` with and without area and with an outside area, draft and publish, prod, beta, alpha, Dec 8, 2026 (the “The scene strip and NPC placement (v38)” article).
- Patch note: alpha Sep 14, 2026.
- Live test: private production test world, engine v38, Dec 8-9, 2026 (`moveHere` same turn in planning phase; `moveTo`).
- Test builds on a private copy, Dec 2026: 20 NPCs placed, 9-14 shown; 10-effect cap.
- Field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 8, 9, 12.
