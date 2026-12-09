---
title: "Generation settings: attributes, seeds, archetypes, encounters and names"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "Official blank world for each branch: attributeSettings, authorSeeds, characterArchetypes, locationArchetypes, regionArchetypes, encounterElements, nameFilterSettings, randomNames and the default aiInstructions text, fetched 2026-12-08"
  - "Our own POST /validate runs on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: every attributeSettings field removed in turn; number, string, list and object values in the four attribute maps; stat modifier entries with known and unknown variables, a missing amount and an extra key; unknown attribute names; out-of-range starting values; attributeEvasionModifiers; and the example on this page"
  - "POST /validate runs of 2026-12-08 on the seed, archetype, encounter and name maps (in AI task instructions and generation settings)"
  - "Validator size probes, 2026-12-09: attribute names and name-filter replacements at the publish boundary on prod, beta and alpha; draft limits on prod and beta"
  - "Live play on private test worlds, prod (engine v38) and alpha, Dec 8-9, 2026: skill check modifiers at strength 8; starting attributes on the character sheet"
  - "Live play in test worlds, Sep 2026: travel encounters with encountersEnabled on and off"
  - "Field survey of 2 real worlds per branch, 2026-12-08 (entry counts only)"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: the creator's random-name button drew three names from the world's randomNames; strength 11 showed a +2 check modifier"
summary: "What each field of attributeSettings does and accepts, and how the seed, archetype, encounter and name settings feed the text Voyage generates, with what is still untested."
---
These world settings shape what Voyage makes up while a game runs: the numbers behind a character's attributes, and the raw material the AI draws on when it writes new NPCs, places, travel encounters and names. They all sit at the top of `initialGameState`, outside `entities`. Their blank-world values are the same on prod, beta and alpha, and every validator answer on this page was the same on all three branches at the draft and publish stages.

