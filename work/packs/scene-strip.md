title: The scene strip and NPC placement (v38)
section: engine
branches: [prod, beta]
verified: 2026-12-03
evidence:
- "Test builds on a private copy, Dec 2026: 20 NPCs placed in the party's area, 9-14 shown; moveHere put 10 of 11 missing NPCs on the strip"
FACTS:
- The row of NPC portraits shown in a scene is the save's `partyState.sceneNPCs`.
- In v38 an NPC joins the strip when the story names them, and stays while they are in the same place as the party. Placement alone (an NPC's location/area equal to the party's) does not show them: in a test with 20 placed NPCs, only 9-14 were shown.
- The effect `{ "type": "npc-placement", "npc": "<id>", "operation": "moveHere" }` is valid in v38 and puts the NPC on the strip (its counterpart is `moveAway`; there is no other scene effect).
- A state-phase trigger's moves show on the NEXT turn.
- Mind the 10-effects-per-trigger cap when moving a whole group: split the moves across follower triggers.
