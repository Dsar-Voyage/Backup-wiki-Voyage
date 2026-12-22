# Trigger effect `party-next-step-set` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## party-next-step-set

- <a id="f-effects-party-next-step-set-text"></a>`text`: string, required [validator]
- <a id="f-effects-party-next-step-set-source"></a>`source`: `objective` | `narrative-event`, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "party-next-step-set", "text": "Find the harbor master.", "source": "objective"}
```

### What it is

Sets the party's "Next Step" line, the current objective players see above the action box. It works without a quest id. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. The same text and `source` fields appear on a quest's `nextStep` and in `quest-next-step-set`. Players see it as "Next Step" (Beta Jun 29, 2026 note). [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): the line above the action box reads "Objective: ..."; only one line shows, and the party step replaced the quest's step. With `source: "narrative-event"` it showed an "Open active quest" button, was stored under Party > Next Step > Text, and stayed after the event ended. `quest-next-step-clear` also removed it. [tested prod v38 2026-12-09] [retest due]

Not tested yet: length limits in play. [not yet tested]

### Pitfalls

- **Both fields are required;** leaving out `source` or `text` fails the shape. [validator 2026-12-22]
- **No text length limit was probed** for this field; keep the line short and test long text before relying on it. [validator 2026-12-22]
- **No quest link.** It does not tie to a quest; a quest's own next step needs `quest-next-step-set` with a `questId`. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha. The Next Step display was announced on beta Jun 29, 2026. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Patch note: beta Jun 29, 2026 (Next Step display; the “Quests and story arcs” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 5, M2 step 7.
