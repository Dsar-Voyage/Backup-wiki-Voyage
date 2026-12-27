---
title: "Designing traits"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-27
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "Validator probes of empty Trait and TraitCategory components on prod, beta and alpha, fetched 2026-12-08"
  - "POST /validate on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: a trait chain with unlockedBy, excludedBy and a characterLevel requirement; a trait requirement; a trait gated by a story start id; a trait listed in no category, in a premade and in the level-up pool; player-traits add, remove and set with a list; an empty trait category"
  - "POST /validate, 2026-12-09, prod: a maxSelections field inside a subcategory (unknown-field warning); empty traits and subcategories (valid)"
  - "Field survey of 2 real worlds per branch, 2026-12-08: 2,910 traits and 32 trait categories, 10 of them with subcategories"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 25, Sep 14, Sep 21, Sep 28, Oct 26, Oct 27, Nov 2), Beta (Jul 10), Alpha (May 18, Jul 8, Aug 18, Sep 3, Sep 23, Oct 16, Oct 21, Nov 13), 2026"
  - "Live play of a test world's character creator, Oct 2026: picking one trait hid every trait whose unlockedBy did not include it"
  - "Our field notes from test worlds on engine v37, Oct 2026: gated creator steps appearing live, trigger-added traits granting no starting items, removed options left on old characters"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: triggers added traits that showed on the character sheet; a trait rule placed after character 1,040 of narrative effects was followed on 2 of 6 turns, a short trait's rule on 2 of 3"
  - "Narrator read limit for trait narrative effects, as reported by the Voyage team"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: player-traits set with a list replaced all traits, remove and list add worked, the condition matched ids not names; a trait rule after character 1,500 was followed; the level-up pool's traits were offered"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the trait chain with its two categories named in Name.name and described in Description.text, draft and publish, 0 errors and 0 warnings; the same chain with name and description inside TraitCategory failed (\"TraitCategory requires Name.\"); subcategories, a maxSelections inside a subcategory (unknown-field warning), an empty traits list and a 501-character Name.name (publish) gave the same answers on all three; Beta patch notes of December 14, 2026 (2.67.0)"
  - "POST /validate, prod, beta and alpha, draft and publish, 2026-12-15: traits counted 1,750,001 characters fail at publish with game-state.limit.traits (\"Traits exceeds the 1,750,000 character limit by 1 character\", path $.traits) and pass at draft, where the limit is 2,625,000; the count is the JSON of all Trait components keyed by trait id (see Limits)"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate, publish, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 33), 2026-12-27, nothing saved: what counts toward the trait total in the current layout, one change at a time on the starter trait plus 12 worlds of up to 350 more traits; each trait counts once under its name with the fields of all its components merged, only with a Template; same numbers on all three branches"
summary: "How to build trait categories, chains, class paths, story-start gates, level-up picks and trigger-only traits, and what is known about adding and removing traits in play."
---
Traits are the building blocks of a Voyage character. A trait can change skills, attributes and resources, hand out items and abilities, and tell the narrator how the character behaves. This page is about design: how to group traits, chain them, gate them and change them during play. The field list for each record is in [Character creation](character-creation.md#trait); this page does not repeat it.

## Categories are the creator's steps

Each [`TraitCategory`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/TraitCategory.html) is one step of the custom character creator. It needs `maxSelections` and `traits` (trait ids) in `TraitCategory` and a name in `Name.name`, and its optional description, in `Description.text`, shows above the choices. Since Voyage 2.67 the name and description sit in those shared components instead of `TraitCategory` ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)); a category with `name` inside `TraitCategory` failed on all three branches on December 15, 2026 with "TraitCategory requires Name." (`game-state.entity.invariant`) and an unknown-field warning. Trait records followed on December 22, 2026 ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)): a trait's name and description now sit in `Name` and `Description` too, as in the examples below. On December 27 a trait with its `name` still inside `Trait` failed on production ("Trait requires Name."), while beta and alpha only warned about an unknown field.

- **Order.** The creator shows categories in the order you set in Studio ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)).
- **Skipped when empty.** The creator skips categories with no available options ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). The alpha note adds that navigation, drafts and Review no longer get stuck on empty required categories ([Alpha, September 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1552452221453737997)). A category with an empty `traits` list validates.
- **Subcategories.** `subcategories`, a list of `{ name, description, traits }`, groups traits inside one step. 10 of the 32 surveyed categories use it. There is no per-group limit: a `maxSelections` inside a subcategory drew `game-state.schema.unknown-field` on prod (December 9) and on all three branches (December 15). Older notes describe a `subcategory` field on each trait; the validator no longer knows it ([Character creation](character-creation.md#traitcategory)).
- **The 40-trait cap.** Players keep up to 40 starting traits, and the validator errors when a custom or premade character can start with more ([Alpha, July 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1524561466286670036)).

How `maxSelections` is enforced when a category has subcategories is not yet tested.

## Chains and prerequisites

Two trait fields make one choice depend on another ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)):

