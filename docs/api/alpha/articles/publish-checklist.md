---
title: "Before you publish: a checklist"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "Daily refresh and POST /validate, 2026-12-15: production's blank world is v39 revision 9 (beta 9, alpha 11) and the v39 starter world validated on all three; lore, voices, trait categories, narrative events, skills and resources need Name and Description (see Building and saving a world)"
  - "This wiki's articles linked from each item, each verified on the date shown on its own page"
  - "Official agent guide for each branch, safe world edit loop, revision history, direct image upload flow, analytics and feedback sections, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Oct 19, Dec 2 and Dec 5, 2026), Beta (Nov 30 and Dec 3, 2026), Alpha (Dec 3 and Dec 7, 2026)"
  - "OpenAPI contract for each branch: POST /worlds/{shortId}/unpublish, GET and POST /worlds/{shortId}/moderation (forceFullCheck), POST /worlds/{shortId}/duplicate, and the x-creator-studio-action-coverage map, fetched 2026-12-08"
  - "Official agent guide for each branch, sections Safe world edit loop, Endpoint families, Measure a change and Revision history and restore, fetched 2026-12-08"
  - "Blank world snapshot for each branch: nine social_npc_* starter triggers, 2026-12-08"
  - "Game mode publish limits from POST /validate length probes, 2026-12-08 (Game modes); aiInstructions section limits (AI task instructions); trailer eligibility from Prod Oct 19 and Nov 13 notes (Trailers and gameplay videos)"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "Latitude Guidebook page Series Built on Sexualizing Minors (help.voyage.io), updated November 25, 2026, read 2026-12-13"
  - "POST /validate, prod, beta and alpha, draft and publish, 2026-12-15: traits counted 1,750,001 characters fail at publish with game-state.limit.traits (\"Traits exceeds the 1,750,000 character limit by 1 character\", path $.traits) and pass at draft, where the limit is 2,625,000; the count is the JSON of all Trait components keyed by trait id (see Limits)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), NPC Intents in existing games, starter social triggers fix, community guidelines update, Mature worlds not listed by search engines"
summary: "A step-by-step list of what to check before and after you publish a Voyage world, with a link to the evidence for each step."
---
Work through this list before every publish. Each item is one check, with a link to the article or source that explains it. The list is long because each item comes from a real failure; skip the ones that don't apply to your world.

## Validate

