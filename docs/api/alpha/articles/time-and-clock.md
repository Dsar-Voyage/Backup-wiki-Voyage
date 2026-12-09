---
title: "Time and the clock"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Validator probes: every condition and effect type sent alone to POST /validate on prod, beta and alpha, 2026-12-08 (day, time-of-day and game-tick accepted; season and weather not)"
  - "Three example triggers (start time, night image, festival day) on the starter world, validated at the draft and publish stages on prod, beta and alpha: 0 errors, 0 warnings, 2026-12-08"
  - "Patch notes: trigger time controls on alpha (Oct 21), beta (Oct 23) and prod (Oct 26, 2026); sleep wake time (alpha, Oct 16); markup-only date lines (Oct 2026, all branches)"
  - "Live play logs, Sep 2026: the clock held at Day 1 Morning across about 800 km of flight; narration of hours passing moved Noon to Afternoon"
  - "Script-clock tests on test worlds, Oct-Dec 2026: story-text line format, a killed clock script left the clock about 20 days behind, time-skip parsing, date-slip guard retested 3 of 3"
  - "Date-tracking tests over 25 tester runs, Oct-Nov 2026"
  - "A trigger gated on game-tick = 0 once failed to fire in a fresh game, 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: tick +1 on each of 15 turns including travel, sleep and a one-hour wait; planning-phase scripts saw the time before the turn's change, state-phase scripts after it; time-of-day set to night held on the next turn"
  - "Live play on a private production test world (engine v38), round 5, Dec 9, 2026: a place with only a night location-image trigger kept the night image the next morning and on return; a paired morning trigger restored the day image; the time-of-day trigger fired every matching turn wherever the party was; the area image switched to night, and its return to day was not confirmed on screen"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: day subtract stopped at Day 1; a script-pushed function value did nothing; set midnight showed at the end of the turn, unseen by same-turn conditions, and night and midnight matched separately; game-tick equals 0 fired at the opening in the state phase, not in the planning phase"
summary: "Voyage keeps an in-game day counter and time of day that triggers can check and change, while the narration decides how much time passes."
---
Voyage keeps an in-game day counter and a time of day. Triggers can check both and change both. How much time passes in play, though, follows what the narration says, not distance or turn count. This page covers what the validator accepts, what we saw in play, and the pitfalls that cost us the most.

## What the world file holds

We found no clock setting in the official sources on any branch. The world settings and record fields have no day length, start time or calendar. Time lives in game state, and you work with it through trigger conditions and effects.

The engine keeps its own day counter ("Day N") and shows it with the time of day in the game header. Trigger time controls arrived in October 2026: [alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700), [beta, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1563307165496770641) and [prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067). The prod note says triggers can set the starting time, move the in-game clock forward and check the day counter.

## Time conditions