The text tasks that read these settings, and their size limits, are in [AI task instructions and generation settings](ai-instructions.md#generation-settings). How to write that text is in [Writing the AI task instructions](writing-ai-instructions.md).

## attributeSettings

[`attributeSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/attributeSettings.html) names the attributes and sets their numbers. "Required" means that removing the field was a `game-state.schema.invalid-value` error.

| Field | Default | Required | Shape the validator states | What the evidence says |
| --- | --- | --- | --- | --- |
| `attributeNames` | strength, dexterity, constitution, intelligence, wisdom, charisma | yes | list of strings | The names every other attribute reference must match. |
| `startingAttributeValue` | 8 | yes | number | Every attribute's value for a new character. Our test characters started at 8 in all six. |
| `startingAttributePoints` | 16 | yes | number | Points to spend in the character creator. |
| `maxStartingAttribute` | 16 | yes | number | The highest an attribute can start. Premade characters above it fail (below). |
| `attributeBonusModifier` | 2.5 | yes | number | See [How an attribute modifies a check](#how-an-attribute-modifies-a-check). |
| `lowAttributeThreshold` | 2 | yes | number | Read with `lowAttributeTraits`. Not described by any source. |
| `lowAttributeTraits` | `{}` | yes | `{ [attribute]: string }` | Not described by any source. |
| `attributeStatModifiers` | `{}` | yes | `{ [attribute]: [{ variable, amount }] }` | Bonuses an attribute gives to resources, skills and stats. |
| `attributeDamageModifiers` | `{}` | no | `{ [attribute]: number }` | Which attributes raise outgoing damage. |
| `attributeDamageReductionModifiers` | `{}` | no | `{ [attribute]: number }` | Which attributes reduce incoming damage. |

The two damage maps were the only optional fields: removing either one still validated with no warning.

### Attribute names

- Every Skill's `attribute`, every `player-attribute` effect and the premade characters' attributes must use a name from `attributeNames`, matched exactly. Renaming or emptying the list left the blank world's seven skills pointing at old names: one `game-state.invariant.invalid-choice` warning per skill, and the world still validated. See [Skill checks](skill-checks.md#attribute-settings).
- An empty list and a list with a duplicate name both validated.
- A world can have 30 attribute names at publish, each up to 64 characters: 31 names, or a 65-character name, failed at publish on prod, beta and alpha while the draft stage still passed. The size probes on prod and beta put the draft limits at 45 names and 96 characters. The validator names these limits in its messages (`attribute-name-count` and `attribute-name`). See [Limits](limits.md).

### Starting values and caps

The validator did not compare the starting numbers with each other. A `startingAttributeValue` of 20 with a `maxStartingAttribute` of 16, negative or fractional `startingAttributePoints`, a negative `lowAttributeThreshold` and a `maxStartingAttribute` of 0 all validated. A string where a number belongs was an error.

The one cross-check is on premade characters: an attribute above `maxStartingAttribute` is `game-state.invariant.premade-attribute-cap`, an error at both stages. Studio points these out ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). The play cap is a different field, `progressionSettings.maxAttributeValue`; see [Levels, XP, abilities and resources](progression.md#level-curve-and-level-up-rewards).

### How an attribute modifies a check

In December 2026 checks on prod and alpha, a character with strength 8 had `strength −5` in the modifier list of every athletics check (more than 20 checks). That fits (8 − 10) × `attributeBonusModifier` (2.5) = −5. In a round 6 test, strength 11 showed `strength +2`, which fits (11 − 10) × 2.5 = 2.5 shown rounded down. Two values fit, so the formula is likely but not fully confirmed. Untrained skill checks include the linked attribute modifier ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). The other check terms are in [Engine formulas](engine-formulas.md#skill-checks).

### attributeStatModifiers

Each attribute maps to a list of `{ "variable": ..., "amount": number }` entries. The notes describe it: "One attribute can also now boost several resources, each by its own amount" ([Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084)).

What the validator accepted:

- **`variable`** must be one of the world's skill ids, attribute names, resource ids or the stats `armor` and `damage`. An unknown one (`"stamina"`) drew `game-state.invariant.invalid-reference`, a warning, and the message listed the allowed ids: for the starter world "acrobatics, armor, athletics, charisma, constitution, damage, dexterity, health, intelligence, intimidation, investigation, performance, persuasion, strength, survival, wisdom".
- **`amount`** is required. Leaving it out was an error.
- An extra key in an entry drew `game-state.schema.unknown-field`.
- A number, string or object in place of the list was an error.
- An attribute name that is not in `attributeNames` (`"luck"`) validated with no warning. Check your spelling yourself.

We have not tested how `amount` is applied: per attribute point, per point above some base, or once.

### attributeDamageModifiers and attributeDamageReductionModifiers

Each maps an attribute name to a number. The notes introduced them as the way a world defines "which attributes affect outgoing damage and incoming evasion/reduction", naming `attributeDamageModifiers` and `attributeEvasionModifiers` ([Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219)). The current schema has no `attributeEvasionModifiers`: on all three branches it drew `game-state.schema.unknown-field`. Use `attributeDamageReductionModifiers`.

A string, list or object value was an error. An attribute name not in `attributeNames` validated with no warning. Combat skills get their attribute damage bonus even when the linked names differ only in capitalization ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). No damage log we have read shows an attribute term, so what the number does is untested; see [Engine formulas](engine-formulas.md#what-does-not-change-damage).

### lowAttributeTraits

Each attribute maps to one string. The validator checked only that it is a string: a trait id, a trait name, an id that does not exist and an unknown attribute name all validated with no warning. The name suggests a trait given when an attribute is at or below `lowAttributeThreshold`, but no source says so and we have not tested it.

## authorSeeds and the three archetype maps

These four settings, and `encounterElements` below, are maps from an entry name to one string. Their shared validator rules (values must be strings, `{}` validates, removing the key is an error, no per-entry size limit found) are in [AI task instructions and generation settings](ai-instructions.md#rules-shared-by-the-seed-archetype-and-encounter-maps).

| Setting | Blank-world entries | Each entry is |
| --- | --- | --- |
| [`authorSeeds`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/authorSeeds.html) | 19, named after fantasy authors | Five lines on how to show characters ("You show characters through ...", "You focus on ...") |
| [`characterArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/characterArchetypes.html) | 22, such as Survivor | `Drives:`, `Traits:`, `Morality:` and `Relationships:` lists |
| [`locationArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/locationArchetypes.html) | 11, such as Web of Corruption | `Atmosphere:`, `Tensions:`, `Patterns:` and `Secrets:` lists |
| [`regionArchetypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/regionArchetypes.html) | 23, such as Disputed | `Geography:`, `Dynamics:`, `History:` and `Atmosphere:` lists |

What reads them, from the default text and the notes:

- The default `generateNPCDetails` text says "You will be provided with author information below that should influence the character you create", and has a `personality_archetype_information` section: "You may be provided with archetype information". It tells the AI to use an archetype "without explicitly mentioning the framework", and to make lower-tier characters "without archetype guidance" closer to common tropes. So archetypes are offered for some NPCs, not every one.
- The notes tie the creative seed and archetype sections to generating NPC, location and region details: worlds with empty ones no longer fail there ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)).
- None of the sources says how an entry is picked, or whether a name is ever chosen on purpose.