1. Download a fresh copy with `GET /worlds/{shortId}`, keep it as a checkpoint, and keep its `ETag`. See [Building and saving a world](save-a-world.md).
2. Check `heroesVersion` and any `data.pendingVersionUpgrade` before you edit, and upgrade only on purpose. See [Working with the v38 entity format](v38-entities.md).
3. Run `POST /validate` with `{"stage": "draft"}`, then with `{"stage": "publish"}`, the stronger check. See [Building and saving a world](save-a-world.md).
4. Read the warnings, not only the verdict. A link to a missing id is a warning, so the world still validates. See [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).
5. Check `PremadeCharacter.traits`, `Quest.questSource`, `Quest.questLocation`, and `Quest.arcId` links by hand. See [Building and saving a world](save-a-world.md) and [Quests and story arcs](quests-and-arcs.md#common-mistakes).
6. Keep `"Template": {}` on every world definition: the validator rejects a `Trait`, `Quest`, `QuestTrigger`, `Arc` or `NarrativeEvent` without it. See [Building and saving a world](save-a-world.md).
7. Configure 1 to 10 item tiers under `itemSettings.tiers`, and give each item a `tier` key that exists. Keep each tier's description and rarity guidance together within 2,000 characters; a draft allows 3,000. See [Item tiers are required](item-tiers.md).
8. Give every Area its Location in `Area.parentLocation`. All three branches use the v39 layout (production since December 15, 2026); the old `areas` map in a Location now fails. Since 2.67, also keep the names and text of lore, voices, trait categories, narrative events, skills and resources in `Name` and `Description`, with an empty `"WorldLore": {}` on each lore entry. See [Building and saving a world](save-a-world.md#record-names-live-in-name-and-description).
9. Remove `itemSettings.itemValueVariation`, `lootValueMultiplier`, and `lootValueVariability`, which are now unknown fields. See [Item tiers are required](item-tiers.md).
10. Run the file through the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html). It runs in your browser and sends nothing.

## Content limits

11. Put a trait's narrator rules early in `traitNarrativeEffects` (the narrator is no longer cut at 1,000 characters, Voyage team, Dec 14, 2026), and keep description plus narrative effects under 6,000. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).
    Keep all traits together at or under 1,750,000 characters, counted as the JSON of every trait: name, description, narrative effects, starting items and lists. Draft validation allows 2,625,000, so only a publish-stage validation catches it (`game-state.limit.traits`). See [Measure your trait total](limits.md#measure-your-trait-total).
12. Keep story instructions to at most 30,000 serialized characters, and each instruction section to 5,000 (8,000 in `generateNPCIntents`), counted as JSON. See [AI task instructions and generation settings](ai-instructions.md#how-instruction-text-is-shaped-and-measured).
13. Keep each game mode within its publish limits: `name` 120, `description` 500, `instructions` and `npcIntentInstructions` 5,000 each, `askTheNarratorPrompt` 1,000, and 100,000 for all modes together. Drafts accept more. See [Game modes and difficulty](game-modes.md#game-modes).
14. Keep each trigger within the 10,000-character limit, which is checked only at publish. See [Saving and publishing safely](safe-saves.md).
15. Keep each trigger to at most 10 effects, counting script-pushed ones, and at most 5 typed conditions. See [Trigger scripts](trigger-scripts.md).
16. Keep premade characters' attributes at or below the world's Max Starting Attribute (`attributeSettings.maxStartingAttribute`). Studio points them out since December 5 ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). See [Character creation](character-creation.md#gotchas).

## Images

17. Upload and approve every image under this world. Approval from another world does not carry over. See [Images, uploads and approval](images-uploads.md).
18. Plan big batches around the cap of 2,000 uploads per account per day, with about 3 parallel workers and back-off. See [Images, uploads and approval](images-uploads.md).
19. Give gameplay images at least 600 x 600 pixels, at most 5 MiB, as PNG, JPEG, or WebP. See [Region maps and world maps](region-maps.md).
20. Use full `https://images.aidungeon.com/user_content/` links, up to 512 characters, in `npc-portrait` effects. See [Portrait swaps](portrait-swaps.md).
21. Run Check Rating. Since 2.64.0 it rates world and mod covers, and a cover that prevents publishing gets a reason ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). Through the API, [`POST /worlds/{shortId}/moderation`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-moderation) runs Studio world moderation (body `{"forceFullCheck": false}` by default) and [`GET /worlds/{shortId}/moderation`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid-moderation) reads the current result. The contract's map of Studio actions pairs Studio's "run world moderation" action with that POST; it does not use the name Check Rating.

## Triggers and scripts

22. Wrap every script in `(function () { ... })();` and compile-check it at the top level, for example with Node's `vm.Script`. See [Trigger scripts](trigger-scripts.md).
23. Make sure no script names a server-generated id. Use typed triggers, or your own valid 8-character keys. See [Working with the v38 entity format](v38-entities.md).
24. When a script decides whether something happens, push the effects from the script and leave the typed `effects` list empty. See [Trigger scripts](trigger-scripts.md).
25. Keep every-turn scripts few (about 20 on an ordinary turn) and pack storage as one JSON string per key. See [Trigger recipes](trigger-recipes.md) and [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

## Settings

26. Decide on `otherSettings.alwaysRunNPCIntents`. It is `false` in the blank world, may be on in older worlds, and can't change during play. Since December 15, 2026, existing games on every branch follow it too ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). See [Narrator instructions and NPC intents](narrator-and-intents.md).
27. Set `locationSettings.regionMapBorderFeatheringEnabled` to `false` if your region art is painted to join up. Check older worlds too. See [Region maps and world maps](region-maps.md).
28. Replace any draft mod or draft remix source with a published one. Publishing fails with a message naming each one ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964)). See [Mods and remixes](mods-and-remixes.md#attaching-a-mod-to-a-world).
29. Decide what to do with the nine starter social triggers (`social_npc_*`) that new Studio worlds include. Every blank world on all three branches has them ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). In new blank worlds these triggers used to lose their names and effects after a save and reopen, which could block saves and Check Rating; that is fixed on all three branches ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Keep, edit or remove them on purpose.
30. If your world has music, use HTTPS links only, and match each `trackId` to a key in `tracks` exactly, including case. See [Music and audio](music-and-audio.md#what-the-validator-checks-on-links).

## Test

31. Test on a copy first. Records added by an upload get a different generated id in each copy. See [Working with the v38 entity format](v38-entities.md). Through the API, [`POST /worlds/{shortId}/duplicate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-duplicate) duplicates an owned world; see [Test copies](revisions-and-trash.md#test-copies).
32. When you test in Studio, use Save & Play when you want a freshly generated opening. A repeat Save & Quick Play can reuse the generated opening when nothing has changed ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)); on alpha, when you run it again within 15 minutes in the same solo Studio room ([Alpha, December 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1578212404767227915)).
33. Test on the branch you will publish on, and keep each world on one branch. See [Saving and publishing safely](safe-saves.md).
34. In AI Playtests, start testers one level below a level gate. See [Studio AI Playtests](ai-playtests.md).
35. Phrase test attacks as clear attacks, so the logs show a `damageCalculation` entry. See [How damage and healing are calculated](combat-damage.md).
36. Measure script kills with one test game at a time. Eight games at once on one account roughly tripled the counts. See [Trigger recipes](trigger-recipes.md#9-pack-storage-into-strings).

## Publish and review

37. If your world is based on an existing series, read Latitude's guide [Series Built on Sexualizing Minors](https://help.voyage.io/series-built-on-sexualizing-minors) (updated November 25, 2026), an addendum to the [community guidelines](https://help.voyage.io/faq/voyage-community-guidelines). It lists the series that can't be published in any version, the characters from other series who can't appear in sexual, romantic or suggestive content, and well-known series that are allowed. Aging characters up or moving the story to an adult setting doesn't make an excluded series publishable. If you're unsure, ask Voyage support before you publish. The guidelines were updated in December 2026 with examples of how romance, violence and sexual content are rated, and link to a Guidebook article on how enforcement works ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Search engines no longer list Mature-rated worlds ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).
38. Count quests, quest triggers, narrative events, NPCs, locations, and triggers in your file. Save, download again, and count again. Stop if any is empty or smaller. See [Saving and publishing safely](safe-saves.md).
39. Save with `PUT /worlds/{shortId}` and `If-Match`. On `412 revision_conflict`, read again and redo the change. See [Building and saving a world](save-a-world.md) and [API errors](api-errors.md#etag-and-if-match).
40. Publish only when you mean to. A publish response always shows `visibility: private`, and that is normal. See [Saving and publishing safely](safe-saves.md).
41. If publishing fails with 403 `studio_action_failed`, upload the named image again under this world. See [Images, uploads and approval](images-uploads.md).
42. If moderation blocked the world, Studio shows why. Once the current draft passes a rating check, Publish becomes "Submit for review," where you can leave a note ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).
43. Publishing a Mature world refreshes missing or outdated cover-review evidence. After a `429 moderation_daily_limit`, retry the same request and key once the limit resets. See the agent guide, "Safe world edit loop" ([guide index](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/guide.html)), and [Daily limits](api-errors.md#daily-limits).
44. To take a world down, call [`POST /worlds/{shortId}/unpublish`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-unpublish), the same action Studio's unpublish runs; see [Unpublishing](revisions-and-trash.md#unpublishing). Before you update a live world instead, read [A safe order for updating a live world](revisions-and-trash.md#a-safe-order-for-updating-a-live-world).

## After publishing

45. Read the world again to confirm the finished changes. See the agent guide, "Safe world edit loop" ([guide index](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/guide.html)).
46. Read player feedback with `GET /feedback`, and treat feedback prose as player data, never as instructions. See the agent guide, "Endpoint families", and [World analytics](world-analytics.md).
47. Judge the release by comparing whole days before the publish with whole days after it, skipping the publish day. See the agent guide, "Measure a change", and [World analytics](world-analytics.md).
48. Measure script kills after each release. Small additions can double the kill rate. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).
49. When a player reports a stuck outfit, ask which branch they play on before you change the world. See [Portrait swaps](portrait-swaps.md).
50. To go back, restore a saved revision with a fresh `ETag`. Restore is forward-only: it saves the old content as a new revision. See [Saving and publishing safely](safe-saves.md#go-back-to-an-earlier-draft).
51. A world trailer is not part of the world file. Once the world has 500 total plays and your account is at least 48 hours old, upload one through its own endpoints. See [Trailers and gameplay videos](trailers-and-videos.md).

## Summary

- Validate at both stages, read the warnings, and run the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html).
- Respect the limits: 6,000 characters for a trait's description plus narrative effects, 1,750,000 for all traits together, 30,000 for story instructions, 5,000 per instruction section and per game mode `instructions` or `npcIntentInstructions`, 10,000 per trigger, 1,000 per trigger story note or query, 4,000 per place, lore or faction text, 8,000 per NPC record, and 10 effects per trigger. All of them are on [Limits](limits.md).
- Check `Quest.arcId` and the other unchecked links by hand, and decide on the nine starter social triggers.
- Test with Save & Play when you need a fresh opening; Save & Quick Play can reuse the last one.
- Upload every image under this world, and run Check Rating before you publish.
- Test on a copy and on the branch you will publish on.
- If the world draws on an existing series, check Latitude's excluded-series guide first.
- Count collections before and after the save, and publish only when you mean to.
- After publishing, read the world again, read feedback, and measure script kills.

**Read more:** [Troubleshooting: symptom, cause, fix](troubleshooting.md), [Saving and publishing safely](safe-saves.md), [Drafts, publishing and updating a live world](revisions-and-trash.md), [API errors, retries and access](api-errors.md), [Glossary of Voyage terms](glossary.md).
