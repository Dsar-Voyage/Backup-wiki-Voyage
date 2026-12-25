# Trigger effect `player-resource` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-resource

- <a id="f-effects-player-resource-resource"></a>`resource`: string, required [validator]
- <a id="f-effects-player-resource-operator"></a>`operator`: `add` | `subtract` | `multiply` | `divide` | `set`, required [validator]
- <a id="f-effects-player-resource-value"></a>`value`: number, required [validator]
- <a id="f-effects-player-resource-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-resource", "resource": "stamina", "operator": "add", "value": 5}
```

### What it is

A trigger effect that changes the player's current value of a resource such as health, stamina or mana. A creator uses it for healing, costs and refills that the narrator does not handle. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; the validator gives `QuestTrigger` the same list, and a quest's `onCompleteEffects` takes the same shapes. `resource` is the id of a `Resource` record; the blank world has one, `health`. [validator 2026-12-23]

### Shape

```json
{ "type": "player-resource", "resource": "health", "operator": "add", "value": 15 }
```

The probe example with `"resource": "stamina"` validated at draft on prod, beta and alpha but with the warning `game-state.invariant.invalid-reference`: `triggerDefinitions.trig0001 references missing resources "stamina".` The `health` form (id of the blank world's resource) validated clean in the wiki's starter-world check at draft and publish on all three (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): health `set` 40; `add` 100 stopped at the max (80); `multiply` 0.5 gave 40; `divide` 4 gave 10. A custom resource `subtract` 5 took 20 to 15. Health regenerated +1 per turn. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): health `set` 500 validates (no cap check). [validator 2026-12-09]

Not tested yet: multiplayer `target`. [not yet tested]

Related live facts: narrator-applied resource changes land after state-phase triggers, so a clamp belongs in the planning phase of the next turn (wiki, [Same-turn order and resource clamps]). A `player-resource` check from a script can return an object keyed by player instead of a number (v37, 2026-11-24). A resource's `gainPerLevel` also raises its current value on level-up. [tested v37 2026-11-24] [retest due]

### Pitfalls

- Resource ids are case-sensitive in references: `"Health"` validates but warns `invalid-reference` ("references missing resources"); `"health"` is clean. [validator 2026-12-23]
- A "health keeps draining" report was traced in one world to the health resource's `usageInstructions`, not to a trigger; read that text first when a resource moves unexpectedly. [tested prod v38 2026-12-09] [retest due]
- `value` is a number only; `multiply` and `divide` exist for this effect but not for `player-level`. [tested prod v38 2026-12-09] [retest due]
- A world update does not change resources in games already running, so test in a new game. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. Alpha-only fixes announced in notes: health-bar styling follows `isHealth`, and ids that differ only in capitalization no longer mix up bonuses or recharging (alpha 2026-11-13); neither is in the stored prod or beta notes. [patch note, untested]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026, including the `invalid-reference` warning.
- Wiki "Levels, XP, abilities and resources": starter-world triggers validated at draft and publish, Dec 8, 2026; case-sensitivity probe.
- Field notes: object-keyed check (v37, Nov 24, 2026), `gainPerLevel` note.
- Live play of the effect itself: none.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 7-8, probe P21.