These settings shape **generated** NPCs, locations and regions: the ones the game fills in or invents. Nothing in the sources says they change records you wrote. The player's own character comes from the character creator, and no source shows the creator reading these maps.

How to use them, given what is known:

- Replace the default entries with ones that fit your world. A fantasy court world and a space station want different archetypes. The entry name is free text.
- Keep the blank world's pattern (labeled short lists). It is what the default instructions were written against.
- To stop a kind of flavor, remove the entries you don't want. `{}` validates, and the notes say empty sections no longer make generation fail.

In the field survey, the two real worlds per branch held more character, location and region archetypes than two blank worlds (72, 38 and 63 against 44, 22 and 46) and fewer author seeds (21 against 38). The survey records counts, not text.

## encounterElements

[`encounterElements`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/encounterElements.html) holds 21 entries in a blank world, each a short bullet list. Their names fall into three groups: places (Inhabited Places, Military & Defense, Criminal & Hidden and others), people (Merchants & Traders, Travelers, Outlaws, Displaced, Hostile and others) and kinds of encounter (Combat & Danger, Social & Diplomatic, Mystery & Investigation, Aid & Rescue, Natural & Environmental).

Encounters need more than this map:

- `locationSettings.encountersEnabled` turns travel encounters on. It is `false` in a blank world. In our September 2026 tests it was the only setting that reliably stopped them.
- The `generateEncounters` task writes them. A marker line in its `custom` section reached the story in September 2026.
- The engine decided when travel was interrupted. The world's text only shaped what happened.
- A region whose description called it dangerous got local trouble even when an encounter rule said otherwise.

We have not isolated `encounterElements` itself: no test has shown a custom entry turning up in an encounter.

## Name filter and random names

