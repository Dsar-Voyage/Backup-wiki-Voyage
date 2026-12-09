---
id: effect/party-region
kind: effect
title: "party-region"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# party-region

## What it is

Moves the party to a region from a trigger.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It moves the party's current region in game state. The matching condition is `party-region`.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"party-region"` |
| `operator` | enum | yes | `set` only |
| `value` | string | yes | A region id |

```json
{ "type": "party-region", "operator": "set", "value": "regn0001" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): the party landed in the region with location and area both the string "Wilderness" and a "Traveled North" card.

Not tested yet: which NPCs stay in scene, and the map view after the move.

## Pitfalls

- **What location and area result** is not documented; test it, and pair it with `party-location` if you need a definite place.
- **Unknown id:** not probed for the effect.
- **Do not confuse with `location-move`,** which moves a place into a region.

## Branch notes

Same on prod, beta and alpha in the 2026-12-08 probe. The wiki has no announcement note for this effect.

## Related

- [`party-region` condition](../conditions/party-region.md)
- [`party-location`](party-location.md), [`party-realm`](party-realm.md)
- [`location-move`](location-move.md)
- [Places](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Wiki the “Places: hidden, discovered and moving” article (lists `party-region` among the effects that change the party's location, as opposed to moving a place).
- Field notes and field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 4.
