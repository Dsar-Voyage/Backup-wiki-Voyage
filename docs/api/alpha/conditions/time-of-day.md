# Trigger condition `time-of-day` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## time-of-day

- <a id="f-conditions-time-of-day-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-time-of-day-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "time-of-day", "operator": "equals", "value": "evening"}
```

### What it is

Compares the time-of-day band. Use it for night-only scenes, shop hours and swapping images or portraits by time. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Changed by the `time-of-day` effect effect. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-21]

### Shape

- `type`: `"time-of-day"`. [validator 2026-12-21]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-21]
- `value`: string, required. The seven bands are `dawn`, `morning`, `noon`, `afternoon`, `evening`, `night`, `midnight`. [validator 2026-12-21]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Round 5 (2026-12-09, prod v38): a night image does not switch back by itself. A place with only a night `location-image` trigger kept the night image the next morning and on return. A paired morning trigger restored the day image. A trigger with only a `time-of-day` condition fires every matching turn wherever the party is and still changes the named place; add `party-location` to limit it. The area image switched to night; its return to day was not confirmed on screen (crossfade still running). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, Dec 8-9, 2026): setting time-of-day to night held on the next turn. Narration of hours passing moved Noon to Afternoon; "I wait for one hour" moved morning to noon. [tested prod v38 2026-12-09] [retest due]
- Tested (v38): the planning phase sees the band from before the turn's change, the state phase after it. [tested prod v38 2026-12-09] [retest due]
- Tested (field notes, v36-v37): the band follows the prose; the opening names it (Morning if it names none); distance does not move it. [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): after `time-of-day` set midnight, next-turn readers `equals` midnight, regex `^(night|midnight)$` and `contains` "night" matched; `equals` night did not. Night and midnight are separate bands. A same-turn reader did not see the change. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- The validator has no `season` or `weather` condition type. Fix: track them with `read-string`. [validator 2026-12-21]
- Field notes written in Oct 2026 (v36-v37) say no effect sets the band. That was before trigger time controls reached prod on Oct 26, 2026; on v38 the `time-of-day` effect works (see Branch notes). [tested prod v37 2026-10-26] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Source conflict: field notes (v36-v37, before Oct 26) say no effect sets time of day; the patch notes (alpha Oct 22, prod Oct 26) and the v38 live test say it can be set. Live play on v38 supports the effect. [tested prod v38] [retest due]

Evidence:
- Live play, private production test world (engine v38), round 5, Dec 9, 2026: night image kept next morning and on return; paired morning trigger restored day; time-of-day trigger fires every matching turn anywhere; area night set worked, area day return unconfirmed
- Validator probe, Dec 8, 2026, prod, beta, alpha: `time-of-day` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026 (the “Time and the clock” article).
- Field notes, v36-v37, Oct 26, 2026: band follows prose.
- Three example triggers validated draft and publish on prod, beta, alpha, Dec 8, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 12.
