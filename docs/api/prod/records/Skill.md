# Record `Skill` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Skill

### What it is

A skill is something a character can be trained in (athletics, persuasion). It is tied to one attribute, grows with use and training, and is what skill checks roll against. The blank world has seven utility skills. [official]

### Where it lives

- Entity with a `Skill` component plus `Template` (world definition). 250 surveyed. The id of a blank-world skill equals its lowercase name. [survey]
- Referenced by `Trait.skills`, `Ability.requirements`, `ItemDefinition.bonuses` (type `skill`); effects `player-skill`; condition `skill-value`. [official]
- World-wide knobs in `skillSettings` (`maxSkillLevel` 25, `newSkillGenerationEnabled`, XP fields). [official]
### Fields

- <a id="f-record-Skill-attribute"></a>`attribute` (string; required [validator]; seen in 250 surveyed records [survey])
- <a id="f-record-Skill-type"></a>`type` (string; required [validator]; seen in 250 surveyed records [survey])
- Required companion components: Skill requires Name.; Skill requires Description. [validator]

### Shape

Blank-world skills (all `utility`): acrobatics (dexterity), athletics (strength), intimidation (charisma), investigation (intelligence), performance (charisma), persuasion (charisma), survival (constitution). Up to 250 skill definitions may publish. [official]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-26): [validator 2026-12-26]

```json
"skil0001": {
  "id": "skil0001",
  "components": {
    "Skill": {
      "attribute": "dexterity",
      "type": "utility"
    },
    "Name": { "name": "Seamanship" },
    "Description": { "text": "Handling boats, knots and rigging." },
    "StartingItems": { "items": [{ "item": "item0001", "quantity": 1 }] },
    "Template": {}
  }
}
```

### How it works in play

The layout itself is not tested in play: all play below is from v38, where these were flat fields. [tested prod v38 2026-12-09] [retest due]

Live play on a private production test world (v38, Dec 8-9, 2026, rounds 1-4): [tested prod v38 2026-12-09] [retest due]

- The check record held only the skill, difficulty, tier reached and modifiers ("athletics 6", "strength -5" for an attribute of 8); no roll or score was shown. [tested prod v38 2026-12-09] [retest due]
- A skill level-up gave character XP equal to `charXPPerSkillLevel` x new skill level + 125 (7 x 7 + 125 = 174; 500 x 7 + 125 = 3,625; 500 x 8 + 125 = 4,125); a skill raised by a `player-skill` trigger gave none. [tested prod v38 2026-12-09] [retest due]
- A skill must be learned from a "New skill unlocked" card (Dismiss or Learn); Learn gave 200 XP and started it at 0 of 100 skill XP; level 7 then needed 140. When the card appears is not settled (10 turns at level 1 never brought it; at level 25 it came on the second athletics turn). [tested prod v38 2026-12-09] [retest due]
- `skill-value` `greaterThanOrEqual` 0 matched an untrained skill; 99 did not. [tested prod v38 2026-12-09] [retest due]
- An equipped item's skill bonus counted toward the skill level. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): a skill raised by a trigger counted as trained (Trained Skills, "0/100 XP", "+5 from Climbing Gloves"). Skill XP to the next level read 100 at level 1 and 180 at level 3. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): with `newSkillGenerationEnabled` false, only authored skills were offered in "New skill unlocked" cards across games (a light check). [tested prod v38 2026-12-09] [retest due]
- Round 6 (Dec 9, 2026) did not settle it: a Tide Magic check (type magic, `skillTypeDifficultyBonus.magic` 30) showed wisdom -5 and tide magic 3, Mixed Results; no +30 and no score were visible. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `type` effect on difficulty bonuses; `newSkillGenerationEnabled` false over longer play. [not yet tested]

### Pitfalls

- **Prod is stricter than beta and alpha.** On prod (revision 24) a skill without its name component, or in the old layout, fails: `game-state.entity.invariant`, "Skill requires Name." and "Skill requires Description.". On beta (revision 30) and alpha (revision 32) both validate, the old fields with only an unknown-field warning, so a name can be lost without an error. [validator 2026-12-26]
- `startingItems` left on `Skill` is only an unknown-field warning on every branch: the items are lost without an error. [validator 2026-12-26]
- `attribute` is case-sensitive and must exist in `attributeSettings.attributeNames`. [tested prod v38 2026-12-09] [retest due]
- A premade has no `skills` field; give skills through traits (`Trait.skills`). [tested prod v38 2026-12-09] [retest due]
- The effect and condition take the skill **id**. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Layout: all three branches use this layout: prod at compatibility revision 24, beta at 30, alpha at 32 (checked 2026-12-26). [validator 2026-12-26]
- An untrained check includes the attribute modifier (Prod Sep 28); skill checks are called more consistently (Prod Nov 17); on alpha a failed action evaluation retries once, then a medium-difficulty check (Nov 13). [validator 2026-12-26]

Evidence:
- Validator: empty Skill and 107 skill-check cases, Dec 8, 2026, all branches; blank-world skeleton; survey 250 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (progression, skill-checks, trigger-phases articles).
- Patch notes: Beta Jun 5, Jun 12; Prod Sep 28, Nov 17; Alpha Nov 13, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 4, 10: trigger-raised skill is trained; only authored skills offered.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC (component list per record type).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, prod, 2026-12-25). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
