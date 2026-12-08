title: Trigger phases and same-turn order
section: engine
branches: [prod, beta]
verified: 2026-12-03
evidence:
- "Validator and live play, Sep-Dec 2026 (25-tester rounds on one event chain)"
- "Trigger logs showing state-phase moves arriving the next turn, Dec 2026"
FACTS:
- Triggers with an action, action-text or action-success-level condition run in the PLANNING phase, so their story effects reach the narrator on the same turn.
- All other triggers run in the STATE phase, after the turn; their story notes reach the FOLLOWING turn. A mechanical trigger can be moved into planning with `phase: "planning"`.
- A typed `write-boolean` written by one trigger is NOT visible to other triggers' conditions in the same turn. Gate follow-up triggers on the same conditions as the starter (the flag is still false), not on the flag it writes.
- `storage` written by a script IS shared with later triggers in the same turn.
- The engine applies the player's own movement BEFORE triggers run. A trigger keyed on `party-area` equal to the old area misses when the action walks elsewhere; key one-shot moves on `party-location` instead.
- AI-driven resource changes (for example a strain or mana cost the narrator applies) land AFTER the state-phase triggers. A clamp on that resource has to run in the planning phase of the next turn.
- When the player says "I leave", Voyage's own travel intent may pick a different neighbouring area than your trigger expected.
