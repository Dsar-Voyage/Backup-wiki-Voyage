# Trigger effect `location-hidden` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## location-hidden

- <a id="f-effects-location-hidden-location"></a>`location`: string, required [validator]
- <a id="f-effects-location-hidden-operator"></a>`operator`: `set` | `toggle`, required [validator]
- <a id="f-effects-location-hidden-value"></a>`value`: boolean, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "location-hidden", "location": "loc00001", "operator": "set", "value": false}
```

### What it is

Hides a location from the map and journal, or reveals it again. Use it to keep a place secret until a trigger fires. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It sets the same flag as `Location.hidden` (on alpha, `Discovery.hidden`). It works on locations only. No condition reads the hidden flag. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. `toggle` with no `value` validated. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Live prod v38 test, Dec 8-9, 2026: a location that was known but hidden did not appear on the map or in the journal. `location-hidden` `set` false put it in the journal. Hidden wins over known. [tested prod v38 2026-12-09] [retest due]
- v37 production play (2026-10-19): a hidden place could not be reached by name; the party stayed where it was. Hide and reveal with typed triggers on the first turn rather than in the location data, so a story start at that place never begins hidden. A hide trigger waits while the party is in the place. [tested prod v37 2026-10-19] [retest due]
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:
  - `set` false on a known, hidden location (it was off the map while its `known-entity` condition read true): the map named it after the turn, with no card or notice, and the party traveled there by name in one turn. The save then showed `Discovery.hidden` false.
  - `set` true on a known location while the party stood in it: the header did not change, the map still listed it after that turn and in the middle of the next one, and it was gone from the map after the party had traveled away. Its `known-entity` condition stayed true. The save never showed `Discovery.hidden` true for it, before or after the party left. [tested alpha v39 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `toggle` on the location the party stood in was skipped, log line "location-hidden: skipped hiding the party's current location"; the party stayed. Whether it applies after the party leaves was not checked on prod. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: `toggle` on a place the party is not in; whether the party can travel back by name to a place hidden behind it on alpha; the journal entry of a place hidden after a visit. [not yet tested]

### Pitfalls

- **A region or area id** draws the warning `game-state.invariant.invalid-reference` ("references missing locations"). Warning only; the world validates and the effect does nothing. [validator 2026-12-18]
- **A story start whose only location is hidden** draws an `invalid-choice` warning; the start place becomes hidden once the party leaves unless a trigger reveals it. [validator 2026-12-18]
- **No `region-hidden`, `realm-hidden` or `area-hidden` effect and no `location-hidden` condition**; all fail as unknown types on every branch. [validator 2026-12-18]
- **Hiding the place the party is in** shows no change until the party leaves (alpha v39, v37 notes agree). Do not expect the map to update that turn. [tested alpha v39]
- **Hidden is not unknown:** the `known-entity` condition stays true for a hidden place. Track "hidden now" with your own flag if a trigger needs it, since no condition reads hidden. [tested alpha v39 2026-12-09] [retest due]
- **Do not check the save** (`Discovery.hidden`) to see whether a place is hidden on alpha: it did not show a hide set during play. [tested alpha]

### Branch notes

Same on prod, beta and alpha; alpha v39 live play (Dec 9, 2026) matched prod for hide-wins-over-known and reveal. Hidden locations announced alpha Oct 14, beta Oct 16, prod Oct 19, 2026. On alpha the starting flag is `Discovery.hidden`; the validator also accepts `Discovery.hidden` on other entity kinds, which shows the schema allows it, not that the engine uses it. [tested alpha v39 2026-12-09] [retest due]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes with wrong ids and a story start on a hidden location, prod, beta, alpha, Dec 8, 2026 (the “Places: hidden, discovered and moving” article).
- Patch notes: alpha Oct 14, beta Oct 16, prod Oct 19, 2026.
- Live test: private production test world, engine v38, Dec 8-9, 2026: hidden wins over known.
- Live test: production v37, Oct 19, 2026: hidden place unreachable by name (field notes, Locations and maps).
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: `set` false revealed a known hidden location on the map (reached by name next turn); `set` true while the party was inside took effect on the map only after the party left; known stayed true; `Discovery` in the save showed the unhide but not the hide.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 13.
