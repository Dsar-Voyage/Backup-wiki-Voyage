---
title: "Trigger phases and same-turn order"
section: engine
branches: [prod, beta]
verified: 2026-12-03
evidence:
  - "Validator and live play, Sep-Dec 2026 (25-tester rounds on one event chain)"
  - "Trigger logs showing state-phase moves arriving the next turn, Dec 2026"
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

## Same-turn order and resource clamps

Within a turn, movement, triggers, and narrator resource changes happen in this order:

1. **Player movement**: The engine applies the player's own movement before triggers run.
2. **PLANNING phase triggers**: Triggers in the planning phase run, so their story effects reach the narrator on the same turn.
3. **STATE phase triggers**: All other triggers run after the turn, and their story notes reach the following turn.
4. **AI-driven resource changes**: Changes the narrator applies, such as a strain or mana cost, land after state-phase triggers.

Because AI-driven resource changes land after state-phase triggers, a clamp on that resource has to run in the planning phase of the next turn.

## Sharing values between triggers in the same turn

Whether a value written by one trigger is available to other triggers in the same turn depends on how you write it:

- **Typed `write-boolean`**: A flag written by one trigger with a typed `write-boolean` is not visible to other triggers' conditions in the same turn.
- **Script `storage`**: Data written to `storage` by a script is shared with later triggers in the same turn.

> **Warning**: Do not gate follow-up triggers on a typed `write-boolean` flag written by a starter trigger in the same turn. To other triggers' conditions, that flag is still false. Gate follow-up triggers on the same conditions as the starter trigger instead.

## Movement triggers and travel intent

Because the engine applies the player's own movement before triggers run, keep these two behaviors in mind:

- A trigger keyed on `party-area` equal to the old area misses when the player's action walks elsewhere. Key one-shot moves on `party-location` instead.
- When the player says "I leave", Voyage's own travel intent may pick a different neighboring area than your trigger expected.

## Summary

- Triggers with an `action`, `action-text`, or `action-success-level` condition run in the PLANNING phase (same-turn story effects). All other triggers run in the STATE phase after the turn (next-turn story notes), unless you move a mechanical trigger with `phase: "planning"`.
- A typed `write-boolean` is not visible to other triggers' conditions in the same turn, so gate follow-up triggers on the starter's conditions. By contrast, `storage` written by a script is shared with later triggers in the same turn.
- Player movement runs before triggers, so key one-shot moves on `party-location` instead of checking `party-area` against the old area.
- When the player says "I leave", Voyage's own travel intent may pick a different neighboring area than your trigger expected.
- AI-driven resource changes land after state-phase triggers, so run a clamp on that resource in the planning phase of the next turn.
