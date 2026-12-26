# Trigger effect `time-of-day` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## time-of-day

- <a id="f-effects-time-of-day-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-time-of-day-value"></a>`value`: `dawn` | `morning` | `noon` | `afternoon` | `evening` | `night` | `midnight`, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "time-of-day", "operator": "set", "value": "evening"}
```

### What it is

A trigger effect that sets the world clock's time band (dawn, morning, and so on). A creator uses it to start a story at dawn, jump to evening for an event, or keep the band in step with a calendar. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition` (for example under a `story-start` condition). The matching `time-of-day` condition reads the band; the `day` effect sets the day. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha. The wiki's example triggers (`time-of-day set dawn` plus `day set 1` under a `story-start` condition) validated at draft and publish on all three (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026): a `time-of-day` set to `night` held on the next turn. The game tick rises by exactly 1 on every turn (15 turns, opening as tick 0, including travel, sleep and a one-hour wait), so the tick counts turns, not time; day and band change on their own. A planning-phase script saw the clock from before the turn's change, a state-phase script after it. [tested prod v38 2026-12-09] [retest due]

Also seen: a world that pushes `day` and `time-of-day` every turn kept the header equal to its own calendar (field notes, v37). In Sep 2026 play the clock held at Day 1 Morning across about 800 km of flight. [tested v37 2026-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): `set` midnight showed in the header ("Day 1 - Midnight") at the end of the turn, and that turn's narration already described midnight. A same-turn reader did not see it; next turn it read midnight. [tested prod v38 2026-12-09] [retest due]

Not tested yet: how it interacts with narrated time passing later. [not yet tested]

### Pitfalls

- The band follows the prose: the opening narration sets it (Morning if no time is named), and time does not follow travel distance. Name the time in the opening's first lines. [tested prod v38 2026-12-09] [retest due]
- There are only seven values; `season` and `weather` are not accepted. [tested prod v38 2026-12-09] [retest due]
- Pair it with a `day` effect when you also jump the calendar; a clock script killed mid-turn once left the clock about 20 days behind the story. [tested prod v38 2026-12-09] [retest due]
- The `<function1>` value type the validator lists for `day` does not exist for this effect (`value` is one of the seven words). [validator 2026-12-23]

### Branch notes

Same shape on prod, beta and alpha. Conflict between sources: the field notes' v36/v37 field note says "No effect sets" the time-of-day word. The validator probe of 2026-12-08 (all three branches) accepts the effect, and the v38 prod test shows it holding on the next turn, so the effect exists and works there; the field note most likely predates it. [tested prod v38 2026-12-08] [retest due]

Evidence:
- Validator probe and starter-world example triggers, prod/beta/alpha, Dec 8, 2026 (draft and publish).
- Live play, private production test world, engine v38, Dec 8-9, 2026: tick +1 per turn on 15 turns; `time-of-day` set to `night` held on the next turn; planning vs state phase clock.
- Field notes: time-of-day word follows the prose (v36, v37); header equals calendar when pushed every turn.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 12.
