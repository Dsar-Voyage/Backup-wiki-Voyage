# Trigger effect `player-attribute` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-attribute

- <a id="f-effects-player-attribute-operator"></a>`operator`: `add` | `subtract` | `set`, required [validator]
- <a id="f-effects-player-attribute-value"></a>`value`: number, required [validator]
- <a id="f-effects-player-attribute-attribute"></a>`attribute`: string, required [validator]
- <a id="f-effects-player-attribute-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-attribute", "operator": "add", "value": 1, "attribute": "strength"}
```

### What it is

A trigger effect that raises, lowers or sets one of the player's attributes (strength and so on). A creator uses it for training rewards, curses or fixed builds. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; the validator gives `QuestTrigger` the same list, and a quest's `onCompleteEffects` takes the same shapes. `attribute` names an attribute of the world. [validator 2026-12-17]

### Shape

The validator's type also lists a function (`<function1>`) as `value`. JSON has no function type, so a world file can only use a number. No source says which players an effect reaches when `target` is left out. [validator 2026-12-17]

Validated alone at the draft stage on prod, beta and alpha (2026-12-08); a starter-world trigger with the same effect validated at draft and publish on all three. [validator 2026-12-08]

### How it works in play

Tested on prod, engine v38 (Dec 8-9, 2026): with `progressionSettings.maxAttributeValue` set to 20, a `set` of 40 gave 20. So the setting caps the value. (`maxAttributeValue` is separate from `attributeSettings.maxStartingAttribute`, which caps premade characters' starting attributes.) [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): `add` 3 took strength 8 to 11 and `subtract` 2 took dexterity 8 to 6 on the sheet at once; the strength check modifier went from -5 to +2. [tested prod v38 2026-12-09] [retest due]

Not tested yet: interaction with attribute points the player already spent, and `target`. [not yet tested]

### Pitfalls

- `player-attribute` is not a condition type; the validator rejects it there. [validator 2026-12-17]
- A string or object `value` fails with `game-state.schema.invalid-value` (seen for `player-level`; the validator lists the same value type here). [validator 2026-12-17]
- Do not rely on exceeding `maxAttributeValue`; the engine clamps (default 999). [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. The patch notes say progression triggers can change level, XP, existing skills or attributes, "including normal level-up rewards" (prod 2026-09-14). [patch note, untested]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Levels, XP, abilities and resources": starter-world validation (draft and publish, Dec 8, 2026).
- Live play, private production test world, engine v38, Dec 8-9, 2026: `maxAttributeValue` 20 capped a `set` of 40.
- Patch note prod Sep 14, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 step 8.
