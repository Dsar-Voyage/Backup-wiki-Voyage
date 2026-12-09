---
id: effect/party-location
kind: effect
title: "party-location"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-12-09 alpha v39 (rev 3), not isolated from engine travel
updated: 2026-12-09
published_because: [tested]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/places.html
---
# party-location

## What it is

Moves the party to a location from a trigger. Use it to start a scene in a given place or to relocate the party after an event.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It moves the party's current location in game state. The matching condition is `party-location`.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"party-location"` |
| `operator` | enum | yes | `set` only |
| `value` | string | yes | A location id |

```json
{ "type": "party-location", "operator": "set", "value": "loc00001" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026, planning-phase triggers that set `party-location` and `party-area` together:
- The narration won over the effect. At a cave, "I climb aboard the Drifting Barge." fired a trigger that set the party to the barge location and its deck. The narrator wrote that no barge was there; the header, the narration and the party's saved position (Party `Transform.parentId` = the cave's area, `ridingVehicle` false) stayed at the cave. Only the state-phase `party-location` and `party-area` conditions read the barge that turn.
- At the barge, the same trigger matched the place the party was already in; afterwards the Party's `ridingVehicle` flag was true (the narration had the player land on the deck, so the source of the flag is not isolated).
- Other uses ("I head home to Glassmarket Square.", "I take the road to Heron Ferry ...") ended where the trigger said, but the action text asked for the same trip, and the engine's own travel (Travel Update card) ran before the trigger. The effect alone was not isolated.

Related facts from the wiki and field notes:
- The engine applies the player's own movement before triggers run. Key one-shot moves on the `party-location` condition, not on the old area.
- In v38, location values are ids: a script's `check({ type: "party-location" })` returned the location id, not its name. (A v37 field notes note says the condition took names only, and a `regex` value was treated as a name and drew a validator warning; compare ids on v38 and re-test.)
- Test plan: set the effect from a typed trigger whose action text does not travel ("I wait"), confirm the location, the area and the scene strip afterward, and whether NPCs outside the party stay behind.

- Tested (v38, prod, round 6, Dec 9, 2026): with `party-area`, the header switched to the target at once, even during a travel encounter while the story stayed on the road. A party member followed; a non-party NPC stayed behind.

## Pitfalls

- **Names versus ids.** v38 values are ids. A script that compares to a name never matches.
- **Only party members travel** with the player; move other NPCs with `npc-placement` after arrival.
- **State-phase moves show next turn.** A planning-phase trigger can move the party on the same turn.
- **The narrator can undo it** (alpha v39): when the turn's narration keeps the party where it was, the move does not stick, although same-turn state-phase conditions see the new place. Pair the move with a story note or an action that agrees with it.
- **Unknown id:** not probed for this effect; the condition with a wrong id draws `invalid-reference` as a warning.

## Branch notes

Same on prod, beta and alpha in the 2026-12-08 probe. The wiki has no announcement note for this effect.

## Related

- [`party-location` condition](../conditions/party-location.md)
- [`party-area`](party-area.md), [`party-region`](party-region.md), [`party-realm`](party-realm.md)
- [`npc-placement`](npc-placement.md)
- [`location-move`](location-move.md) (moves a place)
- [When a party member is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html)
- [Trigger phases](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Wiki the “When a party member or companion is missing from the scene” article and the “Working with the v38 entity format” article: `party-location` returns an id on v38 (live beta test, Dec 2026).
- Field notes note: field notes.
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: a set to a place the narration denied did not stick (header, narration, saved Party `Transform` stayed); state-phase loggers read the new place that turn; Party `ridingVehicle` true after a set at a barge.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 7, 11.
