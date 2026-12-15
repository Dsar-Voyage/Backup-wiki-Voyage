---
title: "Limits"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "Voyage patch notes, Jun-Dec 2026 (linked per row)"
  - "Official agent guide and Creator API description, Dec 2026"
  - "Validator responses and live testing, Oct-Dec 2026"
  - "Our own POST /validate runs on the starter world, prod, beta and alpha, 2026-12-08: a trigger with 6 conditions and a trigger of 10,550 characters both pass the draft stage and fail the publish stage (game-state.limit.trigger-condition-count, game-state.limit.trigger-size)"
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
| Traits | 1,750,000 JSON characters (2,625,000) | `game-state.limit.traits` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Abilities | 1,500 entries (2,250) | `game-state.limit.ability-count` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test; see [Abilities](progression.md#abilities) |
| Semantic triggers | 500 entries (not checked; 1,510 passed) | `game-state.limit.semantic-trigger-count` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Mechanical triggers | 4,000 entries (not checked; 7,000 passed) | `game-state.limit.mechanical-trigger-count` | [Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941); our validator test |
| Skill definitions | 250 (375) | `game-state.limit.skill-count` | [Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626); our validator test; see [Skill records](skill-checks.md#skill-records) |
| Story starts | 101 per world (152) | `game-state.limit.story-start-count` | [Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986); our validator test |
| Item tiers | 1 to 10, and at least one is required | `item-tier` | [Item tiers](item-tiers.md) |
| Success tiers (`successLevelSettings`) | 2 to 20 tiers | `success-level-settings` | [Alpha, September 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1554678793690550272); our validator test, 2026-12-08 ([Skill checks](skill-checks.md#tier-errors)) |
| Ability tiers (`combatSettings.abilityTiers`) | 1 to 10 tiers; each name unique and at most 120 characters | `ability-tier-settings` | Our validator test, 2026-12-08 ([Progression](progression.md#learned-abilities-and-ability-tiers)) |

The character totals count each record as JSON, so ids, field names and short fields count along with the text. For traits our count matched the compact JSON of the Trait components exactly; for NPCs, items, lore and locations it came within half a percent of it. In our probe, triggers with a [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story) condition counted as semantic and triggers with only a [`game-tick`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-game-tick) condition counted as mechanical. Triggers have no character total of their own: 1,300 triggers of about 9,800 characters each raised only the whole-world error.

Image links do not count against these character limits since [November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256).

Since 2.67 a lore entry's text sits in `Description.text` (and on alpha an NPC type's description too), and the limits did not move: on December 15, 2026, 4,001 characters of lore `Description.text` failed at publish on prod and alpha with `game-state.limit.world-lore-text`, and 8,001 characters of an NPC type's `Description.text` failed on alpha with `game-state.limit.npc-type-description`; 4,000 and 8,000 passed.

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
| One trigger record | 10,000 characters, checked only at publish (`game-state.limit.trigger-size`) | Our validator test, 2026-12-08; [Troubleshooting](troubleshooting.md#a-trigger-passes-draft-validation-but-publishing-fails) |
| A [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-story) effect's `instruction` and a [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story) condition's `query` | 1,000 characters each, checked only at publish; a line break counts as 1 (`game-state.limit.trigger-item-text`) | Our validator test, 2026-12-08: 1,000 passed and 1,001 failed; drafts accepted 1,600 and 3,000 |
| A [`write-string`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-write-string) effect's `value` | 100 characters counted as a JSON string, quotes included, so 98 characters of text; checked only at publish (`game-state.limit.trigger-item-value`) | Our validator test, 2026-12-08: 98 passed, 99 failed, 200 passed in a draft |
| Script time | 500 ms per phase per tick, shared by all scripts in that phase (our test: 450 ms of script time ran, the next script timed out before 600 ms) | [Trigger scripts](trigger-scripts.md#time-budgets-errors-and-skipped-scripts) |
| [`npc-portrait`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-npc-portrait) image link in a trigger effect | 512 characters counted as a JSON string, quotes included, so 510 characters of link; checked only at publish (`game-state.limit.trigger-item-value`) | [Alpha, September 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1549575096572842184); our validator test, 2026-12-08: 510 passed, 511 failed, 800 passed in a draft |

On all three branches, a trigger with six conditions and a trigger of 10,550 characters both passed `POST /validate` at the draft stage and failed at the publish stage. The draft stage does not catch either limit. In one test save where triggers had been pushed past 10,000 characters, the save was accepted, but in play Voyage discarded that phase's trigger changes when a script wrote back. Keep every trigger under the limit even in drafts you only play-test.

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
| Who can upload a trailer | Account at least 48 hours old and 500 total world plays (1,000 before November 13) | [Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956), [Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936); [Trailers and gameplay videos](trailers-and-videos.md#who-can-upload-one) |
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

- World size limits come from the July 2026 patch notes, and the validator enforces the same numbers at publish; the item catalog is 350,000 characters since November. Totals count records as JSON, not only their text.
- Many single records have their own limit too: 4,000 characters for a lore entry's text and for place and faction descriptions, 8,000 for an NPC record and for a story start (whole record), 2,000 for an ability description.
- Trigger limits that bite in practice: 5 conditions and 10,000 characters a record, 1,000 characters for a `story` instruction or query, 98 characters for a `write-string` value (all checked only at publish), 10 effects a turn, and a script budget of about 500 ms shared per phase (450 ms of script time passed and 600 ms did not in our test).
- Trailers: 20 completed uploads a day, 500 world plays and a 48-hour-old account to qualify, MP4, MOV or WebM up to 262,144,000 bytes (250 MiB); the five-minute limit is stated only in the alpha notes. See [Trailers and gameplay videos](trailers-and-videos.md).
- Most text limits we measured with the validator allow 1.5 times as much in a draft, so a draft can save text that will not publish. Write to the publish limits. `aiInstructions` text is counted as JSON; see [AI task instructions](ai-instructions.md).
- Image links do not count against character limits. Images are at most 5 MiB and at least 600 × 600 pixels.
- The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) warns on the trigger and trait limits it can see in a file.

**Read more:** [AI task instructions](ai-instructions.md), [Game modes](game-modes.md), [Items](items.md), [API errors](api-errors.md), [Trigger scripts](trigger-scripts.md), [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html), [Images and uploads](images-uploads.md), [Troubleshooting](troubleshooting.md).