These three conditions are accepted on all three branches. See [Trigger conditions](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#time).

| Type | Operators | Value | Example |
| --- | --- | --- | --- |
| [`day`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-day) | `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual` | number | `{"type": "day", "operator": "greaterThanOrEqual", "value": 3}` |
| [`time-of-day`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-time-of-day) | `equals`, `notEquals`, `contains`, `notContains`, `regex` | string | `{"type": "time-of-day", "operator": "equals", "value": "evening"}` |
| [`game-tick`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-game-tick) | same as `day` | number | `{"type": "game-tick", "operator": "greaterThan", "value": 10}` |

The time-of-day values are the seven that the effect sets: `dawn`, `morning`, `noon`, `afternoon`, `evening`, `night` and `midnight`. The validator does not accept `season` or `weather` as condition types. To track a season, keep it in storage and read it with `read-string`.

In a December 2026 test on prod (engine v38), the game tick rose by exactly 1 on every one of 15 turns, the opening included as tick 0. Travel to another location, "I sleep until morning" (day 1 to day 2) and "I wait for one hour" (morning to noon) each still added 1. So the tick counts turns, not time: `day` and `time-of-day` change on their own, and a sleep or travel turn does not add extra ticks.

The same test showed when each phase sees the clock. A planning-phase script logged the day and time from before the turn's time change, and a state-phase script logged them after it. On the sleep turn the planning line read day 1 and the state line day 2. See [Trigger phases](trigger-phases.md).

## Time effects

| Type | Operators | Value | Example |
| --- | --- | --- | --- |
| [`day`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-day) | `add`, `subtract`, `set` | number | `{"type": "day", "operator": "add", "value": 1}` |
| [`time-of-day`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-time-of-day) | `set` only | one of the seven values | `{"type": "time-of-day", "operator": "set", "value": "evening"}` |

The validator's shape line for `day` also lists a function as a value (`value: (number | <function1>)`), as it does for `item-add` quantities and the `player-level`, `player-experience`, `player-skill` and `player-attribute` values. JSON has no function type, so a world file can only send a number there. In a round 6 prod test (December 2026), a script that pushed a `day` effect with a function as `value` changed nothing and logged no error.

Probes of the same round give the value rules: `set` 0 and `subtract` 5 validated, while `set` -2, `add` -1, `add` 1.5 and a `multiply` operator were errors. In play, `subtract` 1 took the clock from Day 2 to Day 1, and `subtract` 5 on Day 1 left it on Day 1: the day did not go to 0 or below. `day` conditions for 0 or less never matched.

A `time-of-day` `set` to `midnight` showed in the header ("Day 1 - Midnight") at the end of that turn, and that turn's narration already described midnight. A condition in the same turn still saw the old time. On the next turn `equals` `midnight`, the regex `^(night|midnight)$` and `contains` `night` matched, and `equals` `night` did not: `night` and `midnight` are separate values.

## Example triggers

These three triggers use the [starter world's](save-a-world.md) ids. Together with the starter world, they passed `POST /validate` at the draft and publish stages on prod, beta and alpha. Validation shows that the records are well formed. It does not show how they behave in play.

```json
{
  "name": "Start at dawn on day 1",
  "recurring": false,
  "conditions": [{ "type": "story-start", "operator": "equals", "value": "strt0001" }],
  "effects": [
    { "type": "time-of-day", "operator": "set", "value": "dawn" },
    { "type": "day", "operator": "set", "value": 1 }
  ]
}
```

```json
{
  "name": "Night image for the square",
  "recurring": true,
  "conditions": [
    { "type": "time-of-day", "operator": "equals", "value": "night" },
    { "type": "party-location", "operator": "equals", "value": "loc00001" }
  ],
  "effects": [
    { "type": "location-image", "location": "loc00001", "operator": "set",
      "value": "https://images.aidungeon.com/user_content/your-upload.png" }
  ]
}
```

```json
{
  "name": "Festival from day 3",
  "recurring": false,
  "conditions": [
    { "type": "day", "operator": "greaterThanOrEqual", "value": 3 },
    { "type": "time-of-day", "operator": "equals", "value": "evening" }
  ],
  "effects": [{ "type": "story", "instruction": "Lanterns go up for the festival." }]
}
```

A night image does not switch back by itself. The `location-image` effect has only the `set` operator on all three branches, so there is no reset effect. In a December 2026 prod test, a place with only a night trigger kept its night image the next morning, and still showed it when the party came back later that day. A second place with a paired morning trigger got its day image back the next morning. So pair every night trigger with a daytime trigger that sets the day image again. A trigger with only a `time-of-day` condition fires on every turn that matches, wherever the party is, and it changes the named place even when the party is somewhere else; add a `party-location` condition if you want it to run only there. In the same test the area image (`location-image` with `area`) switched to night as well. On the morning turn the area trigger fired, but the player's screen was still fading between the night and day art when the tester looked, so we have not confirmed that the area art returns cleanly. The `location-image` errors are in [Places](places.md#changing-a-place-s-image), and the same `time-of-day` condition can swap an NPC's portrait for the evening ([Portrait swaps](portrait-swaps.md#when-to-swap)). Area art shows only when the player turns it on in their settings. See [Region maps](region-maps.md#location-and-area-art-in-play).

## How time passes in play

- **Time does not follow distance.** In one test world, the clock held at Day 1 Morning across about 800 km of flight (September 2026).
- **It follows the narration only sometimes.** "Hours pass ... toward late afternoon" moved the clock from Noon to Afternoon. A 1,147 km travel leg moved it only from Morning to Noon.
- **Notes and sleep turns.** A trigger's note for the day is picked before a sleep turn moves the clock, so a note written for the eve of an event should give only the date. See [Trigger recipes](trigger-recipes.md#6-keep-the-date-from-drifting).
- **Wake time.** [An alpha note from October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953) says sleep narration better respects the wake time the player asks for. We found no matching line in the beta or prod notes.

## Pitfalls

**The clock lags the story.** If an event is gated on a time value, it can miss its turn. In one test world, the party reached an event site "after lunch" while its clock still read late morning. The event never started, and the narrator improvised it without the event's cast or costumes. That world's fix was to move the clock forward when the party reaches an event-only site.

**Killed clock scripts.** A clock script killed mid-turn once left the clock about 20 days behind the story for the rest of the game. Moving every-turn clock data into storage made the clock freeze. Give any clock a catch-up path. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html), [recipe 6](trigger-recipes.md#6-keep-the-date-from-drifting) and [Troubleshooting](troubleshooting.md).

**Reading time from the narration.** Several test worlds run a script clock that reads the story text. What we learned:

- `story-text` arrives as lines such as `Narrator: <focus:X> ...` and `Name: [tone] ...`. Until one script read only the narrator's lines, spoken lines moved or blocked its clock.
- `story-text` spans recent turns, so a date line the clock has already passed can be read again.
- A planning-phase script could not read the story text. Put narration readers in the state phase. See [Trigger phases and same-turn order](trigger-phases.md).
- One test world added a guard against date slips and parsing for 24-hour and non-English times. Retests passed 3 of 3 (December 2026).

**Time skips.** An AI `action` check judged "Twenty-one days later." not to be a skip. Gate skip commands with a typed `action-text` regex instead. The narrator also repeated the player's own number ("42 days pass.") over a note's capped number, unless the note stated the cap outright.

**Same-turn flags.** A typed `write-boolean` set by a clock trigger is not seen by other triggers' conditions in the same turn. See [recipe 4](trigger-recipes.md#4-chain-triggers-within-one-turn).

**Dates in prose.** The narrator cannot reliably count days on its own. Keep dates in a lore entry and a "days left" table. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html#tracking-dates-and-countdowns).

**Startup.** A trigger gated on `game-tick` = 0 once failed to fire in a fresh game. In round 6 (December 2026, prod), a state-phase trigger on `game-tick` `equals` 0 fired at the opening in three new games, and its planning-phase twin never did. Keep opening triggers in the state phase, and check your start triggers on turn 1.

**Date markup lines.** If your narrator writes markup-only lines such as `[DATE: …]`, voice narration skips them. The [alpha note](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1557817612145262774) says the lines stay visible on screen. The [prod](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218) and [beta](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1558243594559557632) notes say narration no longer stalls on them.

## Branch differences

The time conditions and effects, their operators and their values are the same on prod, beta and alpha today. The features reached alpha first (October 21), then beta (October 23), then prod (October 26). The alpha note also names area images and checking or changing the time of day. We found the wake-time note only in the alpha notes.

## Summary

- There are no clock settings. Use the `day`, `time-of-day` and `game-tick` conditions and the `day` and `time-of-day` effects.
- Time in play follows the narration, not distance, and it can lag behind the story.
- Give every clock a catch-up path, read narration only in the state phase, and gate skips with `action-text`.
- Keep dates in lore for the narrator, and check start triggers on turn 1.

**Read more:** [Trigger recipes](trigger-recipes.md#6-keep-the-date-from-drifting), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html), [Places: hidden, discovered and moving](places.md), [Portrait swaps](portrait-swaps.md), [Trigger phases and same-turn order](trigger-phases.md).
