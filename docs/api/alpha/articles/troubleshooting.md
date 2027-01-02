---
title: "Troubleshooting: symptom, cause, fix"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "This wiki's articles linked from each entry, each verified on the date shown on its own page"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), State Editor reorganized like Studio"
  - "Official agent guide for each branch, world edit loop, older worlds and mutation rules sections, fetched 2026-12-08"
  - "Validator message notes on this wiki's Validator messages page, built from the validator probes, 2026-12-08"
  - "Validator codes quoted in the Validator errors and warnings section come from the POST /validate runs recorded in each linked article, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Nov 19, Dec 5), Beta (Dec 4), Alpha (Nov 16)"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed"
  - "POST /validate, prod, beta and alpha, draft and publish, 2026-12-15: traits counted 1,750,001 characters fail at publish with game-state.limit.traits (\"Traits exceeds the 1,750,000 character limit by 1 character\", path $.traits) and pass at draft, where the limit is 2,625,000; the count is the JSON of all Trait components keyed by trait id (see Limits)"
summary: "Common problems creators hit when building a Voyage world, each with its cause, its fix, and the article that has the evidence."
---
This page is an index. Each entry names a symptom, gives the cause and the fix in a sentence or two, and links to the article that holds the evidence. If your problem is a validator message, start with [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html). To check a world file before you save it, use the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html).

## Saving and validation

### My save validated, but quests and events are gone

**Cause:** Validation passing does not prove a save kept your data. A world built from an older-layout backup validated with warnings only, yet its quests, quest triggers, arcs, and narrative events were stored empty.

**Fix:** Count the main collections in your file before the save, download again after it, and count again. Stop if any collection is empty or smaller. See [Saving and publishing safely](safe-saves.md).

### The save fails with 412 revision_conflict

**Cause:** Your `If-Match` header carries a stale `ETag`. The world changed since you downloaded it.

