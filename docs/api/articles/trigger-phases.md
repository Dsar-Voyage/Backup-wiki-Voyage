---
title: "Trigger phases and same-turn order"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Validator and live play, Sep-Dec 2026 (25-tester rounds on one event chain)"
  - "Trigger logs showing state-phase moves arriving the next turn, Dec 2026"
  - "Validator condition probe (conditions.json) on prod, beta and alpha, 2026-12-08: npc-in-scene, npc-region, npc-realm, npc-type, skill-value, action-success-level and npc-relationship-stage accepted"
  - "POST /validate of an action-success-level trigger on the starter world, draft and publish, prod, beta and alpha, 2026-12-08: valid; combined with a story condition it is error trigger-action-success-level-story"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Sep 2), Production (Sep 14, 2026)"
  - "Live play evidence comes from prod and beta worlds; alpha is covered by validation only"
  - "Live play logs, Nov 2026: on travel turns, planning conditions were checked before the engine traveled and planning scripts ran after"
  - "Test worlds before v38, 2026: a derived value lagged a tick when its trigger was listed before the trigger that changed the source; scripts listed last were skipped on busy turns"
  - "v38 test worlds, Dec 2026: npc-in-scene read from script check() is keyed by NPC id (generated NPCs get random 8-character ids); engine placements of story-named NPCs landed after state-phase triggers"
  - "Test rounds, Nov-Dec 2026: a typed write-boolean was not seen by other triggers' conditions the same turn; a flag set by a script-based dispatcher did chain within the turn; a value a state-phase script saved in storage was read by planning-phase triggers the next turn; a planning-phase script read story-text as empty"
summary: "Voyage runs triggers in two phases: the PLANNING phase and the STATE phase."
---
Voyage runs triggers in two phases: the PLANNING phase and the STATE phase. Knowing which phase a trigger uses, and the order of events within a turn, helps your story effects, flags, movement triggers, and resource clamps work as you expect.

## Planning phase vs. state phase

A trigger's phase controls when its output reaches the narrator.

| Phase | Triggers that run here | When output reaches the narrator |
| --- | --- | --- |
| PLANNING | Triggers with an `action`, `action-text`, or `action-success-level` condition | Same turn (story effects) |
| STATE | All other triggers (run after the turn) | Following turn (story notes) |

If you have a mechanical trigger that needs to run in the planning phase instead of the state phase, move it into planning with:

```
phase: "planning"
```

