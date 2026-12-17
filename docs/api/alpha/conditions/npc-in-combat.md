# Trigger condition `npc-in-combat` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-in-combat

- <a id="f-conditions-npc-in-combat-npc"></a>`npc`: string, required [validator]
- <a id="f-conditions-npc-in-combat-operator"></a>`operator`: `equals` | `notEquals`, required [validator]
- <a id="f-conditions-npc-in-combat-value"></a>`value`: boolean, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-in-combat", "npc": "npc00001", "operator": "equals", "value": true}
```

### What it is

Checks whether an NPC is in combat. Use it for fight-only rules or to start boss music when combat begins. [official]

### Where it lives

An entry in the `conditions` list of a trigger (`triggerDefinitions` in the world file; see `TriggerDefinition` record). A trigger fires only when all of its conditions pass. A trigger holds at most 5 conditions: a sixth passes the draft stage and fails the publish stage with `game-state.limit.trigger-condition-count`. Phase: a trigger with no `action`, `action-text` or `action-success-level` condition runs in the state phase, after the turn (see trigger phases). [validator 2026-12-17]

### Shape

- `type`: `"npc-in-combat"`. [validator 2026-12-17]
- `npc`: string, required. An NPC id, or a selector: `anySceneNPC` or `anyPartyNPC` (conditions), which pair with `satisfyingNPCs` in an effect. A non-existent NPC id is only a warning (`references missing npcs`). [validator 2026-12-17]
- `operator`: `equals`, `notEquals`. Required. [validator 2026-12-17]
- `value`: boolean, required. [validator 2026-12-17]

Probed alone on prod, beta and alpha at the draft stage (2026-12-08): valid. No warnings. [validator 2026-12-08]

### How it works in play

- Tested (large-world combat tests, about 55 games, v37, 2026-11-14): `npc-in-combat` on `anySceneNPC` is true only on turns with an exchange of blows. Heal and lull turns inside a fight read false; after a narrated bout ends it can stay true for several quiet turns. [tested prod v37 2026-11-14] [retest due]
- A fight-only rule needs the flag plus evidence (health lost since the last tick, or fight words) and a short window after it. [tested prod v38 2026-12-09] [retest due]
- A trigger with this condition and a `music-track-set` `Fighting` effect validated on prod, beta and alpha (stock catalog in place). Alpha notes give boss music as a use. [validator 2026-12-17]
- Tested (v38, prod, round 6, Dec 9, 2026): both `anySceneNPC` and a named id matched on the fight turn and not before. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Treating the flag as a steady fight state; it flickers. Fix: add a health or text check and a window. [tested prod v38 2026-12-09] [retest due]
- `anySceneNPC` and `anyPartyNPC` select NPCs for a later `satisfyingNPCs` effect target; without such a condition `satisfyingNPCs` is the error `game-state.invariant.trigger-npc-selector`. [validator 2026-12-17]

### Branch notes

- Accepted with the identical shape on prod, beta and alpha (validator probe, 2026-12-08). [validator 2026-12-08]
- Patch notes: alpha Sep 17, beta Sep 21, prod Sep 28, 2026. [patch note, untested]

Evidence:
- Validator probe, Dec 8, 2026, prod, beta, alpha: `npc-in-combat` sent alone to `POST /validate` (draft stage); the shape and the example in Shape were identical on all three branches (wiki `docs/api/conditions.json`, `sources/<branch>/examples/conditions.json`).
- Live play, v37, large-world combat tests, Nov 14, 2026 (field notes).
- `POST /validate` of the music-track trigger, prod, beta, alpha, Dec 8, 2026 (the “Music and audio” article).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 step 5.
