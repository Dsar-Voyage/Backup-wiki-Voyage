---
id: effect/npc-health
kind: effect
title: "npc-health"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38 (one test)
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html
---
# npc-health

## What it is

Changes an NPC's current health from a trigger. Use it to heal or damage an NPC, revive a downed companion or make an enemy retreat.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. `npc` is an `NPC` record id. The conditions `npc-health` and `npc-health-percent` read it.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"npc-health"` |
| `npc` | string | yes | NPC id (or a group selector, below) |
| `operator` | enum | yes | `add`, `subtract`, `multiply`, `divide`, `set` |
| `value` | number | yes | Number |

```json
{ "type": "npc-health", "npc": "npc00001", "operator": "subtract", "value": 10 }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe.

NPC selectors (alpha patch note, Sep 14 and Oct 16, 2026): effects can address `allSceneNPCs` or `allPartyNPCs`, and `satisfyingNPCs` targets only the NPCs that met all the trigger's NPC conditions (needs an `anySceneNPC` or `anyPartyNPC` condition). The validator probe used a plain NPC id; of the selectors, `satisfyingNPCs` validated in the wiki's recipes. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Live prod v38 test, Dec 2026: a trigger set a party companion's health to 0; in the same turn the wiki's revive recipe (`npc-health` condition on `anyPartyNPC` at or below 0, effect `satisfyingNPCs` set 10) fired. The player saw one card, "loses 90 health" then "recovers 10 health". The companion never showed a downed label. The recipe did not fire again on later turns. The `story` line in the same effect list was not played out that turn; she got up in the next reply.
- v37 notes: a downed party member cannot be moved the same turn (`npc-placement` `moveAway` was ignored on the tick the NPC reached 0). A companion held at 1 health still acted when ordered. Companion health is not shown to players or in the state editor, so it is hard to observe.
- Tested (v38, prod, round 6, Dec 9, 2026): `multiply` 0.5 gave 25.5 (fractions kept); `divide` 4 on 11 showed a card "loses 11.25" but stored 2.75 (unexplained). `allSceneNPCs` `subtract` 5 hit every scene NPC, the party member included (a golem at 0 showed "Dead" and stayed on the strip); off-scene NPCs and the player were untouched.
- Tested (v38, prod, round 6, Dec 9, 2026): `set` 0 on an off-scene NPC: 0 health, no card, no story. A companion set to 0 with no revive: "Near Death", then "Dying"; she kept talking and stayed behind when the party moved.
- Not tested yet: a companion knocked out in a real fight; why divide stored one point less than the card.

## Pitfalls

- **`satisfyingNPCs` without a selecting condition:** error `game-state.invariant.trigger-npc-selector`: `triggerDefinitions.<trigger id> effect "npc-health" uses satisfyingNPCs without an anySceneNPC or anyPartyNPC condition to select them.`
- **Narrated wounds** are often not in engine health; the engine's own heal can refill the patient.
- **Off-scene harm** from summarized turns can drop a canon character; use a per-name `npc-health-percent` trigger.

## Branch notes

Same shape on prod, beta and alpha. The NPC trigger controls were announced on alpha Sep 14, 2026; the `satisfyingNPCs` targeting on alpha Oct 16 and prod Oct 23, 2026.

## Related

- [`npc-health` condition](../conditions/npc-health.md)
- [`npc-health-percent` condition](../conditions/npc-health-percent.md)
- [`npc-in-party`](npc-in-party.md), [`npc-placement`](npc-placement.md)
- [NPC records](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html)
- [Endings, death and permadeath](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/endings-and-death.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probe of the revive trigger and `satisfyingNPCs` error, prod, beta, alpha, draft and publish, Dec 8, 2026 (the “Trigger recipes” article).
- Patch notes: alpha Sep 14 and Oct 16, 2026.
- Live test: private production test world, engine v38, Dec 2026, revive after a set to 0 (wiki recipe 11).
- Field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 steps 3-4, 7-9.