- `unlockedBy`: the trait is offered only when the character has one of these.
- `excludedBy`: the trait is hidden when the character has one of these.

Both take trait ids or story start ids. The creator applies them as the player picks, and randomizing a character follows the same rules. The alpha note adds that the creator clears selections that become incompatible ([Alpha, September 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545220185500418202)).

What we saw:

- In October 2026, picking one trait hid every trait whose `unlockedBy` did not include it.
- In our v37 test worlds, a category whose traits were all locked appeared as a step only once a pick unlocked it, and it appeared the moment that pick was made. Changing an earlier pick dropped later picks it no longer allowed.

`requirements` is the third gate. Each entry is `{ "type": "resource" | "attribute" | "skill" | "trait", "variable", "amount" }` or `{ "type": "characterLevel", "amount" }`. The validator accepts both shapes. How the creator and level-up picks use requirements is not yet tested.

This chain validated at the draft and publish stages on prod, beta and alpha on 2026-12-09, and again with the 2.67 category shape on 2026-12-15, with 0 errors and 0 warnings. "Watch Sergeant" needs "Soldier", "Smuggler" is closed to soldiers, and "Veteran" requires level 5:

```json
"trat0101": {
  "id": "trat0101",
  "components": {
    "Trait": {
      "traitNarrativeEffects": "The character is disciplined and knows drill.",
      "skills": [], "attributes": [], "resources": [], "abilities": [],
      "requirements": [], "unlockedBy": [], "excludedBy": []
    },
    "Name": { "name": "Soldier" },
    "Description": { "text": "You served in the harbor watch." },
    "Template": {}
  }
},
"trat0102": {
  "id": "trat0102",
  "components": {
    "Trait": {
      "traitNarrativeEffects": "Others in the watch defer to the character.",
      "skills": [], "attributes": [], "resources": [], "abilities": [],
      "requirements": [], "unlockedBy": ["trat0101"], "excludedBy": []
    },
    "Name": { "name": "Watch Sergeant" },
    "Description": { "text": "You led a squad." },
    "Template": {}
  }
},
"trat0103": {
  "id": "trat0103",
  "components": {
    "Trait": {
      "traitNarrativeEffects": "The character knows the hidden coves.",
      "skills": [], "attributes": [], "resources": [], "abilities": [],
      "requirements": [], "unlockedBy": [], "excludedBy": ["trat0101"]
    },
    "Name": { "name": "Smuggler" },
    "Description": { "text": "You ran salt past the watch." },
    "Template": {}
  }
},
"trat0104": {
  "id": "trat0104",
  "components": {
    "Trait": {
      "traitNarrativeEffects": "The character has seen real battle.",
      "skills": [], "attributes": [], "resources": [], "abilities": [],
      "requirements": [{ "type": "characterLevel", "amount": 5 }], "unlockedBy": [], "excludedBy": []
    },
    "Name": { "name": "Veteran" },
    "Description": { "text": "Unlocked at level 5." },
    "Template": {}
  }
},
"tcat0101": {
  "id": "tcat0101",
  "components": {
    "TraitCategory": { "maxSelections": 1, "traits": ["trat0101", "trat0103"] },
    "Name": { "name": "Path" },
    "Description": { "text": "Choose your past." },
    "Template": {}
  }
},
"tcat0102": {
  "id": "tcat0102",
  "components": {
    "TraitCategory": { "maxSelections": 1, "traits": ["trat0102"] },
    "Name": { "name": "Rank" },
    "Template": {}
  }
}
```

Every broken id in `unlockedBy`, `excludedBy` or a category's `traits` is only a warning (`game-state.invariant.invalid-reference`), so a typo leaves a trait locked forever without stopping the save.

## Class paths

Voyage has no class record. A class is a category whose traits open the rest of the build. The same fields do the work:

- **Abilities through traits.** A trait's `abilities` lists ability ids. Trigger-added traits that reference world abilities make those abilities available at once ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525261016592683159)). On alpha, traits can also grant discovered custom abilities that are not in the world's ability list, and granted abilities leave the purchase list ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953)). See [Abilities](progression.md#abilities).
- **Skills and attributes.** `skills` and `attributes` carry modifiers. Trigger-granted skill bonuses apply when a trigger adds a trait and reverse when it is removed ([Alpha, May 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1506037171130335232)).
- **Follow-up choices.** Put each class's specializations in a later category, each `unlockedBy` its class trait. Because empty categories are skipped, a class with no specializations shows no extra step.

## Gating by story start

`unlockedBy` and `excludedBy` also accept story start ids, and the available traits update when a player changes their start ([Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636)). A trait with `"unlockedBy": ["strt0001"]` validated on all three branches. This gives each start its own backgrounds without a trigger. See [Story starts and openings](story-starts.md).

## Level-up picks

`progressionSettings.levelUpTraitPool` lists trait ids offered after creation, every `traitPickEveryLevels` levels (10 in a blank world), `traitPicksPerGrant` at a time ([Beta, July 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1525247313079959623); [progressionSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/progressionSettings.html)). A missing trait id in the pool is an error, `game-state.invariant.progression-level-up-trait-missing`. A trait in the pool needs no category. A crash when a level-up trait granted a new skill was fixed in [Prod, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636), and on alpha invalid level-up selections now leave trait picks unspent ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)). We have not yet seen a level-up trait pick in play. See [Levels, XP, abilities and resources](progression.md).

## Traits players never pick

Some traits should only come from the story: a curse, a blessing, a rank. Keep such a trait out of every category. A trait listed by no category validated with no diagnostic on all three branches, and so did a premade character and the level-up pool listing it. In our v37 test worlds we put trigger-only traits in no category for this reason.

Whether a trait in no category can ever appear in the v38 creator is not yet tested. Don't rely on an empty category to hide it: an older v37 test saw an empty category still render a step, though the September 28 notes say empty categories are now skipped.

## Adding and removing traits in play

The [`player-traits` effect](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-player-traits) takes `add`, `remove` or `set`, and its `value` is a trait id or a list of ids. The [`player-traits` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-player-traits) takes `contains` or `notContains`. These three triggers validated at the draft and publish stages on prod, beta and alpha:

```json
"trig0301": {
  "id": "trig0301",
  "components": {
    "TriggerDefinition": {
      "recurring": false,
      "conditions": [{ "type": "action-text", "operator": "contains", "value": "drink the tide" }],
      "effects": [{ "type": "player-traits", "operator": "add", "value": "trat0105" }]
    },
    "Name": { "name": "Mark" },
    "Template": {}
  }
},
"trig0302": {
  "id": "trig0302",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "player-traits", "operator": "contains", "value": "trat0105" },
        { "type": "action-text", "operator": "contains", "value": "wash away" }
      ],
      "effects": [{ "type": "player-traits", "operator": "remove", "value": "trat0105" }]
    },
    "Name": { "name": "Unmark" },
    "Template": {}
  }
},
"trig0303": {
  "id": "trig0303",
  "components": {
    "TriggerDefinition": {
      "recurring": false,
      "conditions": [{ "type": "read-boolean", "key": "reset", "operator": "equals", "value": true }],
      "effects": [{ "type": "player-traits", "operator": "set", "value": ["trat0001", "trat0105"] }]
    },
    "Name": { "name": "Set all" },
    "Template": {}
  }
}
```

Here `trat0105` is a trait record of your own, built like the chain above.

What we know from play and the notes:

- **Adding works.** In December 2026 on prod, triggers added traits, and each showed on the character sheet the same turn. The State Editor listed the added trait as a copy on the character with its own id, pointing back to the world's trait.
- **Use ids, and typed triggers for new traits.** In v38, a trait added by a full-document save under a temporary key gets a generated id that differs per world. A script that named the trait did nothing. Let the script set a flag and let a typed trigger add the trait: [recipe 10](trigger-recipes.md#10-add-new-v38-records-through-typed-triggers).
- **Items don't come along.** In our v37 tests, traits added by a trigger granted no starting items, so put the items on the trait the player picks. The alpha notes say trait changes made by the narrator can grant configured skills, abilities and starting items ([Alpha, August 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539402429798293524)); we have not tested that.
- **Removal fixes.** Triggers that change player traits no longer remove custom traits while leaving their bonuses behind ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)). Undoing a trigger that removed a trait no longer corrupts traits and skill bonuses ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). On alpha, trait names ignore capitalization and repeated adds don't duplicate a trait or its bonuses ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)).
- **The narrator can change traits too.** The AI adds, updates and removes player traits more reliably since [Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986).

In round 6 (December 2026, prod): `set` with a list replaced every trait the character had, `remove` by id took one off, and `add` with a list added each. The `player-traits` condition matched a trait id with `contains`; the trait's name never matched.

## Narrative effects: room for real mechanics

