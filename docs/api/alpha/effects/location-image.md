# Trigger effect `location-image` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## location-image

- <a id="f-effects-location-image-location"></a>`location`: string, required [validator]
- <a id="f-effects-location-image-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-location-image-value"></a>`value`: string, required [validator]
- <a id="f-effects-location-image-area"></a>`area`: string, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "location-image", "location": "loc00001", "operator": "set", "value": "https://images.aidungeon.com/user_content/your-upload.png"}
```

### What it is

Changes the picture of a location, or of one of its areas, during play. Use it for a town at night, in ruins or in a festival. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. It overrides what is stored in the place's `images.establishingShot.imageUrl`. Region map art is not affected; there is no effect for it. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. The wiki example trigger (night image, `time-of-day` equals `night` plus `party-location`) validated at the draft and publish stages on all three branches. A short `uploads/<uid>/<file>` link also validated; an off-site link failed. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Round 5 (2026-12-09, prod v38): a night image does not switch back by itself. A place with only a night `location-image` trigger kept the night image the next morning and on return. A paired morning trigger restored the day image. A trigger with only a `time-of-day` condition fires every matching turn wherever the party is and still changes the named place; add `party-location` to limit it. The area image switched to night; its return to day was not confirmed on screen (crossfade still running). [tested prod v38 2026-12-09] [retest due]
- v37 production play (about 70 tester games, 2026-10-27): area and location images set by a trigger show in the place card and switch the same turn. [tested prod v37 2026-10-27] [retest due]
- The full-screen backdrop and the card thumbnail are different images: testers saw the card change with the area while the backdrop kept the location's main image. [tested prod v38 2026-12-09] [retest due]
- Area art shows only when the player turns that display option on. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a short `uploads/<uid>/<file>` value was stored as the full `https://images.aidungeon.com/user_content/<uid>/images/uploads/<file>` link and shown as the location card and background. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: an area image with `area` and a short link. [not yet tested]

### Pitfalls

- **Off-site link or empty value:** error `game-state.invariant.trigger-location-image-url`: "location-image must use an official Latitude image-hosting URL." Use the full official link. [validator 2026-12-21]
- **An `area` outside the location:** error `game-state.invariant.trigger-location-image-area` ("Area ... not found in location ..."). Use an area id of that location. [validator 2026-12-21]
- **A region id as `location`:** warning "references missing locations". [validator 2026-12-21]
- **Reset:** pair a night trigger with a day trigger that sets the approved image again; nothing restores it automatically. [tested prod v38 2026-12-09] [retest due]
- Link in storage records is shortened by the server (`uploads/<uid>/<file>`); trigger values keep the full link. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape and messages on prod, beta and alpha. Announced alpha Oct 21 and prod Oct 26, 2026 (the wiki changelog entries for those dates; the July and August "location-image pins" lines are an unrelated editor change). [patch note, untested]

Evidence:
- Live play, private production test world (engine v38), round 5, Dec 9, 2026: night image kept next morning and on return; paired morning trigger restored day; time-of-day trigger fires every matching turn anywhere; area night set worked, area day return unconfirmed
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes of link forms, bad area, bad location: prod, beta, alpha, draft and publish, Dec 8, 2026 (the “Region maps and world maps” article, the “Places: hidden, discovered and moving” article).
- Patch notes: alpha Oct 21 and prod Oct 26, 2026.
- Live test: production v37, Oct 27, 2026 (field notes, 2.52.1 section; card versus backdrop).
- Earlier pattern: field notes, per-place time-of-day image dispatchers.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 step 14.
