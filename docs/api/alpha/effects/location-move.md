# Trigger effect `location-move` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## location-move

- <a id="f-effects-location-move-location"></a>`location`: string, required [validator]
- <a id="f-effects-location-move-operator"></a>`operator`: `set` | `add`, required [validator]
- <a id="f-effects-location-move-x"></a>`x`: number, optional [validator]
- <a id="f-effects-location-move-y"></a>`y`: number, optional [validator]
- <a id="f-effects-location-move-region"></a>`region`: string, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "location-move", "location": "loc00001", "operator": "add", "x": 1}
```

### What it is

Moves a location around the map or into another region, for example a traveling ship or a roaming settlement. Areas stay attached to the location. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It changes the location's coordinates and region. On alpha (compatibility revision 3) it writes the location's `Transform.position` and, for a region change, `Location.parentRegion` (live play, Dec 9, 2026). [tested alpha v39 2026-12-09] [retest due]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Live prod v38 test, Dec 8-9, 2026: `add` 5 to `x` moved a ship from x 40 to 45, and again to 50, with the party aboard; the party stayed aboard. [tested prod v38 2026-12-09] [retest due]
- A `set` with another `region` and new `x` and `y` moved the ship into that region with the party aboard, and the map showed the new region. Moving a location into an undiscovered region (party aboard) made the region known. [tested alpha v39 2026-12-09] [retest due]
- The patch note says parties and NPCs inside move with it. Coordinates are local to the region. [patch note, untested]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026, a barge location:
  - `add` `x` 5 changed the barge's saved `Transform.position` from (20, 20, 0) to (25, 20, 0); its region did not change.
  - `set` with `region` (an undiscovered region), `x` 10, `y` 10 wrote position (10, 10, 0) and changed `Location.parentRegion` to that region. `entryAreaId` stayed.
  - The party was not carried in either case, but this does not test the patch note: the action text ("The barge drifts a little way downstream while I watch the banks.") made the engine travel the party itself ("Traveled South"; header "Wilderness") before the trigger ran. The party ended in the region's wilderness (Party `Transform.parentId` = the region id) with the Party's `ridingVehicle` flag still true.
  - With the party not aboard, moving the barge into the undiscovered region did not discover it (known condition stayed false, no map entry), and the map panel of the old region still listed the barge after the move. [tested alpha v39 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `add` x 7, y -3 moved a ship from 40, 40 to 47, 37 (region unchanged); a non-party NPC assigned to the ship stayed assigned to its location and area. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: on alpha, a move with the party truly aboard (use an action text that does not travel, such as "I wait on deck"). [not yet tested]

### Pitfalls

- **Far from the region center:** the validator warns `invalid-map` when a location is more than 50 units from the region's center. [validator 2026-12-21]
- **A name instead of an id** (the alpha note's example uses a display name): warning "references missing locations". Use the id. [validator 2026-12-21]
- **Missing region id:** warning "references missing regions". [validator 2026-12-21]
- There is no `region-move` or `area-move`; both fail as unknown types. [validator 2026-12-21]
- A trigger that needs none of `x`, `y`, `region` is rejected by the shape. [tested alpha v39 2026-12-09] [retest due]
- **Action text that sounds like travel** ("drifts downstream", "sails on") makes the engine move the party itself before triggers run, which can take the party off the moving location. Key the move on a neutral action or a story beat. [tested alpha v39 2026-12-09] [retest due]
- **Moving a location alone does not discover its new region** (alpha, party not aboard). Add a `known-entity` effect for the region if the player should see it. [tested alpha]

### Branch notes

Same shape on prod, beta and alpha. Announced alpha Nov 7, beta Nov 9, prod Nov 13, 2026. On alpha the write lands in `Transform.position` and `Location.parentRegion` (compatibility revision 3, Dec 9, 2026). The validator's own description of the effect was cut short in messages; the shape above is the full union from the probe. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probe field by field (operators, `x`, `y`, `region`, string coordinates), prod, beta, alpha, Dec 8, 2026 (the “Places: hidden, discovered and moving” article).
- Patch notes: alpha Nov 7 (shape and example), beta Nov 9, prod Nov 13, 2026.
- Live test: private production test world, engine v38, Dec 8-9, 2026: ship moved with party aboard, region change.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: `add` x 5 and `set` region + x/y read back in the State Editor (`Transform.position`, `Location.parentRegion`); the party was moved off by the engine's own travel; the new region stayed undiscovered.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 7.
