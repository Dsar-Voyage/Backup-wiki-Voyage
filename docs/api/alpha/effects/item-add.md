# Trigger effect `item-add` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-24 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## item-add

- <a id="f-effects-item-add-item"></a>`item`: string, required [validator]
- <a id="f-effects-item-add-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]
- <a id="f-effects-item-add-quantity"></a>`quantity`: number, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "item-add", "item": "item0001", "quantity": 1}
```

### What it is

Gives the players an authored item from a trigger, quest or event reward. Use it for rewards, deliveries and shops that you control. [official]

### Where it lives

A trigger effect: valid in `TriggerDefinition.effects`, `QuestTrigger` effects, and a `Quest` or `NarrativeEvent` `onCompleteEffects`. `item` is the id of an `ItemDefinition`. The matching condition is `player-item`. [official]

### Shape

`quantity` of `0`, `-3` and `1.5` failed with `game-state.schema.invalid-value`. [validator 2026-12-23]

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. `item-add` inside an `onCompleteEffects` list validated on all three branches. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- v37 production play, Oct 2026: a trigger-run item delivery worked when it checked `player-item` before `item-add`. The effect was used with `target: "satisfyingPlayers"`. [tested prod v37 2026-10] [retest due]
- The narrator also hands items over, and the engine's own item update settles purchases the story describes. A shop trigger that took a price and added the item was charged twice; a card handed over by the story a few turns early made the trigger's "has none" guard hold. [tested prod v38 2026-12-09] [retest due]
- Later notes say duplicates are rarer, including pickups a world trigger already handled (Alpha Dec 3, Prod Dec 5, 2026), but we have not retested. [tested 2026-12-05] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `item-add` worked on v38 (Tide Charm, Lead Sinker x3); a shop trigger that removed 2 coins and added a rope charged once (10 to 8), no double charge. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: `target` with more than one player (this wiki does not test multiplayer). [not yet tested]

### Pitfalls

- **Missing item id** (or the item's name instead of its id): only a warning at draft and publish, `triggerDefinitions.<id> references missing items "zzZZ9999"`. Read your warnings. [validator 2026-12-23]
- **Double handing.** Add a cleanup trigger per item (count at least 2, then `item-remove` 1) and keep shop triggers only where they own the whole purchase. [tested prod v38 2026-12-09] [retest due]
- **A script-created item record.** In v38 a script cannot name a record created by the same push; set a flag and let a typed trigger add the item by its id (wiki trigger recipe 10). [tested prod v38 2026-12-09] [retest due]
- There is no `item-tier` effect (it failed validation). [validator 2026-12-23]

### Branch notes

Same shape on prod, beta and alpha now. Alpha announced it October 16, prod October 23, 2026. On October 17 beta's validator still rejected the item types (field notes field note); the 2026-12-08 probe accepts them on beta. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes: quantity values, `target`, missing item, `QuestTrigger` and `onCompleteEffects` (the “Items: definitions, settings, shops and rewards” article, Dec 8, 2026).
- Patch notes: alpha Oct 16 and prod Oct 23, 2026.
- Live test: production v37, Oct 23-24, 2026: double charge on shops, delivery trigger, cleanup trigger (field notes, items section).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 steps 2, 4.