**Fix:** Read the world again, redo your change on the fresh copy, and retry. Never resend an old full document blindly. A `412` can also follow a Studio or platform re-save with no content change. See [Building and saving a world](save-a-world.md) and [API errors, retries and access](api-errors.md#etag-and-if-match).

### Validation says an entity "is not a world record or listed by any owner"

**Cause:** A world definition is missing its `"Template": {}` component, or a record (such as an objective) belongs to one that is.

**Fix:** {{template-rule}} See [Building and saving a world](save-a-world.md).

### Validation fails with "Item tiers must be an object"

**Cause:** Since Voyage 2.54.7, a world must define item tiers under `itemSettings.tiers`. A world rebuilt from an older download lacks the 4 default tiers that existing worlds got.

**Fix:** Configure between 1 and 10 tiers under `itemSettings.tiers`, and set each item's `tier` to one of their keys. See [Item tiers are required](item-tiers.md).

### A trigger passes draft validation, but publishing fails

**Cause:** A trigger or quest trigger has a 10,000-character limit that counts its name ([`game-state.limit.trigger-size`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-limit-trigger-size)) and a 5-condition limit ([`game-state.limit.trigger-condition-count`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-limit-trigger-condition-count)). The validator checks both only at the publish stage, so long packed data or a sixth condition passes the draft check.

**Fix:** Validate with `{"stage": "publish"}` before you publish, and split or shorten any trigger over a limit. See [Limits](limits.md#triggers-and-scripts) and [Saving and publishing safely](safe-saves.md).

### My world won't open or publish on production after I worked on beta or alpha

**Cause:** Saving through alpha or beta can upgrade a draft beyond what production supports, and publishing on production does not downgrade it. The agent guide lists `409 studio_version_mismatch` for a world saved with a different Voyage version; it is not retryable.

**Fix:** Keep each world on one branch, and use production from the start for worlds meant for production players. Never change version fields to get past the check. See [Building and saving a world](save-a-world.md).

### I don't understand a validator message

**Cause:** The validator reports a code and a path. Some codes are errors; others, such as `game-state.invariant.invalid-reference`, are warnings that still let the world validate while a link points nowhere.

**Fix:** Paste the message into [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html) for its meaning and fix, or run the whole file through the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html). Check `PremadeCharacter.traits`, `Quest.questSource`, `Quest.questLocation` and `Quest.arcId` yourself, because the probes recorded no diagnostic for them. See [Building and saving a world](save-a-world.md) and [Quests and story arcs](quests-and-arcs.md#common-mistakes).

## Validator errors and warnings

Each entry below quotes the code the validator returned in our probes. The [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html) page lists more.

### Publishing fails on text that saved fine as a draft

**Cause:** Many text limits allow one and a half times as much in a draft as at publish. Game mode fields fail with `game-state.limit.game-mode-name`, `-description`, `-instructions`, `-npc-intent-instructions` or `-ask-the-narrator-prompt`, and all modes together with `game-state.limit.game-modes`. Items fail with `game-state.limit.item-name`, `item-description` or `item-media-content`.

**Fix:** Write to the publish limits: game mode `name` 120, `description` 500, `instructions` and `npcIntentInstructions` 5,000, `askTheNarratorPrompt` 1,000, all modes 100,000; item `name` 120, description and Media Content 4,000; a trigger `story` instruction or query 1,000, a `write-string` value 98; place, lore and faction texts 4,000; an NPC record 8,000 as JSON. See [Game modes and difficulty](game-modes.md#game-modes), [Items](items.md#required-fields) and [Limits](limits.md#text-fields).

### Publishing fails with "Traits exceeds the 1,750,000 character limit"

**Cause:** All traits together are over 1,750,000 characters (`game-state.limit.traits`). Draft validation checks only 2,625,000, so the world saved and validated as a draft. The validator counts the JSON of every trait (name, description, narrative effects, starting items and lists), so the count is higher than the text alone, and the message's N is the exact overrun.

**Fix:** Shorten narrative effects or descriptions, or remove traits, by at least N characters, then validate with `{"stage": "publish"}`. See [Measure your trait total](limits.md#measure-your-trait-total) and [Designing traits](designing-traits.md#narrative-effects-room-for-real-mechanics).

### An AI instruction section fails at publish though it looks shorter than the limit

**Cause:** Instruction text is counted as JSON: a line break or a `"` counts as 2 characters, and section names count toward the task total. A section over 5,000 characters (8,000 in `generateNPCIntents`) fails with `game-state.limit.ai-instruction`, and a task over its total with `game-state.limit.ai-task-instructions`. `narratorStyle` (2,000), `worldBackground` and `questGenerationGuidance` (5,000 each) have their own codes and count plain characters.

**Fix:** Measure each section as JSON and trim, or move text to another section within the task total. See [AI task instructions and generation settings](ai-instructions.md#how-instruction-text-is-shaped-and-measured).

### Validation fails with invalid-quest-starting-status

**Cause:** A world may start a quest only as `hidden`, `planned`, `available` or `accepted`. Any other `status` fails with `game-state.invariant.invalid-quest-starting-status`.

**Fix:** Start the quest in one of those four, and let triggers or `onCompleteEffects` move it on. See [Quests and story arcs](quests-and-arcs.md#starting-status).

### A quest's initialStatus draws an unknown-field warning

**Cause:** Older JSON used `initialStatus`. The validator now flags it as an unknown field that "may have no effect".

**Fix:** Move the value to `status`. See [Quests and story arcs](quests-and-arcs.md#starting-status).

### A quest's objectives fail validation

**Cause:** `objectives` is a map, `{ "<objectiveId>": true }`. A list such as `["obj00001"]` fails, and an objective that no quest lists fails as "not a world record or listed by any owner".

**Fix:** Use the map form and list every objective in its quest. See [Quests and story arcs](quests-and-arcs.md#objectives).

### A premade character fails with premade-attribute-cap

**Cause:** A premade's attribute is above the world's Max Starting Attribute (`attributeSettings.maxStartingAttribute`). That is the error `game-state.invariant.premade-attribute-cap` at draft and publish on all three branches.

**Fix:** Lower the attribute or raise the cap. See [Character creation](character-creation.md#gotchas).

### A save fails with 400 "Create the entity first"

**Cause:** In a December 2026 test, a full-document save added new traits and a premade that listed them under temporary keys. The server rewrote other references to the new ids, but not the premade's `traits`.

**Fix:** Save the traits first, read back their ids, then add the premade. See [Character creation](character-creation.md#gotchas).

### A music trigger fails with gameplay-music.trigger-track-missing

**Cause:** A `music-track-set` effect names a `trackId` that is not a key in `gameplayMusicSettings.tracks`. Keys match case, and replacing the catalog removes the stock families.

**Fix:** Use an existing family key exactly as written. See [Music and audio](music-and-audio.md#the-music-effects).

### Relationship stages fail with relationship-stage-gap or -overlap

**Cause:** `relationshipStages` must cover every score from -100 to 100 with no gaps, no overlaps and no duplicate names. The codes are `game-state.invariant.relationship-stage-gap`, `-overlap`, `-score-range`, `-score-number`, `-score-order`, `-score-integer`, `-name` and `-duplicate-name`. An empty list fails the coverage rule.

**Fix:** Make each stage start one point above the previous one's `maxScore`, and update triggers that name renamed stages. See [Relationship stages](factions-and-lore.md#relationship-stages).

### An NPC fails with runtime-only-field for relationship

**Cause:** V37 replaced `relationship` with `initialRelationship`. An NPC with `relationship` fails with `runtime-only-field` on all three branches. It often comes from a record copied out of a played save.

**Fix:** Remove `relationship` and set `initialRelationship` (-100 to 100) or leave it out. See [Starting relationship](factions-and-lore.md#starting-relationship).

### A location-image trigger fails with trigger-location-image-area

**Cause:** The effect's `area` is not an area of that `location` (`game-state.invariant.trigger-location-image-area`). An empty or off-site `value` fails with `game-state.invariant.trigger-location-image-url` instead.

**Fix:** Use an area id that belongs to the location, and a full official image link. See [Places](places.md#changing-a-place-s-image).

### A trigger fails with trigger-action-success-level-story

**Cause:** An `action-success-level` condition cannot share a trigger with a `story` or `story-text` condition (`game-state.invariant.trigger-action-success-level-story`).

**Fix:** Put the story check on a separate trigger. See [Trigger phases and same-turn order](trigger-phases.md#the-action-success-level-condition).

### A trigger fails with trigger-npc-selector

**Cause:** An effect uses `satisfyingNPCs` without an `anySceneNPC` or `anyPartyNPC` condition to select the NPCs (`game-state.invariant.trigger-npc-selector`). The same code appears when a selector is on the wrong side: `anySceneNPC` in an effect, `allSceneNPCs` in a condition, or any selector in an `npc-portrait` effect.

**Fix:** Add a condition on `anyPartyNPC` or `anySceneNPC`, or use a selector from the [right group](trigger-recipes.md#which-npc-selector-goes-where). See [Trigger recipe 11](trigger-recipes.md#11-act-only-on-the-npcs-that-matched).

### Success tiers fail with success-level-settings

**Cause:** A broken tier rule: fewer than 2 or more than 20 tiers, a gap or overlap between score bands, a `firstSuccessfulTierId` that names no tier, or a duplicate name.

**Fix:** Read the message, which names the rule. See [Tier errors](skill-checks.md#tier-errors).

## Triggers and scripts

### My script does nothing, and Studio shows no error

**Cause:** Scripts run at the top level of a sandboxed JavaScript isolate. A bare `return` outside a function is a syntax error ("Illegal return statement"), so the script never runs. In one large world, 431 of 436 scripts had this problem.

**Fix:** Wrap every script in `(function () { ... })();` and compile-check it at the top level, for example with Node's `vm.Script`. See [Trigger scripts](trigger-scripts.md).

### A script that names a record I just uploaded does nothing

**Cause:** In v38, a record added under a key that is not a valid id gets a server-generated 8-character id, different in every world. Typed conditions and effects are converted to that id on save; script text is not.

**Fix:** Let the script set a flag, and let a typed trigger add, remove, or check the record. Or add the record under your own valid 8-character key. See [Working with the v38 entity format](v38-entities.md).

### A trigger applied only half its work

**Cause:** When a script throws or is skipped because the phase's 500 ms budget ran out, the trigger's typed effects still apply.

**Fix:** If the script decides whether something happens, push the effects from the script with `effects.push(...)` and leave the typed `effects` list empty. See [Trigger scripts](trigger-scripts.md).

### A trigger with many effects lost the last ones

**Cause:** One trigger applies at most 10 effects in a turn, including effects its script pushes. Extra effects are dropped or slip to a later tick.

**Fix:** Put the most important effect, such as the story note, first. Hand the rest to follower triggers that read them from `storage`. See [Trigger recipes](trigger-recipes.md#3-stay-under-10-effects-per-trigger).

### Scripts get killed mid-turn in my big world

**Cause:** In testing, kills ("Isolate was disposed during execution" in the logs) followed the number of objects loaded into the script isolate, meaning trigger records plus storage arrays and objects, not the size in bytes.

**Fix:** Pack storage into one JSON string per key, fold per-event scripts into gated dispatcher triggers, and keep every-turn scripts few. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

### A follow-up trigger doesn't see the flag I set this turn

**Cause:** A flag written with a typed `write-boolean` is not visible to other triggers' conditions in the same turn.

**Fix:** Gate follow-up triggers on the same conditions as the starter, or let the follow-up act next turn. A flag set by a dispatcher script did chain within the turn in our tests, and script `storage` is shared across triggers, but test any same-phase script handoff. See [Trigger phases and same-turn order](trigger-phases.md#sharing-values-between-triggers-in-the-same-turn).

### My one-shot trigger runs every turn

**Cause:** A non-recurring trigger whose script set `skip = true` was never counted as fired, so it ran every turn for the rest of the game.

**Fix:** Make the trigger recurring, gate it on a done flag, and set that flag in the same script run that does the work. See [Trigger recipes](trigger-recipes.md#7-a-one-shot-that-retries-until-it-is-done).

## NPCs and the narrator

### The story made a second card for an NPC when it used their real name

**Cause:** The NPC is known by a title or alias, and the engine treated the real name as a new person.

**Fix:** Set the NPC's `properName` to the true name. That stopped duplicates in 3 of 3 runs. Once the story says the real name, the displayed name becomes the `properName`. See [NPC records](npc-records.md).

### An unnamed stand-in NPC card appeared after a story note

**Cause:** A story note described someone's looks without a name, so the narrator described them unnamed, and Voyage created a stand-in card.

**Fix:** Give names only in story notes. See [NPC records](npc-records.md).

### An NPC repeats the same word or pet name every turn

**Cause:** The story model reads NPC records closely and applies named words and frequency words literally. Record wording beat a general narrator rule against repetition.

**Fix:** Describe the speaking habit in the record and leave the word out. After pet names were removed from about 165 records, one pet name dropped from 12 of 14 turns to 0 of 14. See [Narrator instructions and NPC intents](narrator-and-intents.md).

### The narrator ignores the later rules in a trait

**Cause:** Often the rule's place in the text or how it is worded. The Voyage team reported on December 14, 2026 that the narrator no longer reads only the first 1,000 characters of `traitNarrativeEffects` (the validator allows 6,000 for description plus narrative effects), and our December tests already saw rules after characters 1,040 and 1,500 followed, so length alone is unlikely to be the cause.

**Fix:** Put the rules the narrator must follow first, and keep flavor in the description. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

### The narrator loses count in a multi-round event

**Cause:** The narrator cannot keep a tally over many turns. It redrew teams, stopped early, or ran on, and a narrator-judged counter double-counted on recap turns.

**Fix:** Drive the event with fixed teams, a step counter, one story note per step, and an AI story check on each step's end. See [Trigger recipes](trigger-recipes.md#5-count-steps-across-turns).

### Dates and countdowns drift

**Cause:** Naming today's weekday next to a target date bled into it, and "the next day it is N-1" got subtracted twice.

**Fix:** Keep a lore entry named after the event with the date written out, a day-by-day "days left" table, and short date notes. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

### An NPC is placed in the party's area but not shown in the scene

**Cause:** In v38, placement alone does not put an NPC on the scene strip. An NPC joins when the story names them.

**Fix:** Use `{"type": "npc-placement", "npc": "<id>", "operation": "moveHere"}`. A state-phase trigger's moves show on the next turn. See [The scene strip and NPC placement](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).

### A companion or a whole group is missing after the party moves

**Cause:** Party membership, an NPC's stored location, and the scene strip are tracked separately. Per Voyage's notes, NPCs outside the party stay at their previous location when the party travels, and off-scene companions stay in the party without being present in the scene.

**Fix:** After the party arrives, move each NPC with `{"type": "npc-placement", "npc": "<id>", "operation": "moveHere"}`, at most 10 effects per trigger, and expect state-phase moves on the next turn. In v38, compare location ids, not names. See [When a party member or companion is missing from the scene](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html).

## Images and maps

### Publishing fails with "Upload and approve this image before using it in Studio"

**Cause:** Image approval belongs to one world. An image uploaded and moderated under another world fails publish with 403 `studio_action_failed`, even from the same account.

**Fix:** Upload the file again under the target world. The error names one image at a time, and re-moderating the old upload fails. See [Images, uploads and approval](images-uploads.md).

### A portrait swap fails validation

**Cause:** An `npc-portrait` effect needs a full link starting with `https://images.aidungeon.com/user_content/`. A short `uploads/...` link fails with the invariant `trigger-npc-portrait-url`.

**Fix:** Write the full link, up to 510 characters, even when swapping back to the record's own picture. See [Portrait swaps](portrait-swaps.md).

### My region maps don't line up

**Cause:** `locationSettings.regionMapBorderFeatheringEnabled` is on, which fades each region image's edges. New worlds have it off, but older worlds may still have it on.

**Fix:** Set it to `false` when your region art is painted to join up. See [Region maps and world maps](region-maps.md).

## Combat

### A test attack shows no damage calculation

**Cause:** Purely narrative damage bypasses the damage profile and produces no `damageCalculation` entry in the logs.

**Fix:** Phrase test attacks as clear attacks. See [How damage and healing are calculated](combat-damage.md).

### A heal is refused or fails

**Cause:** A heal with no wound in the story is refused or fails. In our November 12, 2026 test, ability bonuses only moved the check tier and did not change the heal size. Since then the notes say creators can make heals stronger or weaker ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577); [Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044)), and we have not retested heal sizes.

**Fix:** Test heals after a wound appears in the story, and measure heal sizes again on your branch. See [How damage and healing are calculated](combat-damage.md).

## Players' reports

### "My character's outfit stopped changing"

**Cause:** In November 2026, players on beta and alpha reported stuck outfits more often than players on production.

**Fix:** Ask which branch the player is on before you change the world. See [Portrait swaps](portrait-swaps.md#if-a-swap-seems-stuck).

### "NPCs took no action after the fight"

**Cause:** Since late 2026, NPC intents cover combat. When no fight is underway, the intents task returns an empty list. That is expected, not a bug. Separately, some turns where NPCs took no action were a bug that Voyage reduced ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037); [Beta, December 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1578587222721175732)).

**Fix:** Ask which branch the player is on. Put social behavior in the story and dialogue instructions, and check `otherSettings.alwaysRunNPCIntents` in older worlds. See [Narrator instructions and NPC intents](narrator-and-intents.md).

### "I never see the area pictures"

**Cause:** Area images show only when the player turns area art on in their settings. By default, players see the location image.

**Fix:** Don't put anything a player must see only in area art. See [Images, uploads and approval](images-uploads.md).

### "The game's date is weeks behind the story"

**Cause:** A clock script killed mid-turn once left the world clock about 20 days behind the story for the rest of the game.

**Fix:** Give the clock a catch-up path: a state-phase script that pushes a `day` effect when the narration says days have passed. See [Trigger recipes](trigger-recipes.md#6-keep-the-date-from-drifting).

### "IDs cannot be edited" when pasting into the State Editor

**Cause:** Since production 2.67.3 ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)), the State Editor locks IDs. Pasted JSON that adds or removes a record, changes a reference, or moves a reference condition by inserting or removing one before it is refused with "IDs cannot be edited. Use the named dropdown in Form to change a reference."

**Fix:** Paste only text edits, conditions appended at the end, and Trigger Writable tables. Change references with the named dropdown in Form, and add new records in Form view, in Studio for new games, or with a new game. See [The State Editor locks IDs](revisions-and-trash.md#the-state-editor-locks-ids).

## Summary

- Validation passing does not prove a save kept your data. Count collections before and after, and validate at the publish stage, where trigger, game mode, item and instruction limits are checked.
- Wrap scripts in a function, push conditional effects from the script, and stay under 10 effects per trigger.
- In v38, scripts can't name server-generated ids. Use typed triggers or your own 8-character keys.
- Set `properName`, give names only in story notes, and keep catchphrases out of NPC records.
- Upload images under the world that uses them, and use full links in `npc-portrait` effects.
- Before you change a world over a player report, check the player's branch and display settings.

**Read more:** [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html), [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html), [Limits](limits.md), [API errors, retries and access](api-errors.md), [Before you publish: a checklist](publish-checklist.md), [Glossary of Voyage terms](glossary.md).
