# Trigger condition `known-entity` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## known-entity

- <a id="f-conditions-known-entity-entity"></a>`entity`: string, required [validator]
- <a id="f-conditions-known-entity-operator"></a>`operator`: `equals` | `notEquals`, required [validator]
- <a id="f-conditions-known-entity-value"></a>`value`: boolean, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "known-entity", "entity": "loc00001", "operator": "equals", "value": true}
```

### What it is

Checks whether the player has discovered a realm, region, location, faction or NPC. Use it to react to discovery or to gate content on knowing a place. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). Set by the known-entity effect and by the `initialKnown` flag on records. [validator 2026-12-15]

### Shape

- `type`: `"known-entity"`. [validator 2026-12-15]
- `entity`: string, required. An NPC, faction, realm, region or location id. An area id draws `game-state.invariant.invalid-reference` ("references missing known NPCs, factions, realms, regions, or locations"). [validator 2026-12-15]
- `operator`: `equals`, `notEquals`. Required. [validator 2026-12-15]
- `value`: boolean, required. [validator 2026-12-15]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Live facts (v38, prod, Dec 8-9, 2026, other side): one story mention discovered a location, a region and its realm; a faction with `initialKnown` false was discovered with a "Faction Update" card when the player named it. `known-entity` set false on a known location changed nothing visible (it stayed in the journal). Revealing a location with the effect gave no XP. [tested prod v38 2026-12-09] [retest due]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: eight logger triggers read `equals` true and `equals` false for three locations and one region on every turn (planning phase, gated on the action text), for 14 and 12 turns in two runs. Each turn exactly one of each pair fired, so the condition gave a clean answer every time.
  - It follows the starting value: `initialKnown` false read false, `initialKnown` true read true from the first turn, before the party had been to the place.
  - A `known-entity` `set` true from a planning-phase trigger was not seen on the same turn; the condition read true from the next turn on.
  - It reads "known", not "visible": a known location with `hidden` true read true while it was off the map, and stayed true after `location-hidden` hid another known location.
  - A region with `initialKnown` false read false for the whole run, also after a location was moved into it with `location-move` (party not aboard). [tested alpha v39 2026-12-09] [retest due]
- Not tested yet: a read after a story mention discovers a place; `notEquals`; NPC and faction ids; a read in the state phase on the turn of a reveal. [not yet tested]
- Tested (v38, prod, round 6, Dec 9, 2026): after `known-entity` set true on a faction and an NPC, and `toggle` on an unknown location, next-turn readers matched; a same-turn reader did not see the change. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- An area id is invalid. Fix: use the location, region or realm id. [tested alpha v39 2026-12-09] [retest due]
- To take a location away use `location-hidden`; `known-entity` set false does not. [tested alpha v39 2026-12-09] [retest due]
- It cannot tell you whether a place is on the map: a hidden place still reads known. Keep your own flag for "hidden". [tested alpha v39 2026-12-09] [retest due]
- A reveal in the planning phase shows up in this condition one turn later. [tested alpha v39 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Live-tested on alpha v39 (Dec 9, 2026). Not yet tested as a typed condition on prod or beta. [tested alpha v39 2026-12-09] [retest due]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `known-entity` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- `POST /validate` on each branch's starter world, draft and publish, Dec 8, 2026 (the “Places: hidden, discovered and moving” article): the condition shape and ids.
- Live play, private production test world (engine v38), Dec 8-9, 2026: effect and discovery behavior.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: true/false logger pairs for three locations and one region every turn in two runs; starting values, a reveal seen one turn later, hidden places still known, an undiscovered region still unknown after a location moved into it.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 15.
