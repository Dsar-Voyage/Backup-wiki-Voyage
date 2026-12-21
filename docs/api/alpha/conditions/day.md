# Trigger condition `day` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## day

- <a id="f-conditions-day-operator"></a>`operator`: `equals` | `notEquals` | `greaterThan` | `lessThan` | `greaterThanOrEqual` | `lessThanOrEqual`, required [validator]
- <a id="f-conditions-day-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "day", "operator": "greaterThanOrEqual", "value": 3}
```

### What it is

Compares the in-game day counter ("Day N"). Use it for calendar events, day windows that keep a script asleep, and deadlines. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Changed by the `day` effect effect. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-21]

### Shape

- `type`: `"day"`. [validator 2026-12-21]
- `operator`: `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual`. Required. [validator 2026-12-21]
- `value`: number, required. [validator 2026-12-21]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, Dec 8-9, 2026): a planning-phase script saw the day from before the turn's time change, and a state-phase script saw it after. On a "I sleep until morning" turn the planning line read day 1 and the state line day 2. [tested prod v38 2026-12-09] [retest due]
- Tested (Sep 2026): the day counter held at Day 1 across about 800 km of flight; the narration of time passing is what moves it. [tested 2026-09] [retest due]
- A typed day window on a dispatcher keeps it asleep outside its rows (field notes, v37, 2026-10). [tested v37 2026-10] [retest due]
- A state-phase script cannot see last turn's day once the planning phase changed it; keep your own copy of last turn's value. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: typed condition (not script `check`) in planning vs state phase on v38. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: readers for `<= 0`, `< 0`, `= 0` and `>= 3` correctly never matched (the day never went below 1), so the phase question had no positive case. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- The engine keeps its own clock and moves it by itself: a world with its own calendar saw header Day 434 over a stored Day 408. Fix: set `day` from the world calendar after any trigger that moves it. [tested prod v38 2026-12-09] [retest due]
- A script killed mid-turn once left the clock about 20 days behind the story. Fix: give the clock a catch-up path. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch notes: alpha Oct 21-22, beta Oct 23, prod Oct 26, 2026 (triggers can check and set time of day and the day counter). [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `day` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, private production test world (engine v38), Dec 8-9, 2026: planning vs state phase view of day (the “Time and the clock” article).
- Script-clock tests on test worlds, Oct-Dec 2026; field notes v37 Oct 26, 2026.
- Patch notes: alpha Oct 21-22, beta Oct 23, prod Oct 26, 2026.
