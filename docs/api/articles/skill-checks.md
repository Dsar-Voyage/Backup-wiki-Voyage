---
title: "Skill checks, success tiers and skills"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 11, 2026), skill Name, Description and StartingItems components; successful social checks stop hostile NPC actions that turn"
  - "Official blank world for each branch (successLevelSettings, skillSettings, attributeSettings, the seven blank-world Skill records), fetched 2026-12-08"
  - "Validator probe of an empty Skill component, all three branches"
  - "POST /validate of the starter world with custom tier sets, Skill records, action-success-level and skill-value conditions, and NPC and NPC type bonus fields: 107 cases, draft (and publish where stated), all three branches, 2026-12-08 (nothing saved)"
  - "Field survey of 2 real worlds per branch (NPC and Skill field counts)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Sep 14 to Nov 17), Beta (Apr 24 to Jul 20), Alpha (Sep 5 to Nov 13); skill training: Production (Oct 27), Alpha (Oct 26, 2026)"
  - "Validator test of action-success-level values on a test world, Nov 2026"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: skill-check records list skill, difficulty, tier (name, id, rank of 7, magnitude, isSuccess), tick and modifiers, with no roll or score; action-success-level lessThan 'success' matched Failure, Mixed Results and Basic Success"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: firstSuccessfulTierId 'success' made Basic Success and Mixed Results isSuccess false; only Success was true"
  - "Live play on a private production test world (engine v38), round 3, Dec 9, 2026: successBonus 50 gave four critical-success attacks and -50 gave critical failure and mixed results; no damage line names it"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: skill-value read 0 for an untrained skill and 6 for a trained one with +5 gloves; maxSkillLevel 25 capped a set of 40; baseXPFromSkillUpgrade 77 was the fixed part of skill level-up XP"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): a Skill with its name and description in Name and Description, with and without Template, draft and publish, 0 errors and 0 warnings; a trait raising it; the old name/description/startingItems shape and a skill without Description failed; an empty name, type social, attribute Dexterity and a StartingItems component with a missing item id gave the answers in the table; Beta patch notes of December 14, 2026 (2.67.0)"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "How a world defines success tiers and skills, how triggers read a check's result, and the NPC fields that change an NPC's own rolls."
---
When a player acts, Voyage may call a skill check. The result lands in one of your world's success tiers, and the tier's prompt tells the narrator how the action went. You control the tiers, the skill list, the skill and attribute settings, and per-NPC bonuses. Triggers can react to the tier and to skill levels.

How hits turn into damage is covered in [How damage and healing are calculated](combat-damage.md). This article does not repeat it.

## What the player sees

The patch notes describe the check from the player's side:

- Action result cards show your world's own tiers ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). On mobile, the result is animated for each party member, with skill, difficulty, modifiers and outcome ([Beta, July 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1528853176541774045)).
- A roll that matches no specific skill is labeled "Action check" and shows its difficulty ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). Since [Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067), an action gets no random "Action check" roll when none of the world's skills apply.
- **Alpha only, not tested by us:** when an action needs a roll but no skill fits, the player makes a general check instead of succeeding automatically. Impossible actions fail without a roll ([Alpha, December 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-30ff0cc5c118)).
- The engine picks the skill that best fits the current action ([Beta, June 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1515051687105007646)). Skill checks are called more consistently since [Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256).
- An untrained skill check includes the linked attribute modifier ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).
- Alpha only, so far: a failed action evaluation retries once and then uses a medium-difficulty check instead of succeeding automatically ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)).

We have not seen how the check score is computed, and the game does not show it. In a December 2026 prod test, the record of each check (State Editor, Turn Data, Past Updates, Skill Checks) held only the skill, the difficulty, the tier reached (name, id, rank such as 2 of 7, magnitude and whether it counts as a success), the tick and the modifiers, such as "strength -5" for an attribute of 8 or "athletics 6" for a trained skill. No roll or score appeared there, in the Logs or on screen. The tables below give the score ranges and the validator rules, not the dice.