[`nameFilterSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/nameFilterSettings.html) maps a name to `{ "replacements": [ ... ] }`. The blank world filters ten names that AI models overuse, with 82 replacements in all. The alpha notes call them banned names and say they are cleaned out of NPC-generated structured data ([Alpha, July 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1524561466286670036)) and out of generated quest and problem details ([Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941)). In Studio the settings are under Content → Characters ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).

- A plain string instead of the object, or a non-string replacement, is an error.
- A multi-word key, an empty list and `{}` validate.
- Each replacement can be 64 characters at publish: 65 failed at publish on all three branches (validator code `name-filter-replacement`), and the prod and beta size probes put the draft limit at 96. We found no limit on how many entries or replacements.

[`randomNames`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/randomNames.html) holds two lists, `male` and `female`, with 63 names each. A third list draws an `unknown-field` warning. No source says when the engine draws from them. In a round 6 prod test (December 2026), the character creator's random-name button gave three names, all from the world's lists. The one NPC the game generated in that test had a name from neither list, which is too little to judge.

Neither setting changes names you wrote on your own records, as far as any source says.

## Example

This validated at the draft and publish stages on prod, beta and alpha, with 0 errors and 0 warnings, when merged into the starter world. Each map replaced the blank world's map entirely. Validation shows the shape is accepted; it does not show what the AI does with the text.

```json
{
  "attributeSettings": {
    "attributeNames": ["strength", "dexterity", "constitution", "intelligence", "wisdom", "charisma"],
    "startingAttributeValue": 8,
    "startingAttributePoints": 16,
    "maxStartingAttribute": 16,
    "lowAttributeThreshold": 2,
    "lowAttributeTraits": {},
    "attributeBonusModifier": 2.5,
    "attributeStatModifiers": {
      "constitution": [{ "variable": "health", "amount": 2 }]
    },
    "attributeDamageModifiers": { "strength": 1 },
    "attributeDamageReductionModifiers": { "constitution": 1 }
  },
  "characterArchetypes": {
    "Dock Boss": "Drives:\n- control of the harbor\n- respect\n\nTraits:\n- loud\n- generous to the loyal\n\nMorality: keeps his word, breaks heads\n\nRelationships:\n- owes the guild\n- feared by sailors"
  },
  "locationArchetypes": {
    "Smugglers' Haven": "Atmosphere:\n- salt and tar\n- quiet deals\n\nTensions:\n- guild vs smugglers\n\nSecrets:\n- hidden cellars"
  },
  "regionArchetypes": {
    "Storm Coast": "Geography:\n- marsh and dunes\n- shifting channels\n\nDynamics:\n- storms close roads\n- wrecks wash ashore"
  },
  "authorSeeds": {
    "Harbor Storyteller": "You show characters through the work they do with their hands\nYou focus on debts and favors between neighbors"
  },
  "encounterElements": {
    "Coast Hazards": "- storm surges\n- sinking mudflats\n- capsized boats"
  },
  "nameFilterSettings": {
    "Elara": { "replacements": ["Thea", "Cora"] }
  }
}
```

## Validator messages on this page

| Code | Severity | When |
| --- | --- | --- |
| [`game-state.schema.invalid-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-schema-invalid-value) | error | A required field removed, or a value of the wrong type |
| `game-state.schema.unknown-field` | warning | An unknown field, such as `attributeEvasionModifiers` |
| `game-state.invariant.invalid-reference` | warning | An unknown `variable` in `attributeStatModifiers` |
| `game-state.invariant.invalid-choice` | warning | A skill's attribute not in `attributeNames` |
| `game-state.invariant.premade-attribute-cap` | error | A premade's attribute above `maxStartingAttribute` |

## Not yet tested

- What `attributeStatModifiers` amounts, the two damage maps, `lowAttributeTraits` and `lowAttributeThreshold` do in play.
- The attribute check formula at any value other than 8.
- How author seeds and archetypes are picked, and whether a custom entry shows up in a generated NPC, location or region.
- Whether a custom `encounterElements` entry shows up in an encounter.
- The name filter in play, and whether generated NPCs draw from `randomNames`.

## Summary

- `attributeSettings` has eight required fields and two optional damage maps. The validator checks types, not whether the numbers make sense together.
- `attributeStatModifiers` takes `{ attribute: [{ variable, amount }] }`, and `variable` must be a skill, attribute, resource or `armor`/`damage`. The damage maps take `{ attribute: number }`; `attributeEvasionModifiers` is not a field.
- Author seeds and archetypes feed the details the game generates for NPCs, places and regions. Encounter elements feed travel encounters, which only happen when `encountersEnabled` is on.
- The name filter swaps overused generated names; replacements hold 64 characters each at publish.

**Read more:** [AI task instructions and generation settings](ai-instructions.md), [Writing the AI task instructions](writing-ai-instructions.md), [Skill checks](skill-checks.md), [Character creation](character-creation.md), [Engine formulas](engine-formulas.md), [Image model and image prompt settings](image-settings.md).
