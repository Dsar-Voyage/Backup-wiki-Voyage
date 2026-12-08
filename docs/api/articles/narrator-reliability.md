---
title: "Getting reliable behaviour from the narrator"
section: engine
branches: [prod, beta]
verified: 2026-11-05
evidence:
  - "About 50 test games of a multi-round tournament event, Nov 2026"
  - "Date-tracking tests over 25 tester runs, Oct-Nov 2026"
  - "Trait length note: reported by the Voyage team to a creator, Oct 2026; not independently measured"
summary: "The narrator in Voyage cannot reliably track multi-turn tallies or dates on its own."
---
The narrator in Voyage cannot reliably track multi-turn tallies or dates on its own. Rules phrased the wrong way can also leak into the story. Structuring multi-step events, dates, notes, and traits around the patterns below worked in the reported tests.

## Tracking multi-step events

The narrator cannot keep a tally over many turns. Rules like "each team fights once" did not hold: the narrator redrew teams, repeated example text, leaked one group's roster into another, stopped early, or ran on. A narrator-judged counter also double-counted on recap turns.

What passed 3 of 3 was a fixed step-by-step setup:

- Use fixed teams and a fixed order.
- Write a story note per step that says exactly what happens now and previews the next step.
- Advance a step counter with an AI story check on that step's end, never on a recap.
- Announce the next step only on the turn after one ends, because same-turn announcements were made under the stale note.
- Close the sequence with a final "it is over" note.

## Tracking dates and countdowns

Dates drift. Naming today's weekday next to a target date bled into it, and "the next day it is N-1" got subtracted twice.

Three patterns held in the date tests:

- Keep a lore entry named after the event with the date written out.
- Use a day-by-day "days left" table.
- Add short notes like this:

```text
the raid is on the evening of Saturday, August 3. Today is Saturday, July 27: the raid is 7 days from today.
```

## Writing notes that do not leak

Instructions such as "anyone who gives a count uses that number" leak into dialogue. Phrase your notes as background facts, not lines to speak.

> **Warning**: Never put example values in a rule. They get copied into the story.

| What failed | What held |
| --- | --- |
| Rules like "each team fights once" and narrator-judged counters | Fixed teams, a fixed order, per-step story notes, and an AI story check on step end (never a recap) |
| Announcing the next step on the same turn | Announcing the next step only on the turn after one ends |
| Today's weekday next to a target date, or "the next day it is N-1" | A lore entry with the date written out, a day-by-day "days left" table, and short date notes |
| Dialogue instructions and example values | Background facts with no example values |

## Ordering trait narrative effects

As reported by the Voyage team, the narrator reads only the first 1,000 characters of a trait's narrative effects, although the validator only enforces a 6,000-character limit on description plus narrative effects. Put the rules the narrator must follow first, and keep flavor in the description.

## Summary

- Replace multi-turn tallies with fixed teams, a fixed order, per-step story notes, an AI story check on step end (never a recap) advancing a step counter, next-turn announcements, and a final "it is over" note.
- Date drift stayed away in testing with a lore entry named after the event with the date written out, a day-by-day "days left" table, and short date notes.
- Never put example values in a rule, and phrase notes as background facts rather than lines to speak.
- Put rules the narrator must follow first in a trait's narrative effects and keep flavor in the description, given the reported 1,000-character narrator read limit versus the validator's 6,000-character limit.