`traitNarrativeEffects` is the text the narrator gets about the trait. The validator limits `description` plus `traitNarrativeEffects` together to 6,000 characters at publish and 9,000 in a draft (`game-state.limit.trait-text-total`).

The Voyage team had reported that the narrator reads only the first 1,000 characters of narrative effects. On December 14, 2026 the team reported that this read limit is gone. That matches our tests. In December 2026 on prod, a rule placed after character 1,040 of a 1,110-character text was still followed on 2 of 6 turns, about as often as a short trait's rule (2 of 3). In a round 6 test, a rule after character 1,500 of one trait was followed on 4 of the 8 turns after the trait was added, always together with a rule at character 480 of another trait, and neither came back after the traits were removed. So the narrator saw text well past 1,000 characters in our tests.

The whole world has a trait budget as well: all traits together may hold 1,750,000 characters at publish (`game-state.limit.traits`, "Traits exceeds the 1,750,000 character limit by N characters"). The validator counts the JSON of every trait under its name, so names (twice), descriptions, narrative effects, starting items, lists and field names all count. A draft is checked only against 2,625,000, so a world that grows its narrative effects can pass every draft check and still fail at publish (prod, beta and alpha, December 15, 2026). 350 traits of 5,000 characters already exceed it. [Measure your trait total](limits.md#measure-your-trait-total) shows the exact rule and how to read your number from the validator.

The per-trait total above still applies, so a trait can now carry real mechanics within 6,000 characters for card and narrative effects together: how it is used, what it costs, how it grows, how it fails, what counters it, and how the world reacts. Every trait a character has is read each turn, so budget the whole build as well as each trait. Tie growth and costs to things the game tracks (level, skills, statuses, triggers). The narrator cannot keep a count over many turns ([Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html)). When you write long narrative effects:

- Put the rules the narrator must follow early, most important first.
- Keep flavor for players in `description`.
- Check lengths before you save: each trait against 6,000 and all traits against 1,750,000. A draft save does not warn you about either publish limit; the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) does.

See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html#ordering-trait-narrative-effects).

## Changing traits after release

- New characters created after a world update get the updated traits ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)).
- In our v37 test worlds, traits removed from the creator stayed on premades and saved characters that already had them. Keep retired trait names out of new categories, or remove the old traits with a trigger at the start of a new game.
- Customizing a premade lost its original traits until [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964), and changing a premade's traits blocked the start until [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037).

## Pitfalls

- **Save traits before premades that list them.** A save that added both under temporary keys failed with 400 "Create the entity first" ([Character creation](character-creation.md#gotchas)).
- **Broken links are quiet.** A typo in `unlockedBy`, `excludedBy` or `traits` is a warning; a typo in a premade's `traits` draws nothing.
- **Lore with the same name.** Before v38, a trait that shared its name with a lore entry never reached the character; on v38 in December 2026 it worked ([Factions, NPC types, lore and relationships](factions-and-lore.md)).

## Branch differences

Trait and trait category fields, and every validator answer on this page, were the same on prod, beta and alpha on 2026-12-09 and again on 2026-12-15, after 2.67 moved the category's name and description to `Name` and `Description` on all three. Several fixes reached alpha first: trait capitalization (alpha October 21, prod no matching note), clearing incompatible picks (alpha September 3), and unspent invalid level-up picks (alpha November 13).

## Not yet tested in play

- Trait `requirements` in the creator.
- `maxSelections` with subcategories, and whether a trait in no category ever shows in the creator.
- Whether any cut applies to narrative effects at all; ours followed a rule after character 1,500.

## Summary

- Categories are creator steps in your order; empty ones are skipped. Group inside a step with `subcategories`.
- `unlockedBy` and `excludedBy` take trait ids and story start ids and are applied live; broken ids are warnings only.
- A class is a category whose traits grant abilities and unlock later categories.
- Traits only the story should grant belong in no category; they validate there, in premades and in the level-up pool.
- `player-traits` adds, removes or sets traits by id; all three are tested on v38 (`set` replaces every trait). Use typed triggers for records added by a save.
- Narrative effects are no longer cut at 1,000 characters (Voyage team, Dec 14, 2026); the validator's 6,000-character total for card plus narrative effects still applies. Put the narrator's rules first.
- Traits in `levelUpTraitPool` were offered at level-up picks under "Unlockable Traits" (round 6).

**Read more:** [Character creation](character-creation.md), [Story starts and openings](story-starts.md), [Levels, XP, abilities and resources](progression.md), [Trigger recipes](trigger-recipes.md), [Working with the v38 entity format](v38-entities.md), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).
