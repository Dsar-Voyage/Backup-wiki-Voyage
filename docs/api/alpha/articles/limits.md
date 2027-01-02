---
title: "Limits"
section: reference
branches: [prod, beta, alpha]
verified: 2027-01-02
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "Voyage patch notes, Jun-Dec 2026 (linked per row)"
  - "Official agent guide and Creator API description, Dec 2026"
  - "Validator responses and live testing, Oct-Dec 2026"
  - "Our own POST /validate runs on the starter world, prod, beta and alpha, 2026-12-08: a trigger with 6 conditions and a trigger of 10,550 characters both pass the draft stage and fail the publish stage (game-state.limit.trigger-condition-count, game-state.limit.trigger-size)"
  - "POST /validate, publish, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 33), 2026-12-28, nothing saved: the trigger size count at 10,000 and 10,001 with names of 5, 10 and 100 characters, on TriggerDefinition and QuestTrigger; same answers on all three branches"
  - "Test-save edit, Nov 2026: triggers past 10,000 characters were accepted by the save, then script writeback in play discarded that phase's trigger changes"
  - "Live play logs, Oct 2026: on busy turns, scripts placed late in a phase were skipped while earlier ones ran (the 500 ms figure itself comes from community documentation, not our measurement); a timing probe on a test world measured whole phases under 100 ms"
  - "Official agent guide for each branch, sections Direct music upload flow, Music generation, Trailer upload and removal, Mutation and failure rules, fetched 2026-12-08"
  - "POST /validate length probes on the starter world, draft and publish, prod, beta and alpha, 2026-12-08, as recorded in the linked articles: item name and text (Items), GameMode fields and total (Game modes), aiInstructions sections and task totals, narratorStyle, worldBackground and questGenerationGuidance (AI task instructions), success tiers (Skill checks), ability tiers (Progression)"
  - "Response headers on Creator API requests, 2026-12-08: RateLimit-Limit 480 on every branch; Idempotency-Key rules from the official contract and guide (API errors)"
  - "Our own POST /validate runs on the starter world, prod, beta and alpha, draft and publish, 2026-12-08: just over each world-size limit (total size, lore, NPCs, locations, items, traits, abilities, semantic and mechanical triggers, skills, story starts), per-record text limits (lore, NPC, NPC type, location, region, faction, area, ability, story start, trait), per-effect and per-condition trigger limits (story text, write-string and npc-portrait values), and top-level world fields; the error messages state each limit"
  - "Full limits sweep, 2026-12-09: every text field, record count, section total, list and number on the starter world grown by POST /validate at draft and publish on prod, beta and alpha (about 2,500 calls per branch); 134 limits on prod and beta, 135 on alpha; an Area no Location lists fails at draft and publish on all three"
  - "POST /validate with a 65 MiB body, 2026-12-08: 413 request_too_large on all three branches"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: script budget: 3 of 5 scripts of 150 ms ran in one phase; a trait rule after character 1,040 was still followed"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed; 11 script-pushed effects applied 10; five 150 ms scripts in one phase: three ran, the fourth timed out, the fifth did not run"
  - "POST /validate on the starter world, publish, 2026-12-15: lore Description.text 4,000 passes and 4,001 fails (game-state.limit.world-lore-text) on prod and alpha; NPC type Description.text 8,000 passes and 8,001 fails on alpha (game-state.limit.npc-type-description); a trait category Name.name of 501 characters passes on prod"
  - "POST /validate on the starter world plus 180 to 1,000 generated traits, prod, beta and alpha, draft and publish, 2026-12-15: the trait total counted 1,750,000 passes and 1,750,001 fails at publish (\"Traits exceeds the 1,750,000 character limit by 1 character\", game-state.limit.traits, path $.traits); at draft 1,750,001 and 2,625,000 pass and 2,625,001 fails; the overrun matched the JSON of all Trait components keyed by trait id, in JavaScript string length, in every probe (name, description, unknown fields, list items, reordering, emoji, escapes, a missing requirements list, Name, Description and Template components each varied alone); padding one trait by 1,000,000 characters recovered the unpadded total exactly"
  - "POST /validate, publish, prod, 2026-12-15: a real test world of 1,829 traits (ids longer than 8 characters, 257 emoji-range characters, 4,839 non-ASCII characters in all) padded by 1,750,000 characters gave the total 1,627,105, exactly the count by the rule; the summed compact JSON of its Trait components was 1,582,587 (1,608,324 with Python's default ASCII escaping)"
  - "POST /validate, publish, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 33), 2026-12-27, nothing saved: what counts toward the trait total in the current layout, one change at a time on the starter trait plus 12 worlds of up to 350 more traits; each trait counts once under its name with the fields of all its components merged, only with a Template; same numbers on all three branches"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), world files use the version 39 layout"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, publish, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-30, nothing saved: every text field of the probed trigger conditions and effects at 98, 99 and 3,000 characters, plus values made of quote marks, backslashes, line breaks, accented letters and emoji"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31, nothing saved: write-array values as one item of 98 and 99 characters and as lists of one, two and 50 items, draft and publish"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31, nothing saved: write-string values of 98 and 99 letters, 49 and 98 double quotes, 98 line breaks and 98 accented letters, draft and publish"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2027-01-02, nothing saved: image links of 510 to 5,000 characters in npc-portrait and location-image effects, publish stage"
