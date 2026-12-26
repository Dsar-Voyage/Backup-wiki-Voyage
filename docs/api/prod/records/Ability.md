# Record `Ability` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Ability

### What it is

An ability is a learned power with requirements, a skill-check bonus and a cooldown. Traits grant abilities, characters unlock them as they level, and triggers can add or remove them. Abilities can also be created in play by the AI. [tested prod v38 2026-12-09] [retest due]

### Where it lives

- Entity with an `Ability` component plus `Template` (world definition). 2,278 surveyed. Same on all branches. [survey]
- Granted by `Trait.abilities` (ability ids), the `player-abilities` effect (`add`/`remove`), and AI-learned abilities guided by `aiInstructions.generateLearnedAbilities`. [official]
- World-wide knobs in `combatSettings`: `abilityTiers`, `defaultTierId`, `abilityBonus`, `abilityCooldown`, `abilityLearningInterval`. [official]
### Fields

- <a id="f-record-Ability-bonus"></a>`bonus` (number; required [validator]; seen in 2,317 surveyed records [survey])
- <a id="f-record-Ability-cooldown"></a>`cooldown` (number; required [validator]; seen in 2,317 surveyed records [survey])
- <a id="f-record-Ability-requirements"></a>`requirements` (array; required [validator]; seen in 2,317 surveyed records [survey])
- Required companion components: Ability requires Name.; Ability requires Description. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "abil0001": {
  "id": "abil0001",
  "components": {
   "Ability": {
    "requirements": [],
    "bonus": 1,
    "cooldown": 3
   },
   "Template": {},
   "Name": {
    "name": "Steady Hands"
   },
   "Description": {
    "text": "Calm focus under pressure."
   }
  }
 }
}
```

### Shape

`tier` and `tierId` on an Ability are unknown-field warnings (tiers live in `combatSettings`). [validator 2026-12-26]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-25): [validator 2026-12-25]

```json
"abil0001": {
  "id": "abil0001",
  "components": {
    "Ability": {
      "requirements": [],
      "bonus": 1,
      "cooldown": 3
    },
    "Name": { "name": "Steady Hands" },
    "Description": { "text": "Calm focus under pressure." },
    "Template": {}
  }
}
```

### How it works in play

- Round 5 (2026-12-09, prod v38): with `abilityLearningInterval` 3 and 24 ability points at once, Learn Abilities showed "1 ready". The learn screen said "New discoveries are at least 3 turns apart". After one unlock it stayed at "0 ready" for 5 turns with no countdown. The world had no other eligible ability, so interval vs empty list is unresolved. Points do not equal learn chances.
Live play, Sep 2026 and Nov 2026 test worlds: every requirement is enforced together (trait, character level, skill); the character panel listed eligible abilities under "Unlockable Abilities" even with 0 ability points; the bonus showed on checks (+8 on one) and was withheld during cooldown. Ability bonuses move the check tier, not the size of a heal (field notes note, v37: "+9999 power" heals the same). [tested prod v38 2026-12-09] [retest due]

Live play on a private production test world (v38, Dec 8-9, 2026, round 3): with `abilityLearningInterval` 3, seven ordinary turns gave no learn chance ("Learn Abilities" stayed at 0 ready, 0 ability points); the "Learn Ability" button appears only with an ability point to spend (Prod Dec 5 notes). [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): abilities added by `player-abilities` showed unlocked with a Use button and no tier label. Use applied the ability's own `bonus` (Brace +2), not its tier's bonus (4) or the flat `abilityBonus` (10); right after use the card read "2 turns remaining". A `characterLevel` 10 requirement did not lock an ability added at level 1. `remove` took it off. [tested prod v38 2026-12-09] [retest due]

Not tested yet: tier assignment of AI-learned abilities, `player-abilities` through `satisfyingPlayers`, whether requirements apply to abilities learned in play. [not yet tested]

### Pitfalls

- **Prod is stricter than beta and alpha.** On prod a record with no `Name` or no `Description` fails (`game-state.entity.invariant`, "Ability requires Name."), and so does the old layout. On beta (revision 30) and alpha (revision 32) both validate, the old fields with only unknown-field warnings, so a name can be lost without an error. [validator 2026-12-26]
- The alpha notes ask creators who already published a world with abilities to republish it, so its moderation approval matches the updated records (Alpha December 17; not tested). [tested alpha]
- Requirement `variable` must be an id (skill, resource, trait) or attribute name. [tested prod v38 2026-12-09] [retest due]
- Remove obsolete cost fields from generated abilities (Prod Aug 20 fix). [tested prod]
- `combatSettings.abilityBonus` and `abilityCooldown` stay required even with tiers; no source says which one wins. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Production has used this layout since compatibility revision 24 (December 22, 2026). Rollout: record-names-in-components. [validator 2026-12-22]
- Same fields on prod, beta, alpha. Ability tiers: Alpha Nov 11, Prod Nov 13, 2026; cooldown remaining shown on alpha (Oct 28). [validator 2026-11-13]

Evidence:
- Live play, private production test world (engine v38), round 5, Dec 9, 2026: 24 points gave 1 ready; screen text 'at least 3 turns apart'; 0 ready for 5 turns after one unlock (only one eligible ability)
- Validator: empty Ability, starter world; survey 2,278 records (`docs/api/prod/records/Ability.json`), Dec 8, 2026.
- Live play: Sep 2026 and Nov 2026 test worlds; private production test world, engine v38, Dec 8-9, 2026 (round 3).
- Patch notes: Prod Aug 20, Oct 27, Nov 13, Dec 5; Alpha Oct 28, Nov 11, 2026. Field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 5: own bonus and cooldown used, requirement not enforced on a trigger-added ability.
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Patch note for the component layout: [Alpha] December 17th, 2026 (wiki changelog `alpha/changelog.html#r-manual-354e77f5d0e0`).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, prod, 2026-12-25). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
