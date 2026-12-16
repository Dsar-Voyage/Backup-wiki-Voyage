# Record `GameMode` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-16 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## GameMode

### What it is

A game mode is a preset a player picks when a game starts. It can set the difficulty and add its own story, NPC-intent and Ask the Narrator instructions. A world with no modes skips the mode step. [official]

### Where it lives

- Entity with a `GameMode` component plus `Template` (world definition). 16 surveyed. The blank world has none. [survey]
- Order in player setup comes from the `Order` component. [official]
- No world setting for a default difficulty, player limits, timers or New Game+ was found (`otherSettings.maxPlayers`, `newGamePlus`, `defaultDifficulty` validate but draw unknown-field warnings). [validator 2026-12-16]
### Fields

- <a id="f-record-GameMode-instructions"></a>`instructions` (string; required [validator]; seen in 16 surveyed records [survey]): Draft Limit: 7,500; Publish Limit: 5,000
- <a id="f-record-GameMode-askTheNarratorPrompt"></a>`askTheNarratorPrompt` (string; optional; seen in 16 surveyed records [survey]): Draft Limit: 1,500; Publish Limit: 1,000
- <a id="f-record-GameMode-difficulty"></a>`difficulty` (string; optional; seen in 16 surveyed records [survey]): Draft Limit: any string; Publish Limit: any string
- <a id="f-record-GameMode-npcIntentInstructions"></a>`npcIntentInstructions` (string; optional; seen in 16 surveyed records [survey]): Draft Limit: 7,500; Publish Limit: 5,000
- <a id="f-record-GameMode-name"></a>`name` (string; optional): Draft Limit: 180; Publish Limit: 120
- <a id="f-record-GameMode-description"></a>`description` (string; optional): Draft Limit: 750; Publish Limit: 500
- Required companion components: GameMode requires Name.; GameMode requires Description. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "mode0001": {
  "id": "mode0001",
  "components": {
   "GameMode": {
    "instructions": "Keep the tone grounded and coastal."
   },
   "Template": {},
   "Name": {
    "name": "Standard"
   },
   "Description": {
    "text": "The usual experience."
   }
  }
 }
}
```

### Shape

`difficulty` is not checked: `easy`, `Easy`, `very-easy`, `nightmare`, and the empty string validated; a number or `null` fails. Surveyed worlds store `very easy`, `easy`, `medium`, `hard`, `very hard` (lowercase, spaced). The total counts more than your text: ten modes with 5,000 + 5,000 characters failed at publish (`game-state.limit.game-modes`); nine passed. [validator 2026-12-16]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

```json
"mode0002": {
  "id": "mode0002",
  "components": {
    "GameMode": {
      "name": "Standard",
      "description": "The world as designed.",
      "difficulty": "medium",
      "instructions": "Balance combat, exploration and conversation."
    },
    "Template": {},
    "Order": { "order": 1 }
  }
}
```

### How it works in play

One test world, Nov 2026 (version not recorded): a mode's `npcIntentInstructions` that told every hostile NPC to attack each turn was why NPCs ignored a world-wide attack cap; the fix had to go into the mode text. So mode text overrides world-wide rules. [tested 2026-11] [retest due]

Not tested yet: what difficulty changes numerically, Ask the Narrator prompt effect, mode switching mid-game (Prod Sep 14 notes say players can change mode and difficulty after start; Alpha Sep 2 says owners can). [not yet tested]

- Tested (v38, prod, round 6, Dec 9, 2026): the setup screen offered Very Easy, Easy, Medium (default), Hard and Very Hard, plus Narration Synced or Independent. Mid-game, Settings > Gameplay > Story Rules > Difficulty changes the level ("affects all players"). No numbers changed visibly. [tested prod v38 2026-12-09] [retest due]
- Round 6 (Dec 9, 2026) did not settle it: Ask the Narrator was not run. The Chat panel showed only an "Assistant" tab, a "Studio mode" switch, the input "Ask the assistant..." and the welcome "I'm your story assistant"; no conclusion about `askTheNarratorPrompt`. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Write to the publish limits; drafts accept 1.5 times more. [tested prod v38 2026-12-09] [retest due]
- A typo in `difficulty` saves without a complaint; copy a surveyed spelling. [survey]
- If NPCs ignore a world rule, read every mode's text first. [tested prod v38 2026-12-09] [retest due]
- Previously published worlds must republish to use the new mode ordering (Alpha Sep 23). [tested alpha]
- Renaming a mode once blocked publishing (fixed Prod Nov 13). [tested prod]

### Branch notes

- Same on all branches. Alpha's Studio offers five difficulty levels and "Use default (Medium)" (Dec 7). [validator 2026-12-16]

Evidence:
- Validator: empty GameMode; 29 difficulty, 26 length cases, 5 world-setting cases, Dec 8, 2026, all branches; survey 16 records.
- One test world, Nov 2026 (game-modes article). Official agent guide "Game modes and world voices".
- Patch notes: Prod Aug 12, Sep 14, Sep 28, Nov 13; Beta Jun 4; Alpha Sep 2, Sep 23, Nov 7, Dec 7, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 steps 0, 3, 7: difficulty menu and mid-game change; chat panel.

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, alpha, 2026-12-15). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
