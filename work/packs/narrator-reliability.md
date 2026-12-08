title: Getting reliable behaviour from the narrator
section: engine
branches: [prod, beta]
verified: 2026-11-05
evidence:
- "About 50 test games of a multi-round tournament event, Nov 2026"
- "Date-tracking tests over 25 tester runs, Oct-Nov 2026"
- "Trait length note: reported by the Voyage team to a creator, Oct 2026; not independently measured"
FACTS:
- The narrator cannot keep a tally over many turns. Rules like "each team fights once" did not hold: it redrew teams, repeated example text, leaked one group's roster into another, stopped early or ran on. A narrator-judged counter double-counted on recap turns.
- What passed 3 of 3: fixed teams and a fixed order; a story note per step that says exactly what happens now and previews the next step; an AI story check on THAT step's end (never a recap) advancing a step counter; announcing the next step only on the turn AFTER one ends (same-turn announcements were made under the stale note); a final "it is over" note.
- Never put example values in a rule: they get copied into the story.
- Dates drift: naming today's weekday next to a target date bled into it, and "the next day it is N-1" got subtracted twice. What held: a lore entry named after the event with the date written out, a day-by-day "days left" table, and short notes like "the raid is on the evening of Saturday, August 3. Today is Saturday, July 27: the raid is 7 days from today."
- Instructions such as "anyone who gives a count uses that number" leak into dialogue. Phrase notes as background facts, not lines to speak.
- Reported by the Voyage team: the narrator reads only the first 1,000 characters of a trait's narrative effects, although the validator only enforces a 6,000-character limit on description plus narrative effects. Put the rules the narrator must follow first and keep flavour in the description.