summary: "Every known Voyage limit in one place: world size, records, text fields, triggers, images, music and uploads, each with its source."
---
Every known limit on a Voyage world, with where it comes from. A limit from the patch notes links to the post that announced it, on the branch it was posted for; a limit from the official sources links to the page that states it. A dated post shows when a limit was announced, not that it is still the same today. If a number here no longer matches what you see, use the "Something wrong?" link.

## World size

The world limits were raised in one change, posted for alpha on [July 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1528882874890059877) and for beta on [July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941). The item catalog was raised again in November.

On 2026-12-08 we went just over each limit below with `POST /validate` on prod, beta and alpha. Every branch gave the same numbers, and the error message stated the limit. The publish numbers match the notes. Each size and count limit also has a draft limit 1.5 times as large (152 story starts), so a draft can hold more than you can publish. The trigger counts are not checked in a draft at all.

| What | Limit at publish (draft) | Validator code | Source |
| --- | --- | --- | --- |
| Whole world configuration | 12,500,000 characters (18,750,000) | `game-state.limit.total-size` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| World Lore | 1,000,000 characters (1,500,000) | `game-state.limit.world-lore` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| NPCs | 2,000,000 characters (3,000,000) | `game-state.limit.npcs` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Locations | 2,000,000 characters (3,000,000) | `game-state.limit.locations` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Items (the item catalog) | 350,000 characters (525,000) | `game-state.limit.items` | [Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084); our validator test |
| Traits | 1,750,000 characters, counted as in [Measure your trait total](#measure-your-trait-total) (2,625,000; a draft does not check 1,750,000) | `game-state.limit.traits` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test, 2026-12-15 |
| Abilities | 1,500 entries (2,250) | `game-state.limit.ability-count` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test; see [Abilities](progression.md#abilities) |
| Semantic triggers | 500 entries (not checked; 1,510 passed) | `game-state.limit.semantic-trigger-count` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Mechanical triggers | 4,000 entries (not checked; 7,000 passed) | `game-state.limit.mechanical-trigger-count` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Skill definitions | 250 (375) | `game-state.limit.skill-count` | [Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626); our validator test; see [Skill records](skill-checks.md#skill-records) |
| Story starts | 101 per world (152) | `game-state.limit.story-start-count` | [Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986); our validator test |
| Item tiers | 1 to 10, and at least one is required | `item-tier` | [Item tiers](item-tiers.md) |
| One item tier's `description` and `rarityGuidance` together | 2,000 characters at publish (3,000 at draft) | `game-state.limit.item-tier-instructions` | Our validator test, 2026-12-29 ([Item tiers](item-tiers.md#rules-the-field-list-does-not-show)) |
| Success tiers (`successLevelSettings`) | 2 to 20 tiers | `success-level-settings` | [Alpha, September 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1554678793690550272); our validator test, 2026-12-08 ([Skill checks](skill-checks.md#tier-errors)) |
| Ability tiers (`combatSettings.abilityTiers`) | 1 to 10 tiers; each name unique and at most 120 characters | `ability-tier-settings` | Our validator test, 2026-12-08 ([Progression](progression.md#learned-abilities-and-ability-tiers)) |

The character totals count each record as JSON, so ids, field names and short fields count along with the text. For traits we found the exact rule (below); for NPCs, items, lore and locations our count came within half a percent of the compact JSON of the records. In our probe, triggers with a [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story) condition counted as semantic and triggers with only a [`game-tick`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-game-tick) condition counted as mechanical. Triggers have no character total of their own: 1,300 triggers of about 9,800 characters each raised only the whole-world error.

### Measure your trait total

The trait limit is checked only at publish. A draft is checked against 2,625,000 instead, so a world between 1,750,001 and 2,625,000 trait characters passes draft validation and then fails to publish with:

```text
Traits exceeds the 1,750,000 character limit by 1 character
```

The code is `game-state.limit.traits` and the path is `$.traits`. On December 15, 2026 we validated generated traits on prod, beta and alpha: a total of exactly 1,750,000 passed at publish and 1,750,001 failed with the message above; at draft 2,625,000 passed and 2,625,001 failed with "Traits exceeds the 2,625,000 character limit by 1 character". All three branches counted the same.

**What counts.** The validator writes every trait into one JSON object with no spaces, and counts its length. Each trait sits under its name, with the fields of all its components side by side:

```text
{"Sea-Born":{"traitNarrativeEffects":"…","skills":[],…,"name":"Sea-Born","text":"Raised on the water.","items":[…]},"Smuggler":{…}}
```

This is the count since names and descriptions moved out of `Trait` (production, December 22, 2026). We measured it on December 27 on prod, beta and alpha by changing one thing at a time, and all three gave the same numbers:

- Every field of every component on the trait counts: `traitNarrativeEffects` and the lists in `Trait`, `name`, the description's `text`, `StartingItems.items`, the lists in `DamageAffinities`, the field names, and even a field the validator does not know.
- The name counts twice, because it is also the key: 10 more letters in a name added 20.
- A second trait with the same name is stored under its id instead. So is a trait with no name.
- A trait without `requirements` counts as if it had `"requirements":[]` (18 characters).
- A trait record with no `Template` counts nothing.
- Component names count nothing. If `Trait` still holds an old `name`, that one is used.
- Characters are counted as JavaScript counts them: an em dash is 1, an emoji 2. A line break, `"` or `\` is 2, because JSON escapes it. Numbers count as JavaScript writes them, so `1.0` counts as `1`.

So the sum of each trait's text is not the total, and a quick script can be off in either direction. Python's `json.dumps` escapes every non-ASCII character by default (6 characters for an em dash, 12 for an emoji), counts an emoji as 1 once unescaped, and writes `1.0` as `1.0`; summing `Trait` components one by one leaves out names, descriptions and starting items. This Python 3 function follows the rule; it matched the validator in all 13 test worlds of December 27 on each branch:

```python
import json

def trait_total(entities):
    traits = {}
    for rid, ent in entities.items():
        parts = ent.get("components") or {}
        if not isinstance(parts.get("Trait"), dict) or "Template" not in parts:
            continue
        flat = {"requirements": []}
        for component, fields in parts.items():
            if component != "Trait":
                flat.update(fields)
        flat.update(parts["Trait"])
        name = flat.get("name", rid)
        traits[rid if name in traits else name] = flat
    text = json.dumps(traits, separators=(",", ":"), ensure_ascii=False)
    return len(text.encode("utf-16-le")) // 2  # JavaScript string length
```

The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) counts the same way. It reports an error over 1,750,000 and a warning above 95% of it.

**Measure with the validator itself.** To read the exact number for your world, pad one trait in a scratch copy and let the publish check tell you the overrun:

1. Add P plain letters (`aaaa…`) to one trait's `traitNarrativeEffects`. Pick P large enough that the total passes 1,750,000; if you have no idea, use 1,750,000.
2. Send the copy to `POST /validate` with `"stage": "publish"`. Validation saves nothing, and the padded trait also fails `game-state.limit.trait-text-total`; ignore that error.
3. Read N from "Traits exceeds the 1,750,000 character limit by N characters". Your total is 1,750,000 + N − P.

On December 15, 2026 a world whose traits counted 940,333 by the rule of that day (each `Trait` keyed by its id, with the name and description inside it), padded by 1,000,000, gave N = 190,333 on all three branches: 1,750,000 + 190,333 − 1,000,000 = 940,333.

On a real test world of 1,829 traits, with long ids and some emoji, the pad probe on prod gave 1,627,105, the same as that rule. Summing the compact JSON of each `Trait` component gave 1,582,587, and 1,608,324 with Python's default escaping, so neither shortcut is safe near the limit.

Image links do not count against these character limits since [November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256).

Since 2.67 ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)) a lore entry's text sits in `Description.text` (and an NPC type's description too, on production since December 22), and the limits did not move: on December 15, 2026, 4,001 characters of lore `Description.text` failed at publish on prod and alpha with `game-state.limit.world-lore-text`, and 8,001 characters of an NPC type's `Description.text` failed on alpha with `game-state.limit.npc-type-description`; 4,000 and 8,000 passed.

During play, lore, items, factions, NPC types, NPCs, realms, regions, locations, areas and abilities can grow to 1.5 times their authored limits. What you publish still has to fit the normal limits ([Prod, September 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1547326052966080523)).

## Text fields

| What | Limit | Source |
| --- | --- | --- |
| A story start | 8,000 characters at publish, 12,000 in a draft, counted over the whole `StoryStart` record as compact JSON (name, description, lists and `storyStart` text), not only the text (`game-state.limit.story-start`) | [Beta, June 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1517269517967823010); our validator test, 2026-12-08: an 8,001-character `storyStart` in a small record was 166 over |
| "Write Your Own" opening instructions | 8,000 characters | [Prod, August 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541504917217484951) |
| One `aiInstructions` section (default, `custom` or added) | 5,000 characters at publish, 7,500 in a draft; 8,000 (12,000) in `generateNPCIntents`; counted as JSON, so a line break or `"` counts as 2 | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#how-instruction-text-is-shaped-and-measured)) |
| Story AI instructions (`generateStory`, whole task) | 30,000 serialized characters at publish, 45,000 in a draft | [Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461); [AI task instructions](ai-instructions.md#the-17-ai-tasks) |
| NPC Details (`generateNPCDetails`, whole task) | 26,000 serialized characters at publish, 39,000 in a draft | [Prod, August 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1540103255705522328); [AI task instructions](ai-instructions.md#the-17-ai-tasks) |
| Other `aiInstructions` task totals | `generateNPCIntents` 40,000, `generateNPCUpdates` 24,000, every other task 20,000 at publish; 1.5 times that in a draft; section names count | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#the-17-ai-tasks)) |
| `narratorStyle` | 2,000 characters at publish, 3,000 in a draft | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#narratorstyle)) |
| `storySettings.worldBackground` and `questGenerationGuidance` | 5,000 characters each at publish, 7,500 in a draft | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#storysettings)) |
| Game mode `name` / `description` | 120 / 500 characters at publish, 180 / 750 in a draft | Our validator test, 2026-12-08 ([Game modes](game-modes.md#game-modes)) |
| Game mode `instructions` and `npcIntentInstructions` | 5,000 characters each at publish, 7,500 in a draft | [Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530) (`npcIntentInstructions`); our validator test, 2026-12-08 ([Game modes](game-modes.md#game-modes)) |
| Game mode `askTheNarratorPrompt` | 1,000 characters at publish, 1,500 in a draft | Our validator test, 2026-12-08 ([Game modes](game-modes.md#game-modes)) |
| All game modes together | 100,000 characters at publish, 150,000 in a draft; the count includes more than your text | [Beta, June 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512601707299733554); our validator test, 2026-12-08 ([Game modes](game-modes.md#game-modes)) |
| Item `name` | 120 characters at publish, 180 in a draft | Our validator test, 2026-12-08 ([Items](items.md#required-fields)) |
| Item description, and item Media Content (such as a book's text) | 4,000 characters each at publish; the description is also checked in a draft, at 6,000 | [Prod, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1569428410202067084); [Items](items.md#required-fields) |
| Trait description plus narrative effects | 6,000 characters at publish, 9,000 in a draft (`game-state.limit.trait-text-total`) | Our validator test, 2026-12-08; [Narrator reliability](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html) |
| Trait narrative effects the narrator reads | no longer cut at 1,000 characters (Voyage team, Dec 14, 2026); in our earlier tests rules after character 1,040 and 1,500 were already followed. The 6,000-character validator total for description plus narrative effects still applies | [Narrator reliability](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html) |
| One World Lore entry's `text` | 4,000 characters at publish, 6,000 in a draft (`game-state.limit.world-lore-text`) | Our validator test, 2026-12-08 |
| One NPC record | 8,000 characters at publish, 12,000 in a draft, counted over the whole record, not one field (`game-state.limit.npc`) | Our validator test, 2026-12-08 |
| NPC type `description` | 8,000 characters at publish, 12,000 in a draft (`game-state.limit.npc-type-description`) | Our validator tests, 2026-12-08 and 2026-12-09 |
| Location `basicInfo` and `hiddenInfo`; Region and Faction `basicInfo`; Area `description` | 4,000 characters each at publish, 6,000 in a draft. On alpha the same limits apply to the `Description` and `Secrets` text of places and factions. | Our validator test, 2026-12-08 |
| Ability `description` | 2,000 characters at publish, 3,000 in a draft (`game-state.limit.ability-description`) | Our validator test, 2026-12-08 |
| No limit hit at 10,000 characters | Realm `basicInfo` (alpha: realm `Description`), premade character `description`, Quest `mainObjective`, Skill `description`; and at 500 characters, a lore entry's `name`, a trait category's `name` and a World Voice's `label` (since 2.67 all three are `Name.name`; a trait category's `Name.name` of 501 characters still passed at publish on prod, 2026-12-15) | Our validator test, 2026-12-08 |
| Name-filter mods | up to 150,000 characters pass validation | [Beta, June 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1517269517967823010); see [Mods and remixes](mods-and-remixes.md#what-a-mod-can-change) |
| Private Studio world notes | 50,000 characters | [Alpha, October 6](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1557166499213348975) |
| Private creation notes (`creationNotes`, the Studio scratch pad) | 2,000 characters | [Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568), [Alpha, September 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1545220185500418202) |
| World card description (new or edited) | 260 characters | [Alpha, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1569502069923119328) |
| World tags when creating a world | 10 tags, 25 characters each | [Creator API description](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds) |

`POST /validate` does not check the last four rows. A world with a 300-character `description`, 2,001 characters of `creationNotes`, 50,001 characters of `worldNotes` and 11 tags of 26 characters validated at draft and publish on all three branches.

## Triggers and scripts

| What | Limit | Source |
| --- | --- | --- |
| Conditions per trigger | 5, checked only at publish (`game-state.limit.trigger-condition-count`) | Our validator test, 2026-12-08; [Trigger recipes](trigger-recipes.md#2-let-the-script-decide-and-push-the-effects) |
| Effects applied per trigger in a turn, including ones the script pushes | 10 | [Trigger scripts](trigger-scripts.md#effect-cap-per-trigger) |
| One trigger or quest trigger, name included | 10,000 characters, checked only at publish (`game-state.limit.trigger-size`) | [Alpha, December 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-636068607db1) (names count); our validator tests, 2026-12-08 and 2026-12-28; [Troubleshooting](troubleshooting.md#a-trigger-passes-draft-validation-but-publishing-fails) |
| A [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-story) effect's `instruction`, and the `query` of a [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story) or [`action`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-action) condition | 1,000 characters each, checked only at publish; a line break counts as 1 (`game-state.limit.trigger-item-text`) | Our validator tests, 2026-12-08: 1,000 passed and 1,001 failed, drafts accepted 1,600 and 3,000; `action` measured 2026-12-30 |
| Any text `value` in a trigger [condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html) or [effect](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html), such as `action-text`, `story-text`, `read-string` or `write-string` | 100 characters counted as a JSON string, quotes included, so 98 characters of text; checked only at publish (`game-state.limit.trigger-item-value`). See [Text values in triggers](#text-values-in-triggers) | Our validator tests, 2026-12-08 and 2026-12-30: 98 passed, 99 failed |
| Script time | 500 ms per phase per tick, shared by all scripts in that phase (our test: 450 ms of script time ran, the next script timed out before 600 ms) | [Trigger scripts](trigger-scripts.md#time-budgets-errors-and-skipped-scripts) |
| [`npc-portrait`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-npc-portrait) image link in a trigger effect | 512 characters counted as a JSON string, quotes included, so 510 characters of link; checked only at publish (`game-state.limit.trigger-item-value`) | [Alpha, September 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1549575096572842184); our validator test, 2026-12-08: 510 passed, 511 failed, 800 passed in a draft |
| [`location-image`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-image) image link in a trigger effect | The same 512 and the same code, also only at publish, but counted without `https://images.aidungeon.com/`, and an upload link is counted in its short `uploads/…` form. So 510 characters after that shortening | Our validator test, 2027-01-02, prod and alpha: a plain link of 539 characters passed and 540 failed; a full upload link of 559 passed and 560 failed; a short link of 510 passed and 511 failed; 800 passed in a draft |

The validator counts a trigger as compact JSON (no spaces between keys and values): everything inside `TriggerDefinition` or `QuestTrigger`, plus the name as if it were one more field. With a simple name that is the JSON length of the definition, plus the letters of the name, plus 10. On December 28, on all three branches, a count of exactly 10,000 passed and 10,001 failed, for triggers and quest triggers alike. A quote mark in a name counts as 2. An `Order` component did not count.

On all three branches, a trigger with six conditions and a trigger of 10,550 characters both passed `POST /validate` at the draft stage and failed at the publish stage. The draft stage does not catch either limit. In one test save where triggers had been pushed past 10,000 characters, the save was accepted, but in play Voyage discarded that phase's trigger changes when a script wrote back. Keep every trigger under the limit even in drafts you only play-test.

### Text values in triggers

On December 30, 2026, on production and alpha, we grew every text field in the trigger conditions and effects we have examples for, at the publish stage:

- **`value`:** 98 characters passed and 99 failed on every condition type that takes text, and on every effect that takes plain text. It is the same for `equals`, `contains` and `regex`, so a long pattern or word list is the usual way to hit it. Split it over two triggers.
- **What counts:** the value as a JSON string. The two quotes around it count, and a quote mark, a backslash or a line break inside it counts as 2. Most emoji count as 2, an accented letter as 1.
- **Quotes and line breaks count twice,** because JSON writes each with a backslash. On December 31, a `write-string` value of 49 double quotes passed and one of 98 failed; 98 accented letters passed.
- **Lists:** a `write-array` list counts as one value, with its brackets, quotes and commas. On December 31, two items of 48 and 46 letters came to 101 and failed. Set the first items, then `add` the rest with more effects.
- **No limit found at 3,000 characters:** ids, storage keys, and the `text` of `party-next-step-set` and `quest-next-step-set`. The whole trigger still has to fit in 10,000.

The draft stage accepts longer values. The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) lists the ones that will not publish.

The 500 ms script budget comes from community documentation, and our December 2026 test fits it: of five 150 ms scripts in one phase, three finished, the fourth "timed out" and the fifth was skipped. We have also seen its effect: on busy turns, scripts placed late in a phase were skipped while earlier ones ran. A timing probe on a test world measured whole phases under 100 ms, so mid-turn script kills in large worlds have another cause.

Scripts are also killed when too many objects are loaded at once; that limit is a count of objects, not a number of characters. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

## Images, music and trailers

| What | Limit | Source |
| --- | --- | --- |
| One image file | 5 MiB; PNG, JPEG or WebP | [Image sizes](https://dsar-voyage.github.io/Backup-wiki-Voyage/images.html) |
| Image size | at least 600 × 600 pixels (world covers: any size); no maximum | [Image sizes](https://dsar-voyage.github.io/Backup-wiki-Voyage/images.html) |
| Moderated image uploads | 2,000 per day | [Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986) |
| New accounts | 100 Studio uploads a day for the first 48 hours | [Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538) |
| One music file | 25 MiB; MP3, WAV, OGG or M4A | [Alpha, September 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1549575096572842184) |
| Music uploads | 200 a day, counting failed or abandoned ones; account at least 48 hours old | Agent guide, "Direct music upload flow" ([guide index](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/guide.html)) |
| Music generation prompt | 1 to 1,200 characters | Agent guide, "Music generation" ([guide index](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/guide.html)) |
| Trailer uploads | 20 completed uploads a day; canceled or failed uploads do not count. Alpha: 20 per account in a rolling 24 hours, and expired uploads do not count either. Before December it was 5 a day ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). | [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037), [Beta, December 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578587222721175732), [Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915); [Trailers and gameplay videos](trailers-and-videos.md#who-can-upload-one) |
| Who can upload a trailer | Account at least 48 hours old and 500 total world plays (1,000 before November 13); on alpha, 250 plays since December 22 | [Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956), [Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936), [Alpha, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-5182bfa56874); [Trailers and gameplay videos](trailers-and-videos.md#who-can-upload-one) |
| One trailer file | MP4, MOV or WebM; at most 262,144,000 bytes (the agent guide says 250 MB); up to five minutes | [Creator API description](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-trailer-uploads), agent guide "Trailer upload and removal", [Alpha, September 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1550271635330695208), [Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803); [Trailers and gameplay videos](trailers-and-videos.md#the-trailer-file) |

## Players and requests

| What | Limit | Source |
| --- | --- | --- |
| A player's action or dialogue | 840 characters | [Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530) |
| Starting traits a player keeps selected | 40 | [Alpha, July 8](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1524561466286670036) |
| Attachments in one Studio chat message | 10 (images, files and music) | [Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218) |
| Assistant mode in a game (alpha) | 60 messages per hour per player | [Alpha, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1564429269382471841) |
| One Creator API request | 64 MiB of JSON; a larger body answers `413 request_too_large` | Agent guide, "Mutation and failure rules" ([guide index](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/guide.html)); our 65 MiB `POST /validate`, 2026-12-08 ([API errors](api-errors.md#request-size-and-format)) |
| Creator API request rate | `RateLimit-Limit: 480` on every branch, in a window of about one minute (observed, not documented); some calls share a separate costly-request limit of unpublished size | [API errors](api-errors.md#rate-limits) |
| `Idempotency-Key` | at most 128 characters on 19 of the 25 operations that need one (the other 6 set no maximum); a protected key stays protected for 24 hours | [API errors](api-errors.md#idempotency-key) |

## Summary

- World size limits come from the July 2026 patch notes, and the validator enforces the same numbers at publish; the item catalog is 350,000 characters since November. Totals count records as JSON, not only their text. All traits together may hold 1,750,000 characters at publish, counted as the JSON of every `Trait` keyed by its id; a draft allows 2,625,000, so measure before you publish.
- Many single records have their own limit too: 4,000 characters for a lore entry's text and for place and faction descriptions, 8,000 for an NPC record and for a story start (whole record), 2,000 for an ability description.
- Trigger limits that bite in practice: 5 conditions and 10,000 characters a record, 1,000 characters for a `story` instruction or query, 98 characters for any other text value (all checked only at publish), 10 effects a turn, and a script budget of about 500 ms shared per phase (450 ms of script time passed and 600 ms did not in our test).
- Trailers: 20 completed uploads a day, 500 world plays (250 on alpha since December 22) and a 48-hour-old account to qualify, MP4, MOV or WebM up to 262,144,000 bytes (250 MiB); the five-minute limit is stated only in the alpha notes. See [Trailers and gameplay videos](trailers-and-videos.md).
- Most text limits we measured with the validator allow 1.5 times as much in a draft, so a draft can save text that will not publish. Write to the publish limits. `aiInstructions` text is counted as JSON; see [AI task instructions](ai-instructions.md).
- Image links do not count against character limits. Images are at most 5 MiB and at least 600 × 600 pixels.
- The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) warns on the trigger and trait limits it can see in a file.

**Read more:** [AI task instructions](ai-instructions.md), [Game modes](game-modes.md), [Items](items.md), [API errors](api-errors.md), [Trigger scripts](trigger-scripts.md), [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html), [Images and uploads](images-uploads.md), [Troubleshooting](troubleshooting.md).
