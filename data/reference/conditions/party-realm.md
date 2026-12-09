---
id: condition/party-realm
kind: condition
title: "party-realm"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# party-realm

## What it is

Compares the realm the party is in, as a string. Use it to start events on arrival or to limit a system to one part of the map.

## Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see [`TriggerDefinition` record](../components/trigger-definition.md)). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)). There is a matching [party-realm effect](../effects/party-realm.md) that moves the party.

## Shape

- `type`: `"party-realm"`.
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required.
- `value`: string, required. A realm id on v38 (probed example `realm001`). The validator warns `invalid-reference` when the value matches no record of that kind (including a regex or a name).

Minimal example (probed condition):

```json
{
  "type": "party-realm",
  "operator": "equals",
  "value": "realm001"
}
```

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings.

## How it works in play

- Not tested in live play. Test: move the party between realms (a region of a second realm) and check `equals` on both ids.
- The engine applies the player's own movement before triggers run. On travel turns, planning-phase conditions were checked before the engine traveled and planning-phase scripts after it (Nov 2026; field notes v36-v37).
- Triggers read the state from before the turn; an event gated on the party's place starts the turn after arrival (field notes, v37).
- The engine's own travel can label an in-transit scene with an unrelated place for a turn; triggers reading the place see the wrong one that turn (v37, 2026-10-27).

- Tested (v38, prod, round 6, Dec 9, 2026): the realm id matched (the home realm, then the new realm after `party-realm`); names never did.

Still needs a live test: the condition on the arrival turn.

## Pitfalls

- A `party-area` condition equal to the old area misses when the player's action walks elsewhere. Fix: key one-shot moves on `party-location`.
- When the player says "I leave", Voyage's travel intent may pick a different neighboring area than expected.
- Using a name on v38: values are ids, and a script's `check({type:'party-location'})` returns the id. Fix: compare ids.

## Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08).

## Related

- [party-realm effect](../effects/party-realm.md)
- [`party-location` condition](party-location.md)
- [`party-area` condition](party-area.md)
- [`party-region` condition](party-region.md)
- [`party-realm` condition](party-realm.md)
- [places](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html)
- [trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)

## Evidence

- Validator probe, Dec 8, 2026, prod, beta, alpha: `party-realm` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Wiki the “Trigger phases and same-turn order” article: movement runs before triggers (Nov 2026 logs).
- Wiki the “When a party member or companion is missing from the scene” article, the “Working with the v38 entity format” article: ids on v38 (live beta test, Dec 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 2-6.
