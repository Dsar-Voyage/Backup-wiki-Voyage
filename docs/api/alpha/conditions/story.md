# Trigger condition `story` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## story

- <a id="f-conditions-story-query"></a>`query`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "story", "query": "The party reaches the docks."}
```

### What it is

Asks the engine's AI judge a yes/no question about the story (for example "The party reaches the docks.") and passes when the answer is yes. Use it for events that have no clean typed signal. It is the only condition that reads meaning rather than state. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). The system attaches an `embeddingId` to the condition itself; Studio may warn "Unknown field 'embeddingId'" and a PUT that strips them gets them back. [validator 2026-12-21]

### Shape

- `type`: `"story"`. [validator 2026-12-21]
- `query`: string, required. The question the judge answers. Up to 1,000 characters, checked only at publish (`game-state.limit.trigger-item-text`); the draft stage accepted 1,600 and 3,000. [validator 2026-12-21]
- There is no `operator` and no `value`. [validator 2026-12-21]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (field notes, v37, 2026-11-13): a story check lands one turn late. An effect that depended on a story check applied the turn after the narration first showed the thing, and held for one wind-down turn. Plan for that lag. [tested prod v37 2026-11-13] [retest due]
- Tested (about 50 test games of a tournament event, Nov 2026): phrase the query as "did *this* step end?" and add that a recap does not count. A narrator-judged question double-counted recap turns. Pair the story check with a typed counter (`read-number`) for sequences. [tested prod v37 2026-11] [retest due]
- Tested (field notes, v37): every typed + story condition pair gets story-checked, including unset `read-boolean` conditions that pass as false. A missing effect is not proof the trigger never fired; read the logs for the turn where the condition first passed. [tested prod v37 2026-11-13] [retest due]
- A trigger with a `story` condition counts as a semantic trigger (500 per world at publish), not a mechanical one (4,000). [tested prod v37 2026-11-13] [retest due]

Still needs a live test: story check timing on v38; how the judge treats a query that names an NPC by name vs id. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: the NPC the query named was absent and did not speak, so the reader correctly stayed silent; the flag-gated later variant never fired either. [tested 2026-12-09] [retest due]

### Pitfalls

- A `story` condition on the same trigger as `action-success-level` is an error: `game-state.invariant.trigger-action-success-level-story` ("Put the story check on a separate trigger."). Fix: split into two triggers. [validator 2026-12-21]
- A query longer than 1,000 characters passes the draft stage and fails publish with `game-state.limit.trigger-item-text`. Fix: stay at or under 1,000. [validator 2026-12-21]
- A recap of an earlier event can satisfy the question. Fix: write "A recap of an earlier match does not count." into the query. [tested prod v37 2026-11-13] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- No branch differences found. [validator 2026-12-21]

Evidence:
- Live play, v37 test worlds (field notes, Nov 13, 2026): story checks one turn late; typed + story pairs story-checked.
- About 50 test games of a multi-round event, Nov 2026 (the “Trigger recipes” article recipe 5).
- Validator test, Dec 8, 2026, prod, beta, alpha: `query` of 1,000 characters passed and 1,001 failed at publish (the “Limits” article).
- Not tested on v38 live play yet.
