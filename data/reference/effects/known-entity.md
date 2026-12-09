---
id: effect/known-entity
kind: effect
title: "known-entity"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# known-entity

## What it is

Marks a realm, region, location, faction or NPC as known or unknown to the party. Use it to reveal a place or character at a story beat.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It sets the live known flag whose starting value is `initialKnown` (on alpha, `Discovery.initialKnown`). The `known-entity` condition reads it. On alpha the effect does not rewrite `Discovery.initialKnown` in the save (live play, Dec 9, 2026).

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"known-entity"` |
| `entity` | string | yes | Id of an NPC, faction, realm, region or location |
| `operator` | enum | yes | `set`, `toggle` |
| `value` | boolean | no | Used with `set` |

```json
{ "type": "known-entity", "entity": "loc00001", "operator": "set", "value": true }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. An area id draws a warning (below). One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Live prod v38 test, Dec 2026: `set` false on a location the party had already seen changed nothing visible; it stayed in the journal. To take a location away use `location-hidden`.
- Revealing a location with `known-entity` gave no discovery XP (`locationDiscoveryXP`); the first visit came with a story event worth XP.
- Other discovery paths seen in the same test: a place named in the story was discovered; a region and its realm were discovered when named; a location the story never named stayed undiscovered; moving a location into an undiscovered region (party aboard) made the region known.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: `set` true on an unknown location from a typed (planning-phase) trigger. A planning-phase `known-entity` condition read false on that same turn and true on the next turn and every later turn. After the turn the map named the location (one "Unknown" pin took its name). No discovery card or notice appeared. The save's `Discovery.initialKnown` stayed false.
- Tested (v38, prod, round 6, Dec 9, 2026): `set` true on a faction and an NPC worked (next-turn readers); `toggle` on an unknown location made it known; `toggle` on a known, visited location left it known. A same-turn reader did not see it. The runtime known flag is not shown in the State Editor.
- Not tested yet: `set` true on a region on alpha.

## Pitfalls

- **An area id** draws the warning `game-state.invariant.invalid-reference`: "references missing known NPCs, factions, realms, regions, or locations". It is only a warning, so the world still validates and the effect points at nothing.
- **Hidden wins over known.** A known but hidden location stays off the map and journal; use `location-hidden`.
- **Realms and regions** have no hidden effect; `known-entity` is the only trigger control.
- **Same-turn reads:** a planning-phase condition did not see the new value until the next turn (whether a state-phase condition sees it the same turn is not tested). Gate follow-up triggers a turn later.
- **No notice:** the reveal is silent (no card); have the story or a story note say what the party learned.

## Branch notes

Same on prod, beta and alpha. On alpha the starting flag moves into the `Discovery` component (`initialKnown`); the effect is unchanged, and live play on alpha v39 (Dec 9, 2026) matched prod. Related notes: region discovery by mention (alpha Oct 28, beta Oct 29, prod Nov 2, 2026).

## Related

- [`known-entity` condition](../conditions/known-entity.md)
- [`location-hidden`](location-hidden.md)
- [`Discovery` component](../components/discovery.md)
- [Places: hidden, discovered and moving](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes with right and wrong ids, starter world, prod, beta, alpha, Dec 8, 2026 (the “Places: hidden, discovered and moving” article).
- Live test: private production test world, engine v38, Dec 8-9, 2026: `set` false on a known location changed nothing; story mentions discovered places; moved location made a region known.
- Live test noted in the “Levels, XP, abilities and resources” article: no XP from revealing a location with this effect.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: `set` true on an unknown location; condition false same turn, true next turn; map named it; no card; `Discovery.initialKnown` unchanged in the save.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 15.
