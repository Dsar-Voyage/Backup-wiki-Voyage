# Trigger condition `party-realm` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## party-realm

- <a id="f-conditions-party-realm-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-party-realm-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "party-realm", "operator": "equals", "value": "realm001"}
```

### What it is

Compares the realm the party is in, as a string. Use it to start events on arrival or to limit a system to one part of the map. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). There is a matching party-realm effect that moves the party. [validator 2026-12-26]

### Shape

- `type`: `"party-realm"`. [validator 2026-12-26]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-26]
- `value`: string, required. A realm id on v38 (probed example `realm001`). The validator warns `invalid-reference` when the value matches no record of that kind (including a regex or a name). [validator 2026-12-26]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Not tested in live play. Test: move the party between realms (a region of a second realm) and check `equals` on both ids. [not yet tested]
- The engine applies the player's own movement before triggers run. On travel turns, planning-phase conditions were checked before the engine traveled and planning-phase scripts after it (Nov 2026; field notes v36-v37). [tested v37 2026-11] [retest due]
- Triggers read the state from before the turn; an event gated on the party's place starts the turn after arrival (field notes, v37). [tested v37] [retest due]
- The engine's own travel can label an in-transit scene with an unrelated place for a turn; triggers reading the place see the wrong one that turn (v37, 2026-10-27). [tested v37 2026-10-27] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): the realm id matched (the home realm, then the new realm after `party-realm`); names never did. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: the condition on the arrival turn. [not yet tested]

### Pitfalls

- A `party-area` condition equal to the old area misses when the player's action walks elsewhere. Fix: key one-shot moves on `party-location`. [tested prod v38 2026-12-09] [retest due]
- When the player says "I leave", Voyage's travel intent may pick a different neighboring area than expected. [tested prod v38 2026-12-09] [retest due]
- Using a name on v38: values are ids, and a script's `check({type:'party-location'})` returns the id. Fix: compare ids. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `party-realm` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Trigger phases and same-turn order” article: movement runs before triggers (Nov 2026 logs).
- Wiki the “When a party member or companion is missing from the scene” article, the “Working with the v38 entity format” article: ids on v38 (live beta test, Dec 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 2-6.
