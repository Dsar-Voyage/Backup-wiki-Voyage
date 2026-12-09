---
id: effect/party-realm
kind: effect
title: "party-realm"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# party-realm

## What it is

Moves the party to a realm from a trigger.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It moves the party's current realm in game state. The matching condition is `party-realm`.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"party-realm"` |
| `operator` | enum | yes | `set` only |
| `value` | string | yes | A realm id |

```json
{ "type": "party-realm", "operator": "set", "value": "realm001" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): set to another realm, the realm changed but the region did not: the party stayed in a region of the old realm, at one of its locations, area shown by server id. The map did not move to the new realm's region.

Not tested yet: the effect with an unknown realm (discovery). Set region, location and area as well.

## Pitfalls

- **Resulting region, location and area** are undocumented; test it and pair it with a more specific party effect.
- **Unknown id:** not probed for the effect.
- **Undiscovered realms** stay hidden until discovered (prod Oct 26 note), which may matter if the effect moves the party into one.

## Branch notes

Same on prod, beta and alpha in the 2026-12-08 probe. The wiki has no announcement note for this effect.

## Related

- [`party-realm` condition](../conditions/party-realm.md)
- [`party-region`](party-region.md), [`party-location`](party-location.md)
- [`known-entity`](known-entity.md)
- [Places](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Wiki the “Places: hidden, discovered and moving” article (lists `party-realm` among the party-location effects).
- Patch note: undiscovered realms stay hidden, prod Oct 26, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 6.
