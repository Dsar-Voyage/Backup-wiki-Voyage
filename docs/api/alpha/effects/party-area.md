# Trigger effect `party-area` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## party-area

- <a id="f-effects-party-area-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-party-area-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "party-area", "operator": "set", "value": "area0002"}
```

### What it is

Moves the party to another area of its current location from a trigger. Use it for scripted scene changes inside a place. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It moves the party's current area in game state. The matching condition is `party-area`. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- v37 production play, 2026-11-17: a typed `party-area` effect lost to the narrator's own `<arrival>` into another area on the same turn. [tested prod v37 2026-11-17] [retest due]
- The engine applies the player's own movement before triggers run, so a trigger keyed on `party-area` equal to the old area misses when the player's action walks elsewhere; key one-shot moves on `party-location` instead. [tested alpha v39 2026-12-09] [retest due]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: from the wilderness, a planning-phase trigger set `party-area` alone to an area of another location (the Toll Booth of Heron Ferry), with the action text "I wander off toward the toll booth." The party ended at Heron Ferry, Toll Booth (header, `party-location` and `party-area` all agreed, Travel Update "The party has arrived at Heron Ferry."). But a planning-phase script that ran before this trigger already read Heron Ferry and the Toll Booth, so the engine's own travel did the trip; the effect alone was not isolated. [tested alpha v39 2026-12-09] [retest due]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: `party-area` set together with `party-location` to a place the narration said was not there did not stick (see `party-location` effect). [tested alpha v39 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): set to an area of another location, the party traveled there (travel card), a party member came along, the scene cast changed, and the location's faction was discovered. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: the effect alone with no competing travel or arrival (action text "I wait"). [not yet tested]

### Pitfalls

- **The narrator can override it** by writing its own arrival into another area on the same turn, or by keeping the party where it was (alpha v39). [tested alpha v39]
- **Value is an id.** An area id from another location was not probed; check it in a test before relying on it. [validator 2026-12-21]
- **Do not key one-shot moves on the old area;** use `party-location`. [tested alpha v39 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha in the 2026-12-08 probe. The wiki has no announcement note for this effect. [validator 2026-12-08]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Wiki the “Trigger phases and same-turn order” article: player movement runs before triggers (live play and validator, Sep-Dec 2026).
- Live test: production v37, Nov 17, 2026 (field notes: typed `party-area` loses to the narrator's `<arrival>`).
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: area of another location set alone after the engine had already traveled there; a set the narration denied did not stick.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 3.
