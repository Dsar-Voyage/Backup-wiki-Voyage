# Trigger condition `story-text` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## story-text

- <a id="f-conditions-story-text-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-story-text-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "story-text", "operator": "contains", "value": "festival"}
```

### What it is

Compares the stored story text against a string with `equals`, `contains` or `regex`. Use it for a literal word or phrase the narration must contain, as a cheaper and more predictable test than the AI `story` question. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see trigger-definition). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-08]

### Shape

- `type`: `"story-text"`. [validator 2026-12-08]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-08]
- `value`: string, required. Capped at 100 characters (JSON-escaped). [validator 2026-12-08]

Minimal example (probed condition): [validator 2026-12-08]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (Nov-Dec 2026 test rounds): a planning-phase script reads `story-text` as empty. Anything that must see the narration belongs in the state phase. [tested 2026-12]
- Tested (field notes, v37, 2026-10-20): the stored story is not what the screen shows. It reads `Narrator: <focus:Name> Wednesday, July 10, early morning, ...`, with paragraphs split by blank lines, dialogue in `Name: ...` paragraphs, and inline tags such as `<focus:...>` and `<arrival>`. A date parser anchored at the start never matched. Read the stored text by splitting on blank lines, keeping narrator paragraphs, stripping labels and tags, and taking the latest match. [tested v37 2026-10-20] [retest due]
- Not tested: how a typed `story-text` condition behaves when it sits in a trigger that also runs in the planning phase. [not yet tested]

Still needs a live test: typed story-text condition inside a planning-phase trigger; regex flags. [not yet tested]

### Pitfalls

- `story-text` together with `action-success-level` on one trigger is an error: `game-state.invariant.trigger-action-success-level-story`. Fix: separate triggers. [validator 2026-12-08]
- Anchoring a regex with `^` fails because of the `Narrator:` label and tags. Fix: do not anchor. [validator 2026-12-08]
- Typed condition values are capped at 100 characters, counted in JSON-escaped form (a backslash counts twice). One oversized value made the engine discard every trigger mutation of that phase ("Trigger mutations discarded ... exceeds the 100 character limit"), and the draft validator once missed it (field notes, v37, 2026-10-19). Fix: keep `len(json.dumps(value)) - 2 <= 100`. [validator 2026-10-19]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]

Evidence:
- Test rounds, Nov-Dec 2026: planning-phase script saw `story-text` empty (the “Trigger scripts: how they run and how they fail” article, the “Trigger recipes” article).
- Field notes (v37, Oct 20, 2026): stored-story format.
- Validator error text: the “Troubleshooting: symptom, cause, fix” article.