The `phase` field takes `planning` or `state` ([Alpha, September 2](../alpha/changelog.html#r-1544874259526983750)).

### The action-success-level condition

[`action-success-level`](../conditions.html#c-action-success-level) reacts to the player's [skill-check outcome](../engine/skill-checks.md#reacting-to-the-tier-action-success-level). It is named in the [Alpha, September 2](../alpha/changelog.html#r-1544874259526983750) notes and reached prod on [September 14](../prod/changelog.html#r-1549167909933293568). The validator condition probe accepts it on all three branches, and a direct check did too: on 2026-12-08, a trigger with `{ "type": "action-success-level", "operator": "equals", "value": "Critical Success" }` and a `story` effect validated at draft and publish on prod, beta and alpha.

You cannot put it on the same trigger as a `story` or `story-text` condition. That is an error on all three branches:

```text
game-state.invariant.trigger-action-success-level-story: Trigger "<trigger id>" cannot combine action-success-level with story or story-text. Put the story check on a separate trigger.
```

The value is a tier name. Tier names, operators and warnings are in [Skill checks](../engine/skill-checks.md).

## Same-turn order and resource clamps

Within a turn, movement, triggers, and narrator resource changes happen in this order:

1. **Player movement**: The engine applies the player's own movement before triggers run. On travel turns the logs showed a split: planning-phase conditions were checked before the engine traveled, and planning-phase scripts ran after it (November 2026).
2. **PLANNING phase triggers**: Triggers in the planning phase run, so their story effects reach the narrator on the same turn.
3. **STATE phase triggers**: All other triggers run after the turn, and their story notes reach the following turn.
4. **AI-driven resource changes**: Changes the narrator applies, such as a strain or mana cost, land after state-phase triggers. Resource records are covered in [Levels, XP, abilities and resources](../reference/progression.md#resources).

Because AI-driven resource changes land after state-phase triggers, a clamp on that resource has to run in the planning phase of the next turn.

## Sharing values between triggers in the same turn

Whether a value written by one trigger is available to other triggers in the same turn depends on how you write it. This is what our test rounds showed:

- **Typed `write-boolean`**: A flag written by one trigger with a typed `write-boolean` effect is not visible to other triggers' conditions in the same turn.
- **A script-set flag**: A flag set by a script-based dispatcher trigger did chain to other triggers within the same turn.
- **Script `storage`**: `storage` is shared across triggers. A value a state-phase script saved was read by planning-phase triggers on the next turn.
- **`story-text` in planning**: A planning-phase script read `story-text` as empty. Anything that must see the narration belongs in the state phase.

- **List order within a phase**: Triggers in one phase ran in the order the world lists them. A value derived by a trigger listed before the trigger that changed its source lagged one tick, and on busy turns the scripts listed last were the ones skipped (both seen before v38). In v38 the list order is each record's `Order` component; see [Working with the v38 entity format](../guides/v38-entities.md#ordering-records). We have not retested run order on v38.

We have not tested every order of scripts within one phase, and one script-to-script handoff in the same phase failed ([Trigger scripts](../engine/trigger-scripts.md#effect-cap-per-trigger)), so don't build a same-phase handoff without checking it in play.

> **Warning**: Do not gate follow-up triggers on a typed `write-boolean` flag written by a starter trigger in the same turn. To other triggers' conditions, that flag is still false. Gate follow-up triggers on the same conditions as the starter trigger instead.

## Movement triggers and travel intent

Because the engine applies the player's own movement before triggers run, keep these two behaviors in mind:

- A trigger keyed on `party-area` equal to the old area misses when the player's action walks elsewhere. Key one-shot moves on `party-location` instead.
- When the player says "I leave", Voyage's own travel intent may pick a different neighboring area than your trigger expected.

To check where an NPC is rather than where the party is, the validator also accepts [`npc-in-scene`](../conditions.html#c-npc-in-scene), [`npc-region`](../conditions.html#c-npc-region), [`npc-realm`](../conditions.html#c-npc-realm) and [`npc-type`](../conditions.html#c-npc-type) on all three branches, and [`skill-value`](../conditions.html#c-skill-value) checks a skill level. Of these, only `npc-in-scene` has been used in our tests, read from scripts with `check()` on v38 test worlds (December 2026):

- The scene is keyed by NPC id. People the game generates during play get random 8-character ids, so a script that looks for them by name misses them.
- The engine's own placements of NPCs the story names land after the state-phase triggers. A state-phase check right after the story saw none of the stray NPCs that testers saw on screen (0 in 4 turns); only the next turn's planning-phase triggers could react to them.

We have not tested `npc-region`, `npc-realm`, `npc-type` or `skill-value` in play. If an NPC is placed but missing from the scene, see [When a party member or companion is missing](../guides/party-member-missing.md).

## Summary

- Triggers with an `action`, `action-text`, or `action-success-level` condition run in the PLANNING phase (same-turn story effects). All other triggers run in the STATE phase after the turn (next-turn story notes), unless you move a mechanical trigger with `phase: "planning"`.
- `action-success-level` validated on all three branches; it cannot share a trigger with a `story` or `story-text` condition.
- A typed `write-boolean` is not visible to other triggers' conditions in the same turn, so gate follow-up triggers on the starter's conditions. A script-set flag did chain within the turn, and script `storage` is shared across triggers (a state-phase value was read by planning triggers the next turn). Planning-phase scripts see `story-text` as empty.
- Within a phase, triggers ran in the order the world lists them (seen before v38; in v38 that order is the `Order` component).
- Player movement runs before triggers, so key one-shot moves on `party-location` instead of checking `party-area` against the old area.
- When the player says "I leave", Voyage's own travel intent may pick a different neighboring area than your trigger expected.
- AI-driven resource changes land after state-phase triggers, so run a clamp on that resource in the planning phase of the next turn.

**Read more:** [Trigger scripts](../engine/trigger-scripts.md), [Trigger recipes](../guides/trigger-recipes.md), [Skill checks](../engine/skill-checks.md), [Narrative events](../guides/narrative-events.md), [Levels, XP, abilities and resources](../reference/progression.md), [The scene strip and NPC placement](../engine/scene-strip.md).
