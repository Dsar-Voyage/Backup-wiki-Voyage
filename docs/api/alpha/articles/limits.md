---
title: "Limits"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Voyage patch notes, Jun-Dec 2026 (linked per row)"
  - "Official agent guide and Creator API description, Dec 2026"
  - "Validator responses and live testing, Oct-Dec 2026"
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
| Abilities | 1,500 entries | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Semantic triggers | 500 entries | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Mechanical triggers | 4,000 entries | [Beta, July 22](../beta/changelog.html#r-1529565968207052941) |
| Skill definitions | 250 when published, 375 in a draft | [Prod, October 5](../prod/changelog.html#r-1556717366841450626) |
| Story starts | 101 per world | [Prod, August 25](../prod/changelog.html#r-1541961897086160986) |
| Item tiers | 1 to 10, and at least one is required | [Item tiers](item-tiers.md) |

Image links do not count against these character limits since [November 17](../prod/changelog.html#r-1572338754666889256).

## Text fields

| What | Limit | Source |
| --- | --- | --- |
| A story start | 8,000 characters | [Beta, June 18](../beta/changelog.html#r-1517269517967823010) |
| "Write Your Own" opening instructions | 8,000 characters | [Prod, August 24](../prod/changelog.html#r-1541504917217484951) |
| Story AI instructions | 30,000 serialized characters | [Beta, August 3](../beta/changelog.html#r-1533961676813242461) |
| `npcIntentInstructions` (Other → Game Modes) | 5,000 characters | [Prod, August 12](../prod/changelog.html#r-1537166299162091530) |
| NPC Details | 26,000 serialized characters | [Prod, August 20](../prod/changelog.html#r-1540103255705522328) |
| Item description, and item Media Content (such as a book's text) | 4,000 characters each | [Prod, November 9](../prod/changelog.html#r-1569428410202067084) |
| Trait description plus narrative effects | 6,000 characters (validator) | [Narrator reliability](../engine/narrator-reliability.md) |
| Trait narrative effects the narrator reads | the first 1,000 characters, as reported by the Voyage team | [Narrator reliability](../engine/narrator-reliability.md) |
| Name-filter mods | up to 150,000 characters pass validation | [Beta, June 18](../beta/changelog.html#r-1517269517967823010) |
| Private Studio world notes | 50,000 characters | [Alpha, October 6](../alpha/changelog.html#r-1557166499213348975) |
| World card description (new or edited) | 260 characters | [Alpha, November 9](../alpha/changelog.html#r-1569502069923119328) |
| World tags when creating a world | 10 tags, 25 characters each | [Creator API description](../prod/api.html) |

## Triggers and scripts

| What | Limit | Source |
| --- | --- | --- |
| Conditions per trigger | 5 | [Trigger recipes](../guides/trigger-recipes.md#2-let-the-script-decide-and-push-the-effects) |
| Effects applied per trigger in a turn, including ones the script pushes | 10 | [Trigger scripts](../engine/trigger-scripts.md#effect-cap-per-trigger) |
| One trigger record | 10,000 characters, checked only at publish | [Troubleshooting](../guides/troubleshooting.md#a-trigger-passes-draft-validation-but-publishing-fails) |
| Script time | 500 ms per phase per tick, shared by all scripts in that phase | [Trigger scripts](../engine/trigger-scripts.md#time-budgets-errors-and-skipped-scripts) |
| `npc-portrait` image link in a trigger effect | 512 characters | [Alpha, September 15](../alpha/changelog.html#r-1549575096572842184) |

Scripts are also killed when too many objects are loaded at once; that limit is a count of objects, not a number of characters. See [Script kills and the object budget](../engine/script-kills.md).

## Images, music and trailers

| What | Limit | Source |
| --- | --- | --- |
| One image file | 5 MiB; PNG, JPEG or WebP | [Image sizes](../images.html) |
| Image size | at least 600 × 600 pixels (world covers: any size); no maximum | [Image sizes](../images.html) |
| Moderated image uploads | 2,000 per day | [Prod, August 25](../prod/changelog.html#r-1541961897086160986) |
| New accounts | 100 Studio uploads a day for the first 48 hours | [Alpha, November 30](../alpha/changelog.html#r-1577004416328933538) |
| One music file | 25 MiB; MP3, WAV, OGG or M4A | [Alpha, September 15](../alpha/changelog.html#r-1549575096572842184) |
| Music uploads | 200 a day, counting failed or abandoned ones; account at least 48 hours old | [Official agent guide](../prod/guide.html) |
| Music generation prompt | 1 to 1,200 characters | [Official agent guide](../prod/guide.html) |
| Trailer uploads | 5 a day ([Prod, October 19](../prod/changelog.html#r-1561835820418338956)); 20 per account in a rolling 24 hours on alpha | [Alpha, December 3](../alpha/changelog.html#r-1578212404767227915) |
| One trailer file | 262,144,000 bytes (250 MiB) | [Creator API description](../prod/api.html) |

## Players and requests

| What | Limit | Source |
| --- | --- | --- |
| A player's action or dialogue | 840 characters | [Prod, August 12](../prod/changelog.html#r-1537166299162091530) |
| Starting traits a player keeps selected | 40 | [Alpha, July 8](../alpha/changelog.html#r-1524561466286670036) |
| One Creator API request | 64 MiB of JSON | [Official agent guide](../prod/guide.html) |

## Summary

- World size limits come from the July 2026 patch notes; the item catalog is 350,000 characters since November.
- Trigger limits that bite in practice: 5 conditions, 10 effects a turn, 10,000 characters a record (checked at publish), and a 500 ms script budget shared per phase.
- Image links do not count against character limits. Images are at most 5 MiB and at least 600 × 600 pixels.
- The [World checker](../checker.html) warns on the trigger and trait limits it can see in a file.
