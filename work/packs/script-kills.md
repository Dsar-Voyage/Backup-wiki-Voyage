title: Script kills and the object budget
section: engine
branches: [prod, beta]
verified: 2026-10-25
evidence:
- "Same 20-turn route replayed by automated testers on a large production world and a private copy, with 9 builds of different trigger/storage shapes, Oct 2026"
FACTS:
- In a very large world, scripts can be killed mid-turn even when each one is fast. In testing, the kill rate followed the NUMBER OF OBJECTS (trigger records plus storage arrays/objects) loaded into the script isolate, not the size in bytes.
- Measured kill rates (kills per turn, same route): published-size build with about 1.1 MB of triggers and ~4,500 trigger arrays/objects: 0.1. Adding ~600 KB of storage as long STRINGS: 0.24. Adding ~470 KB of storage as many small ROW arrays: 0.94. Full story with 1.55 MB of triggers: 0.92.
- What brought it back to about 0.12 kills per turn with the full story: fold many per-event script triggers into a few dispatcher triggers that have typed gates (so they run only when they have work); store each storage value as ONE JSON string per key and parse it on demand; keep each event's follow-up triggers packed in storage and add them only while the event is active, removing them when it ends.
- What made it worse: folding script-less typed triggers into every-turn scripts; moving the data of every-turn critical scripts (a clock, event starts) into storage (the clock froze); any collector or interpreter script that runs every turn.
- Small fixes can creep the count back up (dozens of small typed triggers added later doubled the rate), so measure after each release.
