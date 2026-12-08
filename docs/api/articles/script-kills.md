---
title: "Script kills and the object budget"
section: engine
branches: [prod, beta]
verified: 2026-10-25
evidence:
  - "Same 20-turn route replayed by automated testers on a large production world and a private copy, with 9 builds of different trigger/storage shapes, Oct 2026"
summary: "In a very large world, your scripts can be killed mid-turn even when each one is fast."
---
In a very large world, your scripts can be killed mid-turn even when each one is fast. In testing, the kill rate followed the number of objects loaded into the script isolate, not the size in bytes. Managing that object count helps you keep mid-turn script kills low as your world grows.

## Why object count matters more than byte size

The object count includes trigger records plus storage arrays and objects loaded into the script isolate. Storing data as many small objects can raise your kill rate far more than storing larger byte values in fewer objects.

The table below shows measured kill rates, in kills per turn, along the same route:

| Build | Kill rate (kills per turn) |
| --- | --- |
| Published-size build (about 1.1 MB of triggers, ~4,500 trigger arrays/objects) | 0.1 |
| Adding ~600 KB of storage as long strings | 0.24 |
| Adding ~470 KB of storage as many small row arrays | 0.94 |
| Full story with 1.55 MB of triggers | 0.92 |
| Full story after the changes below | about 0.12 |

Compare the two storage tests. Adding ~470 KB as many small row arrays pushed the kill rate to 0.94 kills per turn. Adding ~600 KB as long strings used more bytes, yet the kill rate stayed at 0.24.

## What lowered the kill rate

Three changes brought the full story back to about 0.12 kills per turn:

- **Use gated dispatcher triggers.** Fold many per-event script triggers into a few dispatcher triggers that have typed gates, so they run only when they have work.
- **Pack storage into JSON strings.** Store each storage value as one JSON string per key and parse it on demand.
- **Keep follow-up triggers packed in storage.** Add each event's follow-up triggers only while the event is active, and remove them when it ends.

> **Warning**: Small fixes can creep your object count back up over time. In testing, dozens of small typed triggers added later doubled the kill rate, so measure after each release.

## What made it worse

In testing, several patterns made script kills worse:

- **Folding script-less typed triggers into every-turn scripts.**
- **Moving the data of every-turn critical scripts into storage.** Doing this for scripts such as a clock or event starts made things worse; in testing, the clock froze.
- **Any collector or interpreter script that runs every turn.**

## Summary

- In testing on a very large world, mid-turn script kills followed the number of objects (trigger records plus storage arrays/objects) loaded into the script isolate, not the size in bytes.
- Storage shape matters: adding ~470 KB as many small row arrays resulted in 0.94 kills per turn, compared to 0.24 for ~600 KB as long strings.
- In the tested build, a full-story route went from 0.92 to about 0.12 kills per turn after switching to dispatcher triggers with typed gates, storing one JSON string per key parsed on demand, and loading follow-up triggers from storage only while an event is active.
- Avoid every-turn collector or interpreter scripts, do not fold script-less typed triggers into every-turn scripts, and do not move the data of every-turn critical scripts (like a clock or event starts) into storage.
- Measure after each release, because small additions such as dozens of small typed triggers can double the kill rate.
