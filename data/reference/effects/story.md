---
id: effect/story
kind: effect
title: "story"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html
---
# story

## What it is

A trigger effect that hands the narrator an instruction (a "story note") to follow in the next narration. A creator uses it to make the story show a change, name a time or place, or steer a scene when a trigger fires.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md), or in a [`QuestTrigger`](../components/quest-trigger.md); scripts push it with `effects.push({ type: "story", instruction: "..." })`. A [`story` condition](../conditions/story.md) is a different thing: it takes a `query`, not an `instruction`.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"story"` |
| `instruction` | string | yes | the note, at most 1,000 characters (checked only at publish) |

```json
{ "type": "story", "instruction": "Bells ring across the harbor as the festival opens." }
```

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). Used inside the wiki's quest, narrative-event, portrait-swap and trigger-builder examples, which validated at draft and publish on all three.

Limit: a `story` effect's `instruction` may be 1,000 characters; 1,000 passed and 1,001 failed with `game-state.limit.trigger-item-text`, at publish only (2026-12-08). A line break counts as 1.

## How it works in play

Tested (Nov-Dec 2026, prod and beta worlds, engine v37 and v38):

- A trigger with an `action`, `action-text` or `action-success-level` condition runs in the planning phase, so its story note reaches the narrator the same turn. All other triggers run in the state phase, after the turn, and their story notes reach the following turn.
- One trigger applies at most 10 effects a turn, counting effects its script pushes. A script that pushed 11 moves and a story note applied 10 moves; the 11th move and the note were lost. Put the story note first.
- Pairing a portrait swap with a `story` note naming the NPC makes the narrator show the change once; after the story has shown it, it carries forward.
- Story notes from triggers do not steer NPC intents; a running narrative event's beats do (v37, 2026-10-26).
- A planning-phase script reads `story-text` as empty; the narration is visible only in the state phase.

- Tested (v38, prod, round 6, Dec 9, 2026): a note of about 960 characters was obeyed down to its last sentence (a requested detail appeared).

## Pitfalls

- A note over 1,000 characters passes a draft validation and fails at publish. The field notes saw a 1,058-character note fail.
- Do not put an example value or a number in a story note that you do not want repeated; example values get copied into the story.
- `story-text` and `story` are condition types; `story-text` is not an effect (the validator lists it as not an effect type).
- Put the most important effect first so the 10-effect cap cuts something else.

## Branch notes

Same shape and limit on prod, beta and alpha.

## Related

- [``story` condition`](../conditions/story.md), [``story-text` condition`](../conditions/story-text.md)
- [`npc-portrait`](npc-portrait.md)
- [`Trigger phases and same-turn order`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-phases.html), [`Trigger scripts: how they run and how they fail`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-scripts.html), [`Trigger recipes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/trigger-recipes.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026; limit probe (1,000 / 1,001), Dec 8, 2026.
- Wiki "Trigger phases", "Trigger recipes", "Portrait swaps": test rounds Nov-Dec 2026 (phases, 10-effect cap, story-text empty in planning).
- Field notes: effect cap (v36, v37), story notes do not steer intents (v37, Oct 26, 2026), 1,058-character failure.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M2 step 13.
