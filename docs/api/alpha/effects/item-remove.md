# Trigger effect `item-remove` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-25 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## item-remove

- <a id="f-effects-item-remove-item"></a>`item`: string, required [validator]
- <a id="f-effects-item-remove-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]
- <a id="f-effects-item-remove-quantity"></a>`quantity`: number, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "item-remove", "item": "item0001"}
```

### What it is

Takes an authored item from the players from a trigger, quest or event reward. Use it for shop prices, trade-ins and cleanup of duplicate items. [official]

### Where it lives

A trigger effect, valid in `TriggerDefinition.effects`, `QuestTrigger` effects and `onCompleteEffects` of a `Quest` or `NarrativeEvent`. `item` is an `ItemDefinition` id. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- v37 production play, Oct 2026: used as a cleanup (a "one of each" trigger: `player-item` of at least 2, then `item-remove` 1) because the narrator also hands out items, and in shops together with `item-add` (the shop charged twice when the engine's own item update read the same purchase). [tested prod v37 2026-10] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `quantity` 5 with 3 held removed all 3 (card "-3", row gone), no error; the narration kept mentioning the items. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: `target` with several players. [not yet tested]

### Pitfalls

- **Missing item id or an item name:** warning, `triggerDefinitions.<id> references missing items`. [validator 2026-12-23]
- **Double charge** in shops: let the trigger own the whole purchase or pull it. [tested prod v38 2026-12-09] [retest due]
- **A status that arrives with an item** (a license): remove the previous version in the same trigger that grants the new one. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha; announced together with `item-add` (alpha Oct 16, prod Oct 23, 2026). [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes (the “Items: definitions, settings, shops and rewards” article, Dec 8, 2026): quantity, target, missing item.
- Patch notes: alpha Oct 16 and prod Oct 23, 2026.
- Live test: production v37, Oct 23-24, 2026 (field notes, items section; field notes, one-of-each cleanup).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 3.
