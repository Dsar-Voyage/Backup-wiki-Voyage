---
title: "Limits"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Voyage patch notes, Jun-Dec 2026 (linked per row)"
  - "Official agent guide and Creator API description, Dec 2026"
  - "Validator responses and live testing, Oct-Dec 2026"
  - "Our own POST /validate runs on the starter world, prod, beta and alpha, 2026-12-08: a trigger with 6 conditions and a trigger of 10,550 characters both pass the draft stage and fail the publish stage (game-state.limit.trigger-condition-count, game-state.limit.trigger-size)"
  - "Test-save edit, Nov 2026: triggers past 10,000 characters were accepted by the save, then script writeback in play discarded that phase's trigger changes"
  - "Live play logs, Oct 2026: on busy turns, scripts placed late in a phase were skipped while earlier ones ran (the 500 ms figure itself is reported, not measured)"
  - "Official agent guide for each branch, sections Direct music upload flow, Music generation, Trailer upload and removal, Mutation and failure rules, fetched 2026-12-08"
  - "POST /validate length probes on the starter world, draft and publish, prod, beta and alpha, 2026-12-08, as recorded in the linked articles: item name and text (Items), GameMode fields and total (Game modes), aiInstructions sections and task totals, narratorStyle, worldBackground and questGenerationGuidance (AI task instructions), success tiers (Skill checks), ability tiers (Progression)"
  - "Response headers on Creator API requests, 2026-12-08: RateLimit-Limit 480 on every branch; Idempotency-Key rules from the official contract and guide (API errors)"
summary: "Every known Voyage limit in one place: world size, records, text fields, triggers, images, music and uploads, each with its source."
---
Every known limit on a Voyage world, with where it comes from. A limit from the patch notes links to the post that announced it, on the branch it was posted for; a limit from the official sources links to the page that states it. A dated post shows when a limit was announced, not that it is still the same today. If a number here no longer matches what you see, use the "Something wrong?" link.

## World size

