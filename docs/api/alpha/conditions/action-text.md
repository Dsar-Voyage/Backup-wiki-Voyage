# Trigger condition `action-text` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-15 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## action-text

- <a id="f-conditions-action-text-operator"></a>`operator`: `equals` | `notEquals` | `contains` | `notContains` | `regex`, required [validator]
- <a id="f-conditions-action-text-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "action-text", "operator": "contains", "value": "festival"}
```

### What it is

Compares the player's typed action text against a string. Use it for exact commands such as a skip phrase, where the AI `action` judge is unreliable. A trigger with this condition runs in the planning phase. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with this condition runs in the planning phase, so its `story` effects reach the narrator the same turn (see trigger phases). [validator 2026-12-15]

### Shape

- `type`: `"action-text"`. [validator 2026-12-15]
- `operator`: `equals`, `notEquals`, `contains`, `notContains`, `regex`. Required. [validator 2026-12-15]
- `value`: string, required. Capped at 100 characters (JSON-escaped). [validator 2026-12-15]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (field notes, v37, 2026-10-19): regex values take no flags; spell case as `[Ss]kip`. [tested prod v37 2026-10-19] [retest due]
- In a script, `check({type:'action-text'})` returns entries shaped `'Name: action'`, so never anchor a pattern with `^`. [tested prod v38 2026-12-09] [retest due]
- An always-true `action-text` regex runs on every turn (travel turns too) and moves the trigger into the planning phase. [tested prod v38 2026-12-09] [retest due]
- A pattern reads words, not intent: "killing time" matched a violence pattern, and "I will not take a job that kills civilians" counted as a crime. Add negative lookaheads for idioms you find. [tested prod v38 2026-12-09] [retest due]
- Heavy every-turn scripts can stand down on a skip turn with a typed `action-text` `notContains` `"kip"` condition. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): case-sensitive. `equals` with the exact text, an anchored regex and `notContains` matched; lowercase `equals`/`contains` and an uppercase keyword did not. The story log showed the action unchanged. [tested prod v38 2026-12-09] [retest due]

Still needs a live test: multiplayer per-character action reads. [not yet tested]

### Pitfalls

- Typed condition values are capped at 100 characters, counted in JSON-escaped form (a backslash counts twice). One oversized value made the engine discard every trigger mutation of that phase ("Trigger mutations discarded ... exceeds the 100 character limit"), and the draft validator once missed it (field notes, v37, 2026-10-19). Fix: keep `len(json.dumps(value)) - 2 <= 100`. [tested prod v37 2026-10-19] [retest due]
- Case-insensitive flags such as `(?i)` are not supported. Fix: `[Ss]kip`. [tested prod v38 2026-12-09] [retest due]
- Anchored patterns never match in a script's `check` because of the `Name:` prefix. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Multiplayer: on alpha, `check()` can take `perCharacter: true` for `action` and `action-text` (alpha, Nov 18, 2026 patch note); prod and beta notes of Nov 18-19 mention per-player actions in scripts. Not tested here. [tested 2026-11-18] [retest due]

Evidence:
- Live play, v37 (field notes, Oct 19, 2026): operators, no regex flags, `Name: action` format, always-true regex.
- Wiki the “Trigger scripts: how they run and how they fail” article: multiplayer `perCharacter` (alpha, Nov 18, 2026).
- Not re-tested on v38.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M3 step 8: case-sensitive matching.
