# Trigger effect `party-region` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## party-region

- <a id="f-effects-party-region-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-party-region-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "party-region", "operator": "set", "value": "regn0001"}
```

### What it is

Moves the party to a region from a trigger. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It moves the party's current region in game state. The matching condition is `party-region`. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): the party landed in the region with location and area both the string "Wilderness" and a "Traveled North" card. [tested prod v38 2026-12-09] [retest due]

Not tested yet: which NPCs stay in scene, and the map view after the move. [not yet tested]

### Pitfalls

- **What location and area result** is not documented; test it, and pair it with `party-location` if you need a definite place. [tested prod v38 2026-12-09] [retest due]
- **Unknown id:** not probed for the effect. [validator 2026-12-23]
- **Do not confuse with `location-move`,** which moves a place into a region. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha in the 2026-12-08 probe. The wiki has no announcement note for this effect. [validator 2026-12-08]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Wiki the “Places: hidden, discovered and moving” article (lists `party-region` among the effects that change the party's location, as opposed to moving a place).
- Field notes and field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 4.