The world limits were raised in one change, posted for alpha on [July 20](../alpha/changelog.html#r-1528882874890059877) and for beta on [July 22](../beta/changelog.html#r-1529565968207052941). The item catalog was raised again in November.

| What | Limit | Source |
| --- | --- | --- |
| Whole world configuration | 12,500,000 characters | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| World Lore | 1,000,000 characters | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| NPCs | 2,000,000 characters | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Locations | 2,000,000 characters | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Items (the item catalog) | 350,000 characters | [Prod, November 9](../prod/changelog.html#r-1569428410202067084) |
| Traits | 1,750,000 JSON characters | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Abilities | 1,500 entries | [Beta, July 22](../beta/changelog.html#r-1529565968207052941); see [Abilities](progression.md#abilities) |
| Semantic triggers | 500 entries | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Mechanical triggers | 4,000 entries | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Skill definitions | 250 when published, 375 in a draft | [Prod, October 5](../prod/changelog.html#r-1556717366841450626); see [Skill records](../engine/skill-checks.md#skill-records) |
| Story starts | 101 per world | [Prod, August 25](../prod/changelog.html#r-1541961897086160986) |
| Item tiers | 1 to 10, and at least one is required | [Item tiers](item-tiers.md) |
| Success tiers (`successLevelSettings`) | 2 to 20 tiers | [Alpha, September 29](../alpha/changelog.html#r-1554678793690550272); our validator test, 2026-12-08 ([Skill checks](../engine/skill-checks.md#tier-errors)) |
| Ability tiers (`combatSettings.abilityTiers`) | 1 to 10 tiers; each name unique and at most 120 characters | Our validator test, 2026-12-08 ([Progression](progression.md#learned-abilities-and-ability-tiers)) |

Image links do not count against these character limits since [November 17](../prod/changelog.html#r-1572338754666889256).

During play, lore, items, factions, NPC types, NPCs, realms, regions, locations, areas and abilities can grow to 1.5 times their authored limits. What you publish still has to fit the normal limits ([Prod, September 9](../prod/changelog.html#r-1547326052966080523)).

## Text fields

| What | Limit | Source |
| --- | --- | --- |
| A story start | 8,000 characters | [Beta, June 18](../beta/changelog.html#r-1517269517967823010) |
| "Write Your Own" opening instructions | 8,000 characters | [Prod, August 24](../prod/changelog.html#r-1541504917217484951) |
| One `aiInstructions` section (default, `custom` or added) | 5,000 characters at publish, 7,500 in a draft; 8,000 (12,000) in `generateNPCIntents`; counted as JSON, so a line break or `"` counts as 2 | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#how-instruction-text-is-shaped-and-measured)) |
| Story AI instructions (`generateStory`, whole task) | 30,000 serialized characters at publish, 45,000 in a draft | [Beta, August 3](../beta/changelog.html#r-1533961676813242461); [AI task instructions](ai-instructions.md#the-17-ai-tasks) |
| NPC Details (`generateNPCDetails`, whole task) | 26,000 serialized characters at publish, 39,000 in a draft | [Prod, August 20](../prod/changelog.html#r-1540103255705522328); [AI task instructions](ai-instructions.md#the-17-ai-tasks) |
| Other `aiInstructions` task totals | `generateNPCIntents` 40,000, `generateNPCUpdates` 24,000, every other task 20,000 at publish; 1.5 times that in a draft; section names count | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#the-17-ai-tasks)) |
| `narratorStyle` | 2,000 characters at publish, 3,000 in a draft | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#narratorstyle)) |
| `storySettings.worldBackground` and `questGenerationGuidance` | 5,000 characters each at publish, 7,500 in a draft | Our validator test, 2026-12-08 ([AI task instructions](ai-instructions.md#storysettings)) |
| Game mode `name` / `description` | 120 / 500 characters at publish, 180 / 750 in a draft | Our validator test, 2026-12-08 ([Game modes](../guides/game-modes.md#game-modes)) |
| Game mode `instructions` and `npcIntentInstructions` | 5,000 characters each at publish, 7,500 in a draft | [Prod, August 12](../prod/changelog.html#r-1537166299162091530) (`npcIntentInstructions`); our validator test, 2026-12-08 ([Game modes](../guides/game-modes.md#game-modes)) |
| Game mode `askTheNarratorPrompt` | 1,000 characters at publish, 1,500 in a draft | Our validator test, 2026-12-08 ([Game modes](../guides/game-modes.md#game-modes)) |
| All game modes together | 100,000 characters at publish, 150,000 in a draft; the count includes more than your text | [Beta, June 5](../beta/changelog.html#r-1512601707299733554); our validator test, 2026-12-08 ([Game modes](../guides/game-modes.md#game-modes)) |
| Item `name` | 120 characters at publish, 180 in a draft | Our validator test, 2026-12-08 ([Items](../guides/items.md#required-fields)) |
| Item description, and item Media Content (such as a book's text) | 4,000 characters each, checked only at publish | [Prod, November 9](../prod/changelog.html#r-1569428410202067084); [Items](../guides/items.md#required-fields) |
| Trait description plus narrative effects | 6,000 characters (validator) | [Narrator reliability](../engine/narrator-reliability.md) |
| Trait narrative effects the narrator reads | the first 1,000 characters, as reported by the Voyage team | [Narrator reliability](../engine/narrator-reliability.md) |
| Name-filter mods | up to 150,000 characters pass validation | [Beta, June 18](../beta/changelog.html#r-1517269517967823010); see [Mods and remixes](../guides/mods-and-remixes.md#what-a-mod-can-change) |
| Private Studio world notes | 50,000 characters | [Alpha, October 6](../alpha/changelog.html#r-1557166499213348975) |
| Private creation notes (`creationNotes`, the Studio scratch pad) | 2,000 characters | [Prod, September 14](../prod/changelog.html#r-1549167909933293568), [Alpha, September 3](../alpha/changelog.html#r-1545220185500418202) |
| World card description (new or edited) | 260 characters | [Alpha, November 9](../alpha/changelog.html#r-1569502069923119328) |
| World tags when creating a world | 10 tags, 25 characters each | [Creator API description](../prod/api.html#endpoint-post-worlds) |

## Triggers and scripts

| What | Limit | Source |
| --- | --- | --- |
| Conditions per trigger | 5, checked only at publish (`game-state.limit.trigger-condition-count`) | Our validator test, 2026-12-08; [Trigger recipes](../guides/trigger-recipes.md#2-let-the-script-decide-and-push-the-effects) |
| Effects applied per trigger in a turn, including ones the script pushes | 10 | [Trigger scripts](../engine/trigger-scripts.md#effect-cap-per-trigger) |
| One trigger record | 10,000 characters, checked only at publish (`game-state.limit.trigger-size`) | Our validator test, 2026-12-08; [Troubleshooting](../guides/troubleshooting.md#a-trigger-passes-draft-validation-but-publishing-fails) |
| Script time | 500 ms per phase per tick, shared by all scripts in that phase (reported, not measured) | [Trigger scripts](../engine/trigger-scripts.md#time-budgets-errors-and-skipped-scripts) |
| `npc-portrait` image link in a trigger effect | 512 characters | [Alpha, September 15](../alpha/changelog.html#r-1549575096572842184) |

On all three branches, a trigger with six conditions and a trigger of 10,550 characters both passed `POST /validate` at the draft stage and failed at the publish stage. The draft stage does not catch either limit. In one test save where triggers had been pushed past 10,000 characters, the save was accepted, but in play Voyage discarded that phase's trigger changes when a script wrote back. Keep every trigger under the limit even in drafts you only play-test.

We have not measured the 500 ms script budget ourselves. We have seen its effect: on busy turns, scripts placed late in a phase were skipped while earlier ones ran.

Scripts are also killed when too many objects are loaded at once; that limit is a count of objects, not a number of characters. See [Script kills and the object budget](../engine/script-kills.md).

## Images, music and trailers

| What | Limit | Source |
| --- | --- | --- |
| One image file | 5 MiB; PNG, JPEG or WebP | [Image sizes](../images.html) |
| Image size | at least 600 × 600 pixels (world covers: any size); no maximum | [Image sizes](../images.html) |
| Moderated image uploads | 2,000 per day | [Prod, August 25](../prod/changelog.html#r-1541961897086160986) |
| New accounts | 100 Studio uploads a day for the first 48 hours | [Alpha, November 30](../alpha/changelog.html#r-1577004416328933538) |
| One music file | 25 MiB; MP3, WAV, OGG or M4A | [Alpha, September 15](../alpha/changelog.html#r-1549575096572842184) |
| Music uploads | 200 a day, counting failed or abandoned ones; account at least 48 hours old | Agent guide, "Direct music upload flow" ([guide index](../prod/guide.html)) |
| Music generation prompt | 1 to 1,200 characters | Agent guide, "Music generation" ([guide index](../prod/guide.html)) |
| Trailer uploads | 20 completed uploads a day; canceled or failed uploads do not count. Alpha: 20 per account in a rolling 24 hours, and expired uploads do not count either. Before December it was 5 a day ([Prod, October 19](../prod/changelog.html#r-1561835820418338956)). | [Prod, December 5](../prod/changelog.html#r-1578863514242646037), [Beta, December 4](../beta/changelog.html#r-1578587222721175732), [Alpha, December 3](../alpha/changelog.html#r-1578212404767227915); [Trailers and gameplay videos](../guides/trailers-and-videos.md#who-can-upload-one) |
| Who can upload a trailer | Account at least 48 hours old and 500 total world plays (1,000 before November 13) | [Prod, October 19](../prod/changelog.html#r-1561835820418338956), [Prod, November 13](../prod/changelog.html#r-1570977160317898936); [Trailers and gameplay videos](../guides/trailers-and-videos.md#who-can-upload-one) |
| One trailer file | MP4, MOV or WebM; at most 262,144,000 bytes (the agent guide says 250 MB); up to five minutes | [Creator API description](../prod/api.html#endpoint-post-worlds-shortid-trailer-uploads), agent guide "Trailer upload and removal", [Alpha, September 17](../alpha/changelog.html#r-1550271635330695208), [Alpha, October 14](../alpha/changelog.html#r-1560070156540190803); [Trailers and gameplay videos](../guides/trailers-and-videos.md#the-trailer-file) |

## Players and requests

| What | Limit | Source |
| --- | --- | --- |
| A player's action or dialogue | 840 characters | [Prod, August 12](../prod/changelog.html#r-1537166299162091530) |
| Starting traits a player keeps selected | 40 | [Alpha, July 8](../alpha/changelog.html#r-1524561466286670036) |
| Attachments in one Studio chat message | 10 (images, files and music) | [Prod, October 12](../prod/changelog.html#r-1559238294921945218) |
| Assistant mode in a game (alpha) | 60 messages per hour per player | [Alpha, October 26](../alpha/changelog.html#r-1564429269382471841) |
| One Creator API request | 64 MiB of JSON | Agent guide, "Mutation and failure rules" ([guide index](../prod/guide.html)) |
| Creator API request rate | `RateLimit-Limit: 480` on every branch, in a window of about one minute (observed, not documented); some calls share a separate costly-request limit of unpublished size | [API errors](api-errors.md#rate-limits) |
| `Idempotency-Key` | at most 128 characters on 19 of the 25 operations that need one (the other 6 set no maximum); a protected key stays protected for 24 hours | [API errors](api-errors.md#idempotency-key) |

## Summary

- World size limits come from the July 2026 patch notes; the item catalog is 350,000 characters since November.
- Trigger limits that bite in practice: 5 conditions and 10,000 characters a record (both checked only at publish), 10 effects a turn, and a reported 500 ms script budget shared per phase.
- Trailers: 20 completed uploads a day, 500 world plays and a 48-hour-old account to qualify, MP4, MOV or WebM up to 262,144,000 bytes (250 MiB); the five-minute limit is stated only in the alpha notes. See [Trailers and gameplay videos](../guides/trailers-and-videos.md).
- Most text limits we measured with the validator allow 1.5 times as much in a draft, so a draft can save text that will not publish. Write to the publish limits. `aiInstructions` text is counted as JSON; see [AI task instructions](ai-instructions.md).
- Image links do not count against character limits. Images are at most 5 MiB and at least 600 × 600 pixels.
- The [World checker](../checker.html) warns on the trigger and trait limits it can see in a file.

**Read more:** [AI task instructions](ai-instructions.md), [Game modes](../guides/game-modes.md), [Items](../guides/items.md), [API errors](api-errors.md), [Trigger scripts](../engine/trigger-scripts.md), [Script kills and the object budget](../engine/script-kills.md), [Images and uploads](../engine/images-uploads.md), [Troubleshooting](../guides/troubleshooting.md).
