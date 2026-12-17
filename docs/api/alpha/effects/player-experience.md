# Trigger effect `player-experience` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-experience

- <a id="f-effects-player-experience-operator"></a>`operator`: `add` | `subtract` | `set`, required [validator]
- <a id="f-effects-player-experience-value"></a>`value`: number, required [validator]
- <a id="f-effects-player-experience-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-experience", "operator": "add", "value": 100}
```

### What it is

A trigger effect that adds, subtracts or sets the player's character XP. A creator uses it to reward story beats that the normal quest and combat XP do not cover. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; the validator gives `QuestTrigger` the same list, and a quest's `onCompleteEffects` takes the same shapes. The XP curve it feeds is set by `progressionSettings`. [validator 2026-12-17]

### Shape

The validator's type also lists a function (`<function1>`) as `value`; a world file can only send a number. No source says which players an effect reaches when `target` is left out. [validator 2026-12-17]

Validated alone at the draft stage on prod, beta and alpha (2026-12-08); a starter-world trigger with `add` 300 validated at draft and publish on all three. [validator 2026-12-08]

### How it works in play

Partly tested. In a Nov 2026 test world (v37), granting the XP with `player-experience` at tick 0 showed a single Level Up card, where a `player-level set` at the same moment showed 19 cards. the field notes' field notes list the effect as confirmed (v37, 2026-11-17). The XP bar counts XP inside the current level; the default curve is 1,000 XP for level 2 and 400 more per level after that. [tested v37 2026-11-17] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): `add` 500 worked; `add` 600 crossed level 3 to 4, kept the remainder (514) and showed a Level Up card; `subtract` 800 from 514 stopped at 0 with no level lost; `set` 50 set the bar to 50 with no level change. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `target`. [not yet tested]

### Pitfalls

- The old field note "there is no XP effect on production (`player-xp` is rejected)" is still right about the name: `player-xp` is not a type. Use `player-experience`. [tested prod]
- `player-experience` is not a condition type; the validator rejects it there. Read levels with the `player-level` condition. [validator 2026-12-17]
- Quest and event steps give about 150 to 190 XP each (September 2026 play); size trigger XP against that. [tested 2026-09] [retest due]
- Skills raised by a `player-skill` trigger give no character XP, so do not expect this effect to be implied. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. the field notes' v37 field note (2026-11-12) that no XP effect existed on production predates the validator probe of 2026-12-08, which accepts `player-experience`; the wiki and the 2026-11-17 field note agree that it exists. [tested v37 2026-12-08] [retest due]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Levels, XP, abilities and resources": starter-world validation, draft and publish, Dec 8, 2026; Nov 2026 test world (one Level Up card).
- Field notes: "Trigger effects confirmed" (v37, Nov 17, 2026); the older note that `player-xp` is rejected.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 6.
