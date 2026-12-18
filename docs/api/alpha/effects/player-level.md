# Trigger effect `player-level` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-level

- <a id="f-effects-player-level-operator"></a>`operator`: `add` | `subtract` | `set`, required [validator]
- <a id="f-effects-player-level-value"></a>`value`: number, required [validator]
- <a id="f-effects-player-level-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-level", "operator": "add", "value": 1}
```

### What it is

A trigger effect that adds to, subtracts from or sets the player's character level. A creator uses it for stage-skip starts, level caps by period, and story-driven power jumps. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; the validator gives `QuestTrigger` the same list, and a quest's `onCompleteEffects` takes the same shapes. Rewards per level come from `progressionSettings`. [validator 2026-12-17]

### Shape

The validator's type also lists a function (`<function1>`) as `value`; a world file can only send a number. A string (`"1"`) or an object `value` fails with `game-state.schema.invalid-value` on all three branches (probe 2026-12-08). No source says which players an effect reaches when `target` is left out. [validator 2026-12-08]

Validated alone at the draft stage on prod, beta and alpha; a starter-world trigger with `set` 5 validated at draft and publish on all three (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested on prod, engine v38 (Dec 8-9, 2026): [tested prod v38 2026-12-09] [retest due]

- `add` 4 at level 1, and later `set` 25 at level 5, each showed one Level Up card that listed every level gained (+10 maximum health and 1 ability point per level, 1 attribute point every fifth level, and the titles earned). XP then started at 0 of the new level's requirement; at level 25 the bar read 0 / 10,600, which fits the default curve (1,000 + 400 x 24). The card also noted that party NPCs had grown. [tested prod v38 2026-12-09] [retest due]
- `set` with `target: "satisfyingPlayers"` set a stage-skip character to level 6 with matching HP and points (v37). [tested v37] [retest due]
- Lowering the level (`set` below the current one) kept the attributes and points already spent; the XP bar restarted at 0, so XP earned above a cap is lost (v37, 2026-11-12). Level caps by period use this. [tested v37 2026-11-12] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `subtract` 1 (4 to 3) kept the XP in the bar; maximum health and the custom resource maximum were not reduced; Level Up choices did not change. `set` 99 with `maxCharacterLevel` 30 gave 30 and one card for levels 6-30. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `target` with more than one player. [not yet tested]

### Pitfalls

- At the very start of a game, one `player-level set` showed 19 Level Up cards on one story start (Nov 2026 test world). Granting the XP with `player-experience` at tick 0 showed one card. The cause is unknown; mid-game it did not happen. [tested 2026-11] [retest due]
- A `player-level` check from a script can return an object keyed by player instead of a number (v37, 2026-11-24). Read both forms. [tested v37 2026-11-24] [retest due]
- Do not send a number as a string. [tested prod v38 2026-12-09] [retest due]
- Skill and trait rewards come from `progressionSettings`, not from this effect, but the level-up gives them as usual. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. `player-level` is also a condition type (``player-level` condition`). The patch notes say progression triggers can change level, XP, skills or attributes "including normal level-up rewards" (prod 2026-09-14). [patch note, untested]

Evidence:
- Validator probe and value-type probes, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026: `add` 4 and `set` 25 mid-game (Level Up card, 0 / 10,600 bar).
- Field notes: "`player-level` works in play" (v37), "Lowering a level by trigger keeps the character whole" (v37, Nov 12, 2026), object-keyed check (v37, Nov 24, 2026).
- Wiki Nov 2026 test world: 19 cards at tick 0.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 7, 11.
