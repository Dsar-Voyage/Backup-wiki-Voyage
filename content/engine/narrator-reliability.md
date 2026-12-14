---
title: "Getting reliable behavior from the narrator"
section: engine
branches: [prod, beta]
verified: 2026-12-14
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "About 50 test games of a multi-round tournament event, Nov 2026"
  - "Date-tracking tests over 25 tester runs, Oct-Nov 2026"
  - "Trait length note: reported by the Voyage team to a creator, Oct 2026; not independently measured"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: a trait rule placed after character 1,040 of narrative effects was followed on 2 of 6 turns; a short trait's rule on 2 of 3"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed on 4 of 8 turns, always together with a rule at character 480"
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

A [narrative event](../guides/narrative-events.md) can frame such a sequence, but many-step events still needed the step counter and per-step notes above; see [What we saw in play](../guides/narrative-events.md#what-we-saw-in-play).

## Tracking dates and countdowns

Dates drift. Naming today's weekday next to a target date bled into it, and "the next day it is N-1" got subtracted twice. For the engine's own day counter and time of day, and how triggers read and change them, see [Time and the clock](../engine/time-and-clock.md).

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

The Voyage team first reported that the narrator reads only the first 1,000 characters of a trait's narrative effects, and on December 14, 2026 reported that this limit is gone. The validator still enforces a 6,000-character limit on description plus narrative effects. In one December 2026 test on prod, a rule placed after character 1,040 of a 1,110-character text was still followed on 2 of 6 turns, about as often as a short trait's rule (2 of 3), so the cut may be looser than reported. A round 6 test went further: a rule placed after character 1,500 of one trait's narrative effects was followed on 4 of the 8 turns after the trait was added, every time together with a rule at character 480 of another trait, and neither appeared after the traits were removed. So in our tests the narrator saw text well past 1,000 characters, as the lifted limit now confirms. Put the rules the narrator must follow first anyway, and keep flavor in the description. Traits, trait categories and the character creator are covered in [Character creation](../guides/character-creation.md).

## Summary

- Replace multi-turn tallies with fixed teams, a fixed order, per-step story notes, an AI story check on step end (never a recap) advancing a step counter, next-turn announcements, and a final "it is over" note.
- Date drift stayed away in testing with a lore entry named after the event with the date written out, a day-by-day "days left" table, and short date notes.
- Never put example values in a rule, and phrase notes as background facts rather than lines to speak.
- Put rules the narrator must follow first in a trait's narrative effects and keep flavor in the description. The 1,000-character read limit is gone (Dec 14, 2026); the validator's 6,000-character limit remains.

**Read more:** [Narrative events](../guides/narrative-events.md), [Time and the clock](../engine/time-and-clock.md), [Character creation](../guides/character-creation.md), [Trigger recipes](../guides/trigger-recipes.md), [Narrator instructions and NPC intents](../guides/narrator-and-intents.md).