## Success tiers: `successLevelSettings`

[`successLevelSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/successLevelSettings.html) sits at the top of `initialGameState`, outside `entities`. It holds `firstSuccessfulTierId` and a `tiers` list. Creators can edit tiers in Studio since [Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218), and a world can define 2 to 20 of them ([Alpha, September 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1554678793690550272)).

Each tier has these fields:

| Field | Shape | Validator rule |
| --- | --- | --- |
| `id` | string | Nonempty and unique. |
| `name` | string | Nonblank and unique, ignoring case and surrounding spaces. Triggers match on this (see below). |
| `minScore` | whole number or `null` | `null` only on the lowest tier. |
| `maxScore` | whole number or `null` | `null` only on the highest tier. At least `minScore`. |
| `prompt` | string | Required. The text the narrator gets. The default prompts use `{{characterName}}`. An empty prompt or one without the placeholder still validated. |
| `imageUrl` | string | Optional. `""` is accepted. A link on another host is an error that asks for an official Latitude image-hosting HTTPS URL. |

`firstSuccessfulTierId` is required and must name an existing tier id. The validator calls it "the first successful tier". It decides which results count as a success: in a December 2026 prod test with it set to `success`, only Success had `isSuccess` true, and Basic Success and Mixed Results had it false. With the default `mixed-results`, Mixed Results counted as a success. Conditions that compare tiers (`lessThan "success"`) did not change; they follow rank.

### The blank-world default

The blank world is the same on all three branches. It has seven tiers, and `firstSuccessfulTierId` is `"mixed-results"`.

| `id` | `name` | `minScore` | `maxScore` | Prompt (short) |
| --- | --- | --- | --- | --- |
| `critical-failure` | Critical Failure | `null` | -66 | fails in a dramatic, catastrophic way |
| `failure` | Failure | -65 | -51 | fails |
| `mixed-results` | Mixed Results | -50 | -26 | partially successful with mixed results |
| `basic-success` | Basic Success | -25 | -1 | successful |
| `success` | Success | 0 | 24 | quite successful |
| `great-success` | Great Success | 25 | 49 | very successful |
| `critical-success` | Critical Success | 50 | `null` | amazingly successful in an awesome way |

Every default prompt is a bracketed note that starts with `[Note: {{characterName}} ...]`. The two failure prompts also suggest framing a failure as partly an enemy's doing when enemies are present. In the field survey, both real worlds on each branch have a `successLevelSettings` block (14 tiers between them).

### A custom tier set

This three-tier set validated at draft and publish on prod, beta and alpha. Validation proves the shape, not how it plays.

```json
"successLevelSettings": {
  "firstSuccessfulTierId": "partial",
  "tiers": [
    { "id": "miss", "name": "Miss", "minScore": null, "maxScore": -26, "imageUrl": "",
      "prompt": "[Note: {{characterName}} fails.]" },
    { "id": "partial", "name": "Partial", "minScore": -25, "maxScore": 24, "imageUrl": "",
      "prompt": "[Note: {{characterName}} gets part of what they wanted.]" },
    { "id": "hit", "name": "Hit", "minScore": 25, "maxScore": null, "imageUrl": "",
      "prompt": "[Note: {{characterName}} succeeds cleanly.]" }
  ]
}
```

Two tiers and twenty tiers also validated. The list order did not matter: the same set listed from high to low passed.

### Tier errors

A broken tier rule is an error with the code `success-level-settings`, so the world is invalid at draft and publish. These answers were the same on all three branches:

| What was wrong | Message |
| --- | --- |
| 1 tier or 21 tiers | "Use between 2 and 20 tiers." |
| `firstSuccessfulTierId` names no tier | "Choose an existing tier as the first successful tier." |
| A gap or an overlap between neighbors | "Start this band one point above the previous maximum, with no gaps or overlaps." |
| `maxScore` below `minScore` | "Maximum score must be at least the minimum score." |
| The lowest tier has a number for `minScore` | "Only the lowest tier must have no minimum score." |
| The highest tier has a number for `maxScore` | "Only the highest tier must have no maximum score." |
| A bound like `24.5` | "Use a whole-number score or an unbounded endpoint." |
| Two tiers share an id | "Tier IDs must be nonempty and unique." |
| A blank name, or two names equal ignoring case | "Use a unique, nonblank tier name (ignoring case and surrounding spaces)." |
| `imageUrl` on another host | "Use an official Latitude image-hosting HTTPS URL." |
| `prompt` or `firstSuccessfulTierId` missing | `game-state.schema.invalid-value`, plus "Define a first successful tier and tiers with names, integer score bounds, images, and prompts." |

## Reacting to the tier: `action-success-level`

Triggers can react to an action's success level since [Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568). A trigger with an `action-success-level` condition runs in the planning phase, so its story effect reaches the narrator on the same turn. See [Trigger phases and same-turn order](trigger-phases.md).

The validator's condition probe now accepts this type, so the [conditions page](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-action-success-level) lists it. These are the validator's answers, the same on all three branches:

- **Shape.** `{ "type": "action-success-level", "operator": ..., "value": "<tier name>" }`. The operators are `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual` and `lessThanOrEqual`. `operator` is required. A number or `true` as `value` is a schema error.
- **The value is a tier name, not an id.** `"Great Success"` and `"great success"` both validated with no warning. The id `"great-success"` validated with the warning `inactive-success-level-condition`: "No matching tier; this condition is inactive until a tier with this name exists." A test world showed the same in November 2026. With a custom tier whose id differs from its name, only the name matched. A condition with no `value` draws the same warning.
- **No story checks on the same trigger.** Combining it with a `story` or `story-text` condition is an error, `game-state.invariant.trigger-action-success-level-story`: "Put the story check on a separate trigger." `action` and `action-text` conditions on the same trigger validated.
- **Ordered operators.** `greaterThanOrEqual` and `lessThan` with a tier name validated. In a December 2026 prod test, `lessThan` `"success"` matched Failure, Mixed Results and Basic Success, so the engine orders tiers by rank and Basic Success (rank 3 of 7) counts as below Success. Mixed Results still had `isSuccess` true in the check record. `equals` with the name `"Mixed Results"` matched that tier.

If you rename a tier, update every trigger that names it. The old name only draws a warning, so the world still validates while the validator calls the condition inactive.

This trigger validated at draft and publish on prod, beta and alpha:

```json
"trigx001": {
  "id": "trigx001",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "action-success-level", "operator": "equals", "value": "Critical Success" }
      ],
      "effects": [
        { "type": "story", "instruction": "Let the crowd cheer." }
      ]
    },
    "Name": { "name": "Crowd cheers a critical" },
    "Template": {}
  }
}
```

## Skill records

A [`Skill`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Skill.html) is a world definition in the `entities` table. Since Voyage 2.67 its name and description sit in the shared `Name` and `Description` components, and its starting items in an optional `StartingItems` component ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46); [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369)). On December 15, 2026 the agent guides of all three branches list `Name` and `Description` as required for `Skill` and `StartingItems` as optional, and the validator agreed on every branch:

| Field | Shape | What the validator checks |
| --- | --- | --- |
| `Name.name` | string | Required: "Skill requires Name." (`game-state.entity.invariant`) without the component. An empty string still validated. |
| `attribute` | string | Must be one of `attributeSettings.attributeNames`, matched exactly: `"Dexterity"` and `"luck"` drew the warning `game-state.invariant.invalid-choice`. |
| `type` | string | Any string validated, including `"social"` and `""`. The blank world uses `"utility"`, and `skillSettings.skillTypeDifficultyBonus` has keys `none`, `magic`, `combat` and `utility`. |
| `Description.text` | string | Required: "Skill requires Description." without it. |
| `StartingItems.items` | `[{ "item": id, "quantity": number }]` | Optional component. A missing item id is a warning, `game-state.invariant.invalid-reference`. |

`attribute` and `type` stay in the `Skill` component. Before 2.67, `name`, `description` and `startingItems` were fields of `Skill` too. A skill still written that way fails at draft on all three branches with "Skill requires Name." and "Skill requires Description." and draws an unknown-field warning for each old field.

The starter world used for this wiki's examples adds no skills, but the blank world it builds on has seven. Each has an id equal to its lowercase name in `Name.name`, type `utility`, a `Description` and no `StartingItems`:

| Skill id | Attribute |
| --- | --- |
| `acrobatics` | dexterity |
| `athletics` | strength |
| `intimidation` | charisma |
| `investigation` | intelligence |
| `performance` | charisma |
| `persuasion` | charisma |
| `survival` | constitution |

In the field survey (read before 2.67), all 250 skills in 2 real worlds had the five fields of the old shape. A world may publish with up to 250 skill definitions (see [Limits](limits.md)).

This minimal skill validated at draft and publish on prod, beta and alpha on December 15, 2026, with 0 errors and 0 warnings. It also validated without `"Template": {}`, but keep it, as with every world definition (see [Building and saving a world](save-a-world.md)).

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
    "Template": {}
  }
}
```

