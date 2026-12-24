---
title: "Glossary of Voyage terms"
section: reference
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "Trait read limit lifted: reported by the Voyage team to a creator, Dec 14, 2026; no patch note yet"
  - "This wiki's articles linked from each term, each verified on the date shown on its own page"
  - "Official agent guide for each branch, component table, world edit loop, revision history and game modes sections, fetched 2026-12-08"
  - "Starter world records and blank-world settings for production, 2026-12-08"
  - "Official alpha agent guide after compatibility revision 3 and POST /validate on alpha, draft, 2026-12-09 (Place required on every place, parents on the role component, Transform server-managed), as recorded in Region maps; terms Area, Place, Transform and v39 updated"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 2 and Dec 5, 2026)"
  - "Terms added 2026-12-08 (abilities, arcs, factions, items, mods, narrative events, places, relationship stages, skill checks, game modes and others) restate facts from the linked articles and their evidence lists; 'our name' marks terms this wiki uses for its own trigger patterns"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: a trait rule after character 1,500 was followed"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 10, 2026), the in-game State Editor overview"
  - "Daily refresh and POST /validate, 2026-12-15: production's blank world is v39 revision 9 and its agent guide and OpenAPI contract match beta's; the starter world validated at draft and publish on prod, beta and alpha only with lore, voice and trait-category names and text in Name and Description (otherwise \"WorldLore requires Description.\", \"WorldVoice requires Name.\", \"TraitCategory requires Name.\", game-state.entity.invariant, plus game-state.schema.unknown-field warnings for the old fields); alpha (revision 11) also required Name and Description on NPCType and StoryStart, with DamageAffinities and StartingItems components; Beta patch notes of December 14, 2026 (2.67.0)"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15: a narrative event with its title in Name.name validated and one with the old title field failed (\"NarrativeEvent requires Name.\"); lore without the empty WorldLore component failed (spatial-edit) unless the world listed a mod"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), State Editor reorganized like Studio, feedback in the Creator Dashboard"
  - "Live probe on a production singleplayer test game, 2026-12-15: the 2.67.3 State Editor refused pasted JSON that added or removed records or changed references (\"IDs cannot be edited\"), as recorded in Drafts, publishing and updating a live world"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "Short definitions of the terms used across this wiki and Voyage's official sources, each with its field or component name and a link to read more."
---
These are the terms you meet when you build a Voyage world. Each definition is one to three sentences, names the field or component where there is one, and links to the page with the details. World record pages are on the production branch; switch branches on the page itself.

## A to F

