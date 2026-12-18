# Trigger effect `day` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## day

- <a id="f-effects-day-operator"></a>`operator`: `add` | `subtract` | `set`, required [validator]
- <a id="f-effects-day-value"></a>`value`: number, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "day", "operator": "add", "value": 1}
```

### What it is

Moves the world's day counter ("Day N" in the header). A creator uses it to keep the engine's clock in step with a calendar the world tracks itself, or to skip days after a time jump. [official]

### Where it lives

A trigger effect: in `TriggerDefinition.effects`, `QuestTrigger` effects, and in effect lists a trigger script pushes. It pairs with the `day` condition and the `time-of-day` effect. No world setting holds a clock; the day lives in game state. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. It also validated as `{ "type": "day", "operator": "set", "value": 1 }` inside a start-of-story trigger on all three branches at the draft and publish stages (0 errors, 0 warnings, 2026-12-08). One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Tick versus day: on a prod v38 test world the game tick rose by 1 on each of 15 turns, including travel, "I sleep until morning" (day 1 to day 2 happened on its own) and "I wait for one hour". The tick counts turns; `day` is a separate counter that moves with the narration. [tested prod v38] [retest due]
- Phases: a planning-phase script saw the day from before the turn's time change; a state-phase script saw it after. On the sleep turn the planning line read day 1 and the state line day 2. [tested prod v38 2026-12-09] [retest due]
- Clock push (v37, prod, 2026-10-26/27): the engine keeps its own clock and moves it by itself. A world that pushed `day` and `time-of-day` every turn kept the header equal to its stored clock; a header that disagreed with the narration meant the stored band moved, not the engine. [tested prod v37 2026-10-26] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `subtract` 1 took Day 2 to Day 1; `subtract` 5 on Day 1 left Day 1 (no 0, no negative). A script that pushed a `day` effect with a function `value` changed nothing and logged no error. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `set` 0 and `subtract` 5 are valid; `set` -2, `add` -1, `add` 1.5 and `multiply` are schema errors. Values are non-negative whole numbers; operators add, subtract, set. [validator 2026-12-09]
- Not tested yet: `set` 0 in play. [not yet tested]

### Pitfalls

- **The narration moves the clock too.** Time does not follow travel distance and lags the story. Give any clock a catch-up path (a state-phase script that pushes `day` when the narration says days passed). [tested prod v38 2026-12-09] [retest due]
- **Timing.** A trigger's story note is picked before a sleep turn moves the clock, so write date notes for the eve of an event with the date only. [tested prod v38 2026-12-09] [retest due]
- **Startup.** A trigger gated on `game-tick` = 0 once failed to fire in a fresh game; check start triggers on turn 1. [tested prod v38 2026-12-09] [retest due]
- **Function values.** The validator lists a function as a value; a world file cannot send one. A script that pushed one (round 6) changed nothing, with no error. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha. The wiki records the time controls reaching alpha October 21, beta October 23 and prod October 26, 2026 (wiki changelog entries for those dates). [validator 2026-10-26]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Patch note: trigger time controls, alpha Oct 21, beta Oct 23, prod Oct 26, 2026 (the “Time and the clock” article).
- Live test: private production test world, engine v38, Dec 8-9, 2026: tick +1 per turn, sleep turn day 1 to 2, phase visibility of the clock (the “Time and the clock” article evidence).
- Live test: production v37, Oct 26-27, 2026: header follows a clock pushed every turn (field notes, "Production release 2.52.1").
- Field notes note: field notes, World clock (Native Sync and Native Follow push `day` and `time-of-day`).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 11, probe P15.