A trait raises a skill with `"skills": [{ "skill": "skil0001", "modifier": 2 }]`, which validated at both stages. A `PremadeCharacter` has no `skills` field (unknown-field warning), so give a premade its skills through its traits. See [Character creation](character-creation.md).

## Skill settings: `skillSettings`

[`skillSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/skillSettings.html) holds the skill-wide numbers. The blank-world defaults are the same on all three branches:

| Key | Default | What the evidence says |
| --- | --- | --- |
| `maxSkillLevel` | 25 | Not explained in the notes. In a round 6 test, `player-skill` `set` 40 gave 25. |
| `maxSkillSuccessLevel` | 25 | When set, the cap applies across skills, attributes, abilities, random-roll bonuses and context modifiers ([Beta, April 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1497374721711276092)). |
| `newSkillGenerationEnabled` | `true` | `false` stops Voyage from inventing new skills in play, so characters keep the world's skills ([Beta, June 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512601707299733554)). |
| `skillTypeDifficultyBonus` | `{ none: 0, magic: 0, combat: 0, utility: 0 }` | Not explained in the notes. An extra key validated with no warning. |
| `skillBonusModifier` | 1 | Not explained in the notes. |
| `skillXPRewards` | `{ small: 40, medium: 60, large: 100, huge: 150 }` | Not explained in the notes. |
| `xpFromNewSkill` | 200 | Not explained in the notes. |
| `trainingCooldown` | 10 | Not explained in the notes. |
| `charXPPerSkillLevel` | 5 | Not explained in the notes. Our tests: character XP from a skill level-up is this × the new skill level + `baseXPFromSkillUpgrade` ([Engine formulas](engine-formulas.md#player-health-and-levels)). |
| `baseXPFromSkillUpgrade` | 125 | Not explained in the notes. In a round 6 test set to 77, it was the fixed part of the character XP a skill level-up gives (3,577 at level 7). |
| `startingXPToLevelUpSkill` | 100 | Not explained in the notes. |
| `additionalXPRequiredPerSkillLevel` | 40 | Not explained in the notes. |
| `baseChanceToLearnNewSkill` | 0.1 | Not explained in the notes. |
| `skillLearningBonusModifier` | 0.01 | Not explained in the notes. |

The notes describe the systems behind several of these keys without naming the keys: players train skills, training costs XP, and training stops at a level cap. Equipment with skill bonuses no longer raises the XP needed to train that skill ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). On alpha, equipment and temporary skill bonuses no longer increase training costs or block training early at the level cap, and newly learned skills receive matching bonuses that are already active ([Alpha, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1564429269382471841)). No note says which key sets which number, so the table leaves those rows open.

The validator checks the types. `"maxSkillLevel": "25"` was an error ("Expecting number"), and leaving out `newSkillGenerationEnabled` was an error ("Expecting boolean"). An unknown key drew `game-state.schema.unknown-field`.

## Skills and attributes in triggers

### `skill-value`

The [`skill-value` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-skill-value) checks a player's skill level. Prod announced triggers that check skill levels on [September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568). The alpha notes give the fields: `skill`, `operator` and `value` ([Alpha, September 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545911764300861591)).

```json
{ "type": "skill-value", "skill": "skil0001", "operator": "greaterThanOrEqual", "value": 5 }
```

This validated at draft and publish on all three branches, with the Skill record above in the world.

- **Use the skill id.** The skill's name (`"Seamanship"`) or an unknown id (`"lockpicking"`) drew a warning, "references missing skills", and the world still validated at publish. The blank-world skills are named by their ids, such as `"athletics"`.
- **`value` is a number.** `"5"` was an error.
- **A player without the skill.** Since [Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192), skill conditions treat a missing skill as level 0. The prod and beta notes do not mention this yet, but a round 6 prod test (December 2026) agreed: an untrained athletics read 0, even with +5 gloves equipped.
- **Item bonuses count once the skill is trained.** After a trigger raised athletics by 1, `skill-value` read 6 (1 plus the gloves' 5), and the skill showed under Trained Skills.

### Changing skills and attributes

The [`player-skill`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-skill) and [`player-attribute`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-attribute) effects add to, subtract from or set a skill or an attribute ([Alpha, September 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545911764300861591); [Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). `player-skill` takes a skill id. `player-attribute` takes a name from `attributeNames`. An unknown skill or attribute draws a warning, not an error.

There is no attribute condition. `player-attribute` and `player-skill` are not accepted condition types on any branch.

### Attribute settings

[`attributeSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/attributeSettings.html) lists the attribute names and the starting numbers. The caps and starting values are covered in [Character creation](character-creation.md). Two points matter for skills:

- Every skill's `attribute` must be in `attributeNames`. Renaming the attributes leaves the blank world's seven skills pointing at old names: the validator warned once for each.
- The defaults also hold `attributeBonusModifier` (2.5) and empty `attributeStatModifiers`, `attributeDamageModifiers` and `attributeDamageReductionModifiers` maps. Attribute damage is covered in [How damage and healing are calculated](combat-damage.md).

## NPC side of checks

Three optional number fields tune one NPC's rolls. Prod announced them on [September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636) as each NPC's "combat success, outgoing damage, and damage resistance". The alpha notes give the JSON names ([Alpha, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1549224253537263636)).

| Field | On `NPC` | On `NPCType` | What the evidence says |
| --- | --- | --- | --- |
| `successBonus` | number | number | Tunes the NPC's success. A type's value is the default for its NPCs unless an NPC has its own ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)), including AI-created NPCs ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)). |
| `damageModifier` | number | not a field | Outgoing damage. |
| `damageReductionModifier` | number | not a field | Damage resistance. |

What the validator said, the same on all three branches:

- All three fields on `npc00001` validated at draft and publish. `0`, negative values and large values (`successBonus: 500`) also validated, so the validator does not tell you the useful range. `successBonus` has a strong effect in play: in a December 2026 prod fight, an NPC with `successBonus` 50 rolled "critical success" on all four of its attacks (scores 68.9 to 113.8), and one with `-50` rolled a critical failure and then mixed results (scores -69.4 to -28.5). No damage line names `successBonus`; it acts through the roll. For `damageModifier` and `damageReductionModifier`, see [Combat and damage](combat-damage.md).
- A string such as `"5"` is an error ("Expecting number") on both records.
- `successBonus` on `NPCType` validated at draft and publish. `damageModifier` and `damageReductionModifier` on `NPCType` drew `game-state.schema.unknown-field`, so set them per NPC. See [What goes on the type and what goes on the NPC](factions-and-lore.md#what-goes-on-the-type-and-what-goes-on-the-npc).

Setting `successBonus` changes narration too. Since [Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626), an NPC with `successBonus` set, including `0`, gives the narrator its rolled action outcome, so descriptions can reflect its successes and fumbles. The alpha notes add that this covers combat ([Alpha, September 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1553890119054917744)). The notes single out `0`, so a zero bonus is enough to turn this on.

In the field survey of 2 real worlds, 830 of 1,030 NPCs set `successBonus` and 384 set `damageReductionModifier`. The survey lists only fields that both worlds use, and neither `damageModifier` on NPCs nor `successBonus` on NPC types is among them.

This NPC validated at draft and publish on prod, beta and alpha:

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": {
      "name": "Mara Venn",
      "basicInfo": "The innkeeper of the Lantern Inn.",
      "currentLocation": "loc00001",
      "currentArea": "area0002",
      "faction": "fact0001",
      "worldVoiceId": "voic0001",
      "type": "ntyp0001",
      "successBonus": 5,
      "damageModifier": 1.2,
      "damageReductionModifier": 0.1
    }
  }
}
```

On alpha since December 22, 2026, and on beta since December 24 (revision 30), `successBonus`, `damageModifier` and `damageReductionModifier` sit in a `CombatModifiers` component on the same entity ([NPC fields on alpha](npc-records.md#on-alpha-npc-fields-are-components)).

## Branch differences

The [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369) notes moved skill names and descriptions to `components.Name.name` and `components.Description.text`, and a skill's starting items to `components.StartingItems.items`, each with `item` and `quantity`. Beta followed with 2.67.0 ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)), and on December 15, 2026 the validators of all three branches wanted that shape (see [Skill records](#skill-records)). Existing worlds and saves convert when opened. The alpha notes also say that when a targeted persuasion, deception or intimidation check succeeds against an NPC acting against it, that NPC's attacks and other hostile actions stop for the turn, while defending or healing can still happen.

The blank-world `successLevelSettings`, `skillSettings`, `attributeSettings` and seven skills are identical on prod, beta and alpha. All 107 validator cases behind this article gave the same answer on all three branches on December 8, and the skill record probes of December 15 did too. All three branches now run Voyage version 39 (alpha and beta since December 9, [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); production since December 15); apart from the skill's name, description and starting items, these settings and records are unchanged there. The only differences are in the notes: missing skills counting as level 0 and the retry before a medium-difficulty check are announced for alpha only.

## Summary

- `successLevelSettings` holds 2 to 20 tiers with whole-number, gap-free score ranges. Only the lowest tier has no `minScore`, and only the highest has no `maxScore`. `firstSuccessfulTierId` must name a tier, and images must be Latitude-hosted.
- Tier mistakes are errors with the code `success-level-settings` and a plain message.
- `action-success-level` runs in the planning phase and matches a tier by name, ignoring case. An id or an old name only draws the warning `inactive-success-level-condition`, and the validator calls the condition inactive. It cannot share a trigger with `story` or `story-text`.
- A Skill needs `attribute` and `type` in `Skill`, plus `Name.name` and `Description.text`; starting items go in an optional `StartingItems` component. The blank world already has seven utility skills. `skill-value` and `player-skill` take the skill id.
- There is no attribute condition. `player-attribute` is an effect only.
- NPCs take `successBonus`, `damageModifier` and `damageReductionModifier`. NPC types take only `successBonus`. Any `successBonus`, even `0`, gives the narrator the NPC's rolled outcome.

**Read more:** [Trigger phases and same-turn order](trigger-phases.md), [How damage and healing are calculated](combat-damage.md), [Character creation](character-creation.md), [Limits](limits.md), [Trigger recipes](trigger-recipes.md), [Engine formulas](engine-formulas.md), [Generation settings](generation-settings.md).