**Ability**:
An `Ability` is a world definition with `requirements`, `bonus` and `cooldown`, plus `Name` and `Description` components, all required. All requirements are enforced together, and the bonus is withheld during the cooldown. See [Ability](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Ability.html) and [Levels, XP, abilities and resources](progression.md#abilities).

**Ability tier**:
A named band in `combatSettings.abilityTiers` with a fixed skill-check `bonus` and `cooldown` for learned abilities; 1 to 10 tiers, with `defaultTierId` naming one. The optional `abilityLearningInterval` (whole turns) sets how often abilities can be learned. See [Learned abilities and ability tiers](progression.md#learned-abilities-and-ability-tiers).

**aiInstructions**:
`initialGameState.aiInstructions` holds the world-wide instructions for each of 17 AI tasks, such as `generateStory`, `generateDialogue`, and `generateNPCIntents`. Each task has default sections plus a `custom` field; sections and task totals have size limits, counted as JSON. See [AI task instructions and generation settings](ai-instructions.md), [Narrator instructions and NPC intents](narrator-and-intents.md) and [aiInstructions](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/aiInstructions.html).

**Alpha, beta and prod**:
Voyage's three branches, each with its own Creator API host. Voyage says beta closes on December 28, 2026 at 00:00 UTC and that alpha releases will then go straight to production ([announcement](https://dsar-voyage.github.io/Backup-wiki-Voyage/changelog.html#a-beta-retiring-2026-12-28)). Alpha and beta can upgrade a draft beyond what production supports; on 2026-12-08 a blank world was v38 on production and beta and v39 on alpha. Since December 9, 2026, beta's blank world is v39 too, and since December 15, 2026 production's is v39 revision 9. See [Saving and publishing safely](safe-saves.md).

**alwaysRunNPCIntents**:
`otherSettings.alwaysRunNPCIntents`, shown as "Always Run NPC Intents" in Studio's Other Settings, changes whether a separate NPC intents pass runs each turn outside combat. It is `false` in the blank world and can't change during play. See [Narrator instructions and NPC intents](narrator-and-intents.md) and [otherSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/otherSettings.html).

**Arc**:
An `Arc` describes a larger storyline with seven required fields (`theme`, `surfacePremise`, `expectedConclusion`, `status`, `escalationLevel`, `creationTick` and `minQuestsForConclusion`) and no name. A quest points to it with `arcId`, which the validator does not check. See [Arc](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Arc.html) and [Quests and story arcs](quests-and-arcs.md#arc).

**Area**:
An `Area` is a place inside a location. In v38, a Location listed its areas as `"areas": {"<areaId>": true}`; in v39 (alpha and beta since December 9, production since December 15, 2026), an Area is a place entity (see Place below) that names its Location in `Area.parentLocation` (since compatibility revision 3, December 9, 2026; before that, `Transform.parentId`). See [Area](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Area.html) and [Building and saving a world](save-a-world.md).

**Area art**:
An area's own image, in `images.establishingShot.imageUrl`. In our tester runs on default settings, players saw the location's image; area art showed only after a display option was turned on. See [Region maps and world maps](region-maps.md#location-and-area-art-in-play) and [What players control](player-settings.md#display).

**Check Rating**:
Studio's rating check. Since 2.64.0 it also rates world and mod covers, and after a moderation block, a draft that passes a rating check can be sent with "Submit for review." See [Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037) and [Before you publish](publish-checklist.md#images).

**Compatibility revision**:
`compatibilityRevision` is a revision number saved next to `heroesVersion`; a blank production world on 2026-12-08 was v38 revision 7. A revision bump can rewrite fields on the server, such as image links. On December 10, 2026, beta's blank world was v39 revision 4 and alpha's v39 revision 3; the agent guides and the validator answers we probed were the same on both. On December 15, 2026, production's blank world was v39 revision 9, beta's read as v39 revision 9 and alpha's as v39 revision 11. See [Saving and publishing safely](safe-saves.md) and [compatibilityRevision](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/compatibilityRevision.html).

**Component**:
The part of an entity that holds its record fields, under `components.<Type>`, such as `components.NPC`. Each world component replaces an older top-level list, such as `npcs`. See [Working with the v38 entity format](v38-entities.md).

**Condition**:
An entry in a trigger's `conditions` list that decides when it fires, such as `{"type": "story", "query": "..."}`. Keep gates in typed conditions, up to 5 per trigger. See [Trigger scripts](trigger-scripts.md).

**Creator API**:
A preview, server-to-server API under `/creator/v1` for editing Voyage worlds owned by the creator whose key is used. See [Building and saving a world](save-a-world.md).

**Day counter, time of day and game tick**:
The engine's in-game clock: a day counter ("Day N"), one of seven times of day (`dawn` to `midnight`), and a game tick. Triggers read them with the `day`, `time-of-day` and `game-tick` conditions and set the first two with effects; no world setting holds a clock. See [Time and the clock](time-and-clock.md).

**Difficulty**:
A game mode's optional `difficulty` string sets the difficulty when a player picks that mode. The validator accepts any string, so set it in Studio and copy the stored value. See [Game modes and difficulty](game-modes.md#difficulty).

**Dispatcher trigger**:
Our name for a trigger behind typed gates whose script does the work of many per-event triggers, so it runs only when it has work. Gated dispatchers cut script kills in a large test world, and a flag a dispatcher script set chained to other triggers in the same turn. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html) and [Trigger phases](trigger-phases.md#sharing-values-between-triggers-in-the-same-turn).

**Draft**:
The saved, unpublished version of a world that Studio and the Creator API edit. Players get your changes only when you publish, and a draft can change on the server without an edit from you, for example after a compatibility revision bump. See [Drafts, publishing and updating a live world](revisions-and-trash.md) and [Saving and publishing safely](safe-saves.md).

**Effect**:
An entry in a trigger's `effects` list that changes the game, such as `story`, `write-boolean`, `npc-portrait`, or `npc-placement`. One trigger applies at most 10 effects in a turn, including effects its script pushes. See [Trigger scripts](trigger-scripts.md).

**Entity**:
In v38, every world record is an entity in `initialGameState.entities`, keyed by its id and shaped as `{id, components: {...}}`. World-wide settings stay as top-level sections. See [Working with the v38 entity format](v38-entities.md).

**Entity id**:
The key of an entity. A valid id is eight ASCII letters, digits, underscores, or hyphens; ids the server generates differ per world, and `data.entityIds` maps your upload key to the new id. See [Working with the v38 entity format](v38-entities.md).

**ETag and If-Match**:
`GET /worlds/{shortId}` returns an `ETag` header; send it back as `If-Match` when you save. A missing value fails with `428`, an unquoted one with `400`, and a stale one with `412 revision_conflict`. See [API errors, retries and access](api-errors.md#etag-and-if-match) and [Building and saving a world](save-a-world.md).

**Faction**:
A `Faction` takes `name`, `basicInfo`, `hiddenInfo`, `factionType` (`major` or `minor`) and `initialKnown`. NPCs link to it in `faction` (`factionId` on alpha since December 22, 2026, and on beta since December 24 (revision 30)), and regions and locations in `factions`, by id; no trigger reads or changes factions. See [Faction](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Faction.html) and [Factions, NPC types, lore and relationships](factions-and-lore.md#factions).

**Feedback report**:
A rating and comment a player sends from a turn. `GET /feedback` lists reports, and each one records the turn's game mode, difficulty, models and the `environment` (branch) it came from. Reports live in the Creator Dashboard on all three branches, on production since December 15, 2026 ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). See [Reading your world's analytics](world-analytics.md#player-feedback).

**Field notes**:
The community notes this wiki's reference pages are built from: what a record, setting, condition or effect does, with the live tests and validator runs behind each line. A line marked "field notes, v37" was seen on an older engine version. See [How we verify](https://dsar-voyage.github.io/Backup-wiki-Voyage/evidence.html).

**Follower trigger**:
Our name for a trigger that picks up work another trigger left in `storage`, such as the moves beyond one trigger's 10-effect cap. See [Trigger recipes](trigger-recipes.md#3-stay-under-10-effects-per-trigger).

## G to P

**Game mode**:
A `GameMode` is a preset players can choose when starting a game, with `instructions`, `Name` and `Description` components, and optional `difficulty`, `npcIntentInstructions` and `askTheNarratorPrompt`. At publish, `instructions` and `npcIntentInstructions` hold 5,000 characters each and all modes together 100,000; mode text can override world-wide rules. See [Game modes and difficulty](game-modes.md) and [GameMode](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/GameMode.html).

**heroesVersion**:
The world's engine version: 39 on all three branches since December 15, 2026 (38 on production before that). Check it after every download; an older-format upload converts only if it keeps its original `heroesVersion` and `compatibilityRevision`. See [Building and saving a world](save-a-world.md) and [heroesVersion](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/heroesVersion.html).

**Idempotency-Key**:
A header that every side-effecting `POST`, and world or trailer `DELETE`, needs. Keep it to 128 characters, and reuse a key only for an exact retry of the same request. See [API errors, retries and access](api-errors.md#idempotency-key).

**Item definition**:
An `ItemDefinition` is an item type. It needs `name`, `category`, `description` and `bonuses` (on alpha, name and description sit in the `Name` and `Description` components and bonuses are optional); its `category` must match one of the world's item categories by exact id, and its optional `tier` names a key from `itemSettings.tiers`. See [Items: definitions, settings, shops and rewards](items.md), [ItemDefinition](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/ItemDefinition.html) and [Item tiers are required](item-tiers.md).

**Item tier**:
An entry in `itemSettings.tiers` with a display name, color, value range, and generation setting. Since 2.54.7 a world needs between 1 and 10 tiers. See [Item tiers are required](item-tiers.md).

**itemSettings**:
`initialGameState.itemSettings` holds the world-wide item setup: `currencyName`, `itemCategories`, `itemSlots`, `startingItems`, two generation flags and the required `tiers`. See [Items](items.md#itemsettings) and [itemSettings](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/itemSettings.html).

**Known and hidden places**:
Two separate flags. Known is discovery: `initialKnown` on prod, set and checked with `known-entity`. Hidden keeps a location off the map: `hidden` on a `Location`, set with `location-hidden`, and no condition reads it. On the v39 branches (all three since December 15, 2026) both live in a `Discovery` component. See [Places: hidden, discovered and moving](places.md#known-and-hidden-are-two-flags).

**Location**:
A `Location` is a place inside a region that holds areas. Location and area images live in `images.establishingShot.imageUrl`, and `location-move` can move a location on the map. See [Location](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Location.html), [Region maps and world maps](region-maps.md) and [Places](places.md).

**Mod**:
A world with `isMod: true` that other worlds import through `initialGameState.mods` as `{ "shortId", "version" }`, which pins a publication. A published world uses the published versions of its mods, and the API can preview a mod's changes but not apply one. See [Mods and remixes](mods-and-remixes.md).

**Music family**:
One entry in `gameplayMusicSettings.tracks`: a set of interchangeable playback `variants`, each with at least one HTTPS link, plus optional `matchTags` and `cues`. The `music-track-set` effect selects a family. See [Music and audio](music-and-audio.md#what-a-music-family-holds).

**Narrative event**:
A `NarrativeEvent` is a multi-turn event with a title (`Name.name` since 2.67) and `beats` that guide the narrator and NPC intents until it completes or stops. Start one with the `narrative-event-start` effect and read it with `narrative-event-status`; in play, a stopped event skipped its `onCompleteEffects`. See [Narrative events](narrative-events.md).

**Narrator**:
The AI task that writes the story each turn, steered by `aiInstructions.generateStory`. It cannot reliably keep a tally or track dates over many turns on its own. See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

**Next Step**:
The current objective players see above the action box. A quest's `nextStep` and the `quest-next-step-set` and `party-next-step-set` effects set it, with `source` `objective` or `narrative-event`. See [Quests and story arcs](quests-and-arcs.md#how-a-quest-starts-advances-and-ends).

**NPC**:
An `NPC` is a character record. Its authored text (`basicInfo`, `hiddenInfo`, `personality`, `abilities`), tier, level, and max HP stay fixed in play; relationship, health, party membership, portrait, and placement can change. See [NPC](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NPC.html) and [NPC records](npc-records.md).

**NPC intents**:
The AI task, `generateNPCIntents`, that plans what NPCs try to do. Since late 2026 it covers combat, and it returns an empty list when no fight is underway. See [Narrator instructions and NPC intents](narrator-and-intents.md).

**NPC type**:
An `NPCType` holds shared `vulnerabilities`, `resistances`, and `immunities` for NPCs, plus an optional `successBonus`. Its name and description sit in `Name` and `Description` and the three lists in a `DamageAffinities` component. `NPC.type` names it by id; its arrays are inherited at runtime, and an NPC-level immunity beats the type's resistance. See [Factions, NPC types, lore and relationships](factions-and-lore.md#npc-types), [NPCType](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NPCType.html) and [How damage and healing are calculated](combat-damage.md).

**Objective**:
An `Objective` is one step of a quest: its own entity with `text` and `status` (`hidden`, `active` or `completed`). The quest lists it as `{ "<objectiveId>": true }`; an array fails. See [Quests and story arcs](quests-and-arcs.md#objectives).

**Party**:
The player's group, held in the server-managed `Party` component. Only party NPCs level with the party. See [NPC records](npc-records.md).

**Phase (planning and state)**:
When a trigger runs. Triggers with an `action`, `action-text`, or `action-success-level` condition run in the planning phase and reach the narrator the same turn; all others run in the state phase after the turn, and `phase: "planning"` moves a mechanical trigger. See [Trigger phases and same-turn order](trigger-phases.md).

**Place (v39)**:
On alpha, on beta since December 9, 2026, and on production since December 15, 2026, every realm, region, location and area is one entity with an empty `Place` component, exactly one role component (`Realm`, `Region`, `Location` or `Area`), `Name` and `Description`. Since compatibility revision 3 (December 9, 2026), the role names the parent: `Region.parentRealm`, `Location.parentRegion` and `Area.parentLocation`. A place without `Place` fails ("Realm requires Place."). A v38 world keeps separate place records. See [Region maps: on alpha (v39)](region-maps.md#on-alpha-v39) and [Places: on alpha (v39)](places.md#on-alpha-v39).

**Premade character**:
A `PremadeCharacter` is a ready-made player character with `traits` and an optional `worldVoiceId`. Premade characters converted to v38 all got generated ids. See [PremadeCharacter](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/PremadeCharacter.html) and [Working with the v38 entity format](v38-entities.md).

**properName**:
An NPC's true name behind a public name, such as a title or alias, in the `properName` field. Setting it stopped duplicate NPCs when the story used the real name. See [NPC records](npc-records.md).

**Probe**:
A small world sent to the official validator, `POST /validate`, to learn one thing, such as which fields an empty record needs or where a limit sits. Probes never save anything. The placeholder id `PrObE001` on record pages is the probe's own record. See [How we verify](https://dsar-voyage.github.io/Backup-wiki-Voyage/evidence.html#tests).

**Publish**:
Making the draft the version players play. Publishing on production does not downgrade a draft, the response always shows `visibility: private`, and existing saves kept the triggers they started with in our tests. See [Drafts, publishing and updating a live world](revisions-and-trash.md), [Saving and publishing safely](safe-saves.md) and [Before you publish](publish-checklist.md).

## Q to S

**Quest**:
A `Quest` is a world definition with fields such as `questSource`, `questLocation`, `status`, and `mainObjective`. Quest triggers (`QuestTrigger`) are separate records, and the server may regenerate quest-progress triggers itself. See [Quest](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Quest.html), [QuestTrigger](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/QuestTrigger.html), and [Saving and publishing safely](safe-saves.md).

**QuestTrigger**:
A `QuestTrigger` is a world definition with `conditions` and `effects`, plus a `Name` component, that moves a quest forward, for example with `quest-progress` or `quest-objective-complete`. The server may regenerate quest-progress triggers itself. See [QuestTrigger](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/QuestTrigger.html) and [Quests and story arcs](quests-and-arcs.md#questtrigger).

**Realm**:
A `Realm` is the top level of the map. Each region names its realm in `realm` (v39: `Region.parentRealm`). See [Realm](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Realm.html) and [Region maps and world maps](region-maps.md).

**Recurring**:
The trigger field `recurring`. With `recurring: false` a trigger is a one-shot; a recurring trigger can fire again on later turns. See [Trigger recipes](trigger-recipes.md#7-a-one-shot-that-retries-until-it-is-done).

**Region**:
A `Region` is one cell of the world map grid, with `name`, `basicInfo`, numeric `x` and `y`, and usually a square map image in `images.map.imageUrl`. `locationSettings.regionMapBorderFeatheringEnabled` controls the soft fade at region edges. On the v39 branches a region is a place entity with no `x` and `y`; its map cell is `Region.gridPosition`. See [Region](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Region.html) and [Region maps and world maps](region-maps.md).

**Relationship stage**:
A named band of relationship scores in `relationshipStages`; the blank world has 11, from Nemesis to Devoted. Stages must cover -100 to 100 with no gaps, overlaps or duplicate names, and `npc-relationship-stage` matches a stage by name. See [Factions, NPC types, lore and relationships](factions-and-lore.md#relationship-stages).

**Remix**:
A new world made from a published world, with a "Remixed from" link back to the source. The Creator API cannot create one, and `isUnremixable` matches the Allow Remixing toggle by name only (untested). See [Mods and remixes](mods-and-remixes.md#remixes).

**Resource**:
A `Resource` is a world definition, such as the blank world's `health`, with seven required fields and an integer `rechargeRate`. `description` is for players and `usageInstructions` for the AI. Since 2.67 (December 2026, all three branches), its name and description sit in `Name` and `Description`. See [Resource](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Resource.html) and [Levels, XP, abilities and resources](progression.md#resources).

**Retest due**:
A pill on a claim that was tested before the engine or document version on its branch changed. It is still our best advice: keep following it, and check it in your own world if your design depends on it. See [How we verify](https://dsar-voyage.github.io/Backup-wiki-Voyage/evidence.html#retest-due).

**Revision**:
An immutable saved draft, listed by `GET /worlds/{shortId}/revisions`. Restoring one is forward-only: it saves the old content as a new head revision and changes only the draft. See [Saving and publishing safely](safe-saves.md#go-back-to-an-earlier-draft) and [Drafts, publishing and updating a live world](revisions-and-trash.md#revisions-and-publishing).

**Scene objects**:
Alpha-only images, text labels and static 3D models in the story header, announced December 7, 2026. The alpha validator accepts a `Scene` component (`entityIds`, `cameraId`) with `Camera`, `Label`, `Image` and mesh components; no official schema is published yet. See [Scene objects and the story header](scene-objects.md).

**Scene strip**:
The row of NPC portraits shown in a scene, `partyState.sceneNPCs` in a save. In v38 an NPC joins when the story names them or an `npc-placement` effect moves them there. See [The scene strip and NPC placement](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).

**Script**:
JavaScript in a trigger's `script` field, run at the top level of a sandboxed isolate. Scripts in one phase share a 500 ms budget per tick, and a skipped script still leaves the trigger's typed effects to apply. See [Trigger scripts](trigger-scripts.md).

**Script kill**:
A script stopped mid-turn in a very large world ("Isolate was disposed during execution" in the logs). In testing, kills followed the number of objects loaded into the isolate, not the size in bytes. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

**Skill check and success tier**:
When a player acts, Voyage may call a skill check. The result lands in one of the world's success tiers (`successLevelSettings`, 2 to 20 tiers), and that tier's `prompt` tells the narrator how it went; `action-success-level` matches a tier by name. See [Skill checks, success tiers and skills](skill-checks.md).

**Stage record**:
Our name for a separate NPC record for a later stage of a character, with its own text and portrait, swapped in by triggers because an NPC's authored text can't change in play. See [NPC records](npc-records.md#showing-growth-and-gating-facts) and [Portrait swaps](portrait-swaps.md#bigger-changes-stage-records).

**State Editor**:
A tool for editing the entities of a running game. Production's December 2, 2026 notes say it groups entities by type and no longer fails on one entity in a large game. See [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964). On alpha it opens to a searchable overview with Room Settings one click away, lets you pick areas and characters by name and move them in place, and shows when a save applies no changes ([Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897)). On beta and production it now looks and works like Studio: game state is grouped into Story, Map, Characters, Items, Mechanics, AI and Audio, with a file tree, breadcrumbs, search, and dropdowns of named records in place of raw ids ([Beta, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1581102741907050588); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Hosts can create an Area from the State Editor's Areas page ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). In our production test the rebuilt editor locked IDs: pasted JSON that added or removed records or changed references was refused. See [The State Editor locks IDs](revisions-and-trash.md#the-state-editor-locks-ids).

**Storage**:
Script data under `storage`, shared across triggers: in testing, a value a state-phase script saved was read by planning-phase triggers on the next turn. Store each value as one JSON string per key, and clear one by setting it to `""`. See [Trigger phases](trigger-phases.md#sharing-values-between-triggers-in-the-same-turn) and [Trigger recipes](trigger-recipes.md).

**Story note**:
A `story` effect in a trigger: an instruction the narrator gets. Planning-phase notes reach the narrator the same turn and state-phase notes the next turn. Name NPCs in a note; a nameless description can create a stand-in NPC card. See [Portrait swaps](portrait-swaps.md#pair-every-swap-with-a-story-note) and [NPC records](npc-records.md#names-aliases-and-story-notes).

**Story start**:
A `StoryStart` is an opening players can pick, with a `description`, the opening `storyStart` text, starting `locations` and `locationAreas`, and `startingQuests`. Its name and description sit in `Name` and `Description` and its starting items in a `StartingItems` component (`items`). See [StoryStart](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/StoryStart.html).

**Studio**:
Creator Studio, Voyage's world editor. Since v38 it shows a copyable ID next to each record's title. See [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964).

**Studio AI Playtest**:
A hosted test in which AI testers play a frozen copy of your saved draft and you read a debrief. It is a pilot: your account must be on the allowlist, you can test only worlds you own, and it uses Usage. See [Studio AI Playtests](ai-playtests.md).

## T to Z

**Template**:
The empty `"Template": {}` component that marks world definitions such as items, traits, quests, triggers, and voices. {{template-rule}} See [Building and saving a world](save-a-world.md).

**Trait**:
A `Trait` is a character option with a `description`, `traitNarrativeEffects`, and links to skills, attributes, resources, starting items, and abilities. Traits are grouped in trait categories (`TraitCategory`, with `maxSelections`; its name in `Name` since 2.67). See [Trait](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Trait.html) and [TraitCategory](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/TraitCategory.html).

**Trait narrative effects**:
The narrator-facing text of a trait, in `traitNarrativeEffects`. The narrator is no longer limited to its first 1,000 characters (Voyage team, Dec 14, 2026), and the validator allows 6,000 for description plus narrative effects at publish (9,000 in a draft). See [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

**Transform**:
On the v39 branches (all three since December 15, 2026), a server-managed component. Since compatibility revision 3 (December 9, 2026), a world document may supply only `Transform.position.x` and `y`, and only on a Location; a new Location should leave it out. A `Transform` on any other entity is refused before validation on both branches (on beta since revision 4, December 10). On revision 2 it held `position`, `rotation`, `scale` and `parentId`, and places named their parent in `parentId`. See [Building and saving a world](save-a-world.md#errors-and-branch-layouts) and [Scene objects](scene-objects.md#the-transform-component-on-alpha).

**Trigger**:
A `TriggerDefinition` is a world rule with `recurring`, `conditions`, `effects`, and an optional `script`. Its name sits in a `Name` component. See [TriggerDefinition](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/TriggerDefinition.html) and [Trigger recipes](trigger-recipes.md).

**Usage**:
The allowance that paid AI features draw on. AI-generated media, such as a generated region map, needs a paid plan and uses its Usage, and AI Playtests use weekly Usage or bought Credits; uploading your own image uses none. See [Region maps and world maps](region-maps.md) and [Studio AI Playtests](ai-playtests.md).

**v39**:
The document version a blank world had on alpha on 2026-12-08, when production and beta were v38. It stores every place as a `Place` entity and splits factions into components. Beta moved to v39 on December 9, 2026, and production on December 15, 2026 (revision 9; [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Since compatibility revision 3 (December 9, 2026), places name their parent on their role component, and the server manages `Transform`. A save through alpha can upgrade a world beyond production (alpha was revision 11 on December 15, 2026, production and beta revision 9). See [Saving and publishing safely](safe-saves.md#work-on-one-branch-per-world).

**Validation**:
`POST /validate` checks a world at the `draft` stage or the stronger `publish` stage. It never saves, and passing it does not prove a save kept your content. See [Building and saving a world](save-a-world.md) and [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).

**Visual Novel Mode**:
A display mode that shows characters as cut-outs over full-screen location art. `otherSettings.visualNovelModeByDefault` (`true` in a blank world) sets your world's default, and a player's own choice overrides it. See [What players control](player-settings.md#display).

**World definition**:
A record that defines something the game copies or uses later, such as an item, trait, quest, trigger, story start or premade character. World definitions carry the empty marker `"Template": {}`; see **Template** below for which types the validator rejects without it. Places, NPCs, factions and lore are world records, not definitions.

**World lore**:
A `WorldLore` entry has a name and text, since 2.67 (December 2026, all three branches) in `Name.name` and `Description.text`, next to an empty `"WorldLore": {}` component that marks it as lore (a builder reported that a beta save without it dropped the lore); the validator checks neither for blanks nor duplicates. A lore entry named after an event, with the date written out, helped keep dates from drifting. See [Factions, NPC types, lore and relationships](factions-and-lore.md#world-lore), [WorldLore](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/WorldLore.html) and [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

**World voice and voiceTag**:
A `WorldVoice` is a reusable voice for character dialogue. Since 2.67 (December 2026, all three branches), its display name is `Name.name` instead of `label`. Its `voiceTag` names a base voice by description, and an NPC or premade character uses it through `worldVoiceId`. See [WorldVoice](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/WorldVoice.html) and [Voices and voice tags](voices.md).

**write-boolean**:
A typed effect that sets a named flag, such as `{"type": "write-boolean", "key": "festivalOpened", "operator": "set", "value": true}`. Other triggers' conditions don't see it in the same turn. See [Trigger phases and same-turn order](trigger-phases.md).

**XP**:
Experience points. `progressionSettings` sets the level curve (by default 1,000 XP for level 2, then 400 more per level), and `combatSettings.tierXPRewards` sets combat XP for each NPC tier. See [Levels, XP, abilities and resources](progression.md).

## Summary

- In v38 every record is an entity with an id and components; world definitions also carry `"Template": {}`.
- Triggers have conditions, effects, and an optional script, and run in the planning or state phase.
- The narrator writes the story; NPC intents now plan combat.
- Save with an `ETag` in `If-Match`, validate at both stages, and publish from the branch you work on.

**Read more:** [Working with the v38 entity format](v38-entities.md), [Troubleshooting: symptom, cause, fix](troubleshooting.md), [Before you publish: a checklist](publish-checklist.md).
