---
id: effect/party-next-step-set
kind: effect
title: "party-next-step-set"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html
---
# party-next-step-set

## What it is

Sets the party's "Next Step" line, the current objective players see above the action box. It works without a quest id.

## Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. The same text and `source` fields appear on a quest's `nextStep` and in `quest-next-step-set`. Players see it as "Next Step" (Beta Jun 29, 2026 note).

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"party-next-step-set"` |
| `text` | string | yes | The line shown to players |
| `source` | enum | yes | `objective`, `narrative-event` |

```json
{ "type": "party-next-step-set", "text": "Find the harbor master.", "source": "objective" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

Not tested yet in this library's sources. Test plan: set it from a trigger, read the Next Step line in play, set a second one and confirm it replaces the first, then clear it, and compare `source: objective` with `source: narrative-event`. The wiki's quest guide and its narrative-event guide list the effect with `source: "objective"` and `source: "narrative-event"`.

## Pitfalls

- **Both fields are required;** leaving out `source` or `text` fails the shape.
- **No text length limit was probed** for this field; keep the line short and test long text before relying on it.
- **No quest link.** It does not tie to a quest; a quest's own next step needs `quest-next-step-set` with a `questId`.

## Branch notes

Same on prod, beta and alpha. The Next Step display was announced on beta Jun 29, 2026.

## Related

- `party-next-step-clear`
- [`quest-next-step-set`](quest-next-step-set.md)
- [Quests and story arcs](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/quests-and-arcs.html)
- [Narrative events](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrative-events.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Patch note: beta Jun 29, 2026 (Next Step display; the “Quests and story arcs” article).
