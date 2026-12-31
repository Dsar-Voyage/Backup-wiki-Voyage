---
title: "Factions, NPC types, lore and relationships"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-31
evidence:
  - "POST /validate on the starter world, prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 34), 2026-12-29 UTC, draft and publish, nothing saved: relationshipStages missing, empty, reversed, with one stage, with 201 stages, with fractions, with an empty name and with minScore above maxScore"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31 UTC, nothing saved: npc-relationship and npc-relationship-stage conditions with every operator, lowercase, partial, unknown and empty stage names, out-of-range scores; npc-relationship effect values and selectors"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 11, 2026), World Lore in Name and Description components"
  - "Official draft validator, empty Faction, NPCType and WorldLore components on a blank world, each branch, fetched 2026-12-08"
  - "Official agent guide for each branch, component table, fetched 2026-12-08"
  - "Blank world for each branch: relationshipStages, combatSettings.damageTypes and the aiInstructions faction and relationship blocks"
  - "Validator condition and effect lists and link probes for each branch, 2026-12-08"
  - "POST /validate of the starter world with 57 faction, NPC type, NPC, lore, relationship-stage and trigger cases (61 on alpha), draft (and publish for the examples shown), prod, beta and alpha, 2026-12-08 (nothing saved)"
  - "Field survey of 2 real worlds per branch (134 factions, 99 NPC types, 555 lore entries, 1,034 NPCs)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Aug 12, Aug 24, Sep 9, Sep 14, Sep 28, Oct 5, Oct 12, Oct 19, Oct 26, Oct 27, Nov 13, Nov 17), Beta (Jun 4, Jun 12, Jul 22, Aug 3), Alpha (Jul 13, Jul 31, Sep 21, Sep 27, Sep 29, Oct 14, Oct 16, Nov 11, Nov 13, Nov 20, 2026)"
  - "Live play observations, Sep 2026 (relationship panel and NPC popups) and Oct 2026 (a trait named like a lore entry)"
  - "Official alpha agent guide after compatibility revision 3 (FactionPresence.factionIds on the Region or Location; Transform server-managed), fetched 2026-12-09"
  - "POST /validate on alpha, draft, 2026-12-09, compatibility revision 3: the starter world with a faction of Faction, Name, Description and Discovery and no Transform (valid, 0 errors, 0 warnings); the same faction with a Transform (refused before validation); a FactionPresence id that does not exist (error)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 9, 2026), faction presence on the region or location"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: a faction with initialKnown false was discovered with a 'Faction Update' card when the player named it; npc-relationship set 150 stored 100 and set -150 stored -100; a trait named like a lore entry reached the character"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: Location.factions discovered its faction on arrival; the narrator used details only lore held; relationship multiply and divide stored whole numbers, halves up; stage conditions matched names; same-turn reads saw the old score"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3), and beta's agent guide and OpenAPI contract match alpha's; the v39 starter world validated on beta at draft and publish with 0 errors and 0 warnings; Beta patch notes of December 9, 2026 (2.65.0): the v39 place layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 10, 2026), deleting a faction clears it from Affiliated Factions"
  - "POST /validate on the starter world, prod, beta and alpha, 2026-12-15 (prod and beta at v39 revision 9, alpha at revision 11): the v39 faction, the lore entry and the NPC type examples on this page; the v38 faction shape, an empty Faction, detailType, a bad factionType, a FactionPresence id that does not exist, a factions list in Region, FactionPresence on an area and a faction name in NPC.faction; lore in the old name/text shape, without the WorldLore component (with and without a mod listed), without Name, with hiddenInfo, with an empty or duplicate name; the prod NPC type shape on alpha and the alpha shape on prod and beta, an empty NPCType, a capitalized damage type and tier on the alpha shape"
  - "Maintainer report from a world builder on beta, Dec 2026: a full-document save of lore records without the empty WorldLore component validated but stored no lore"
  - "Beta patch notes of December 14, 2026 (2.67.0): world lore and other records use the same file format as places and factions"
  - "POST /validate on the starter world, draft, 2026-12-21 (prod at v39 revision 14, beta at 24, alpha at 28; nothing saved): a FactionPresence id and a PlacePaths id that do not exist (error on prod, warning on beta and alpha; the path case also at publish), FactionPresence on a region, an area and a realm"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 17, 2026) and Beta (Dec 21, 2026), broken faction and path links warn instead of blocking"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, 2026-12-25 UTC, nothing saved, at draft (the main records also at publish), prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32): the starter NPC type without Name or Description, in the old layout, and with DamageAffinities full, partial, empty and wrong"
summary: "What the Faction, NPCType and WorldLore records hold, how NPCs and places point to them, and how relationship scores, stages and relationship triggers work."
---
Three record types give a world its social shape: `Faction` for groups, `NPCType` for kinds of character, and `WorldLore` for background facts. Relationships are not a record. They are a score on each NPC, named by the world's `relationshipStages` setting. This guide covers what each holds, what the validator accepts, and which triggers can read or change them.

## The records at a glance

| Record | Holds | Validator requires (December 15, 2026) | In the field survey |
| --- | --- | --- | --- |
| [`Faction`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Faction.html) | A group: name, public and hidden text, size, whether it starts known | `Faction.factionType`, `Name` and `Description` (all three branches) | 134 records |
| [`NPCType`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NPCType.html) | A kind of character: name, description, damage profile, default `successBonus` | `Name` and `Description` (all three branches, checked December 23) | 99 records |
| [`WorldLore`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/WorldLore.html) | A named background fact | An empty `"WorldLore": {}` plus `Description` (all three branches) | 555 records |
| [`relationshipStages`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/relationshipStages.html) | A world setting, not a record: named score bands | Must cover -100 to 100 with no gaps or overlaps | Not surveyed |

The agent guide lists `NPCType` as a world definition, so it carries `"Template": {}`; add it when you create one. `Faction` and `WorldLore` are not world definitions. All three are creator-editable on every branch. All three branches now store factions in the v39 layout (alpha and beta since December 9, 2026, production since December 15), and since Voyage 2.67 lore keeps its name and text in `Name` and `Description` too ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46)). NPC types moved to that shape on alpha by December 15 and on production on December 22 ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)). The examples below say which branches they validated on.

## Factions

### Fields

A faction is an entity built from shared components, like a place:

| Component and field | Type | What the evidence says |
| --- | --- | --- |
| `Faction.factionType` | `"major"` or `"minor"` | Required. An empty `Faction`, or any other value, is an error ("Expecting one of: "minor" "major""). The survey saw 99 major and 35 minor. |
| `Name.name` | string | The name shown in play. "Faction requires Name." without it. |
| `Description.text` | string | Public description. "Faction requires Description." without it. |
| `Secrets.text` | string | Optional. Hidden description. |
| `Discovery.initialKnown` | boolean | Whether the faction starts discovered. In a December 2026 prod test (engine v38), a faction with `initialKnown` false was not in the journal ("No factions discovered yet.") until the story named it. |

In the v38 layout (production until December 15, 2026) the same five values were fields of `Faction`: `name`, `basicInfo`, `hiddenInfo`, `factionType` and `initialKnown`. All 134 surveyed factions set them. That shape now fails on all three branches with "Expecting FactionRole", "Faction requires Name." and "Faction requires Description.", plus unknown-field warnings.

This faction replaced the starter world's faction and validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with no errors or warnings:

```json
"fact0001": {
  "id": "fact0001",
  "components": {
    "Faction": { "factionType": "major" },
    "Name": { "name": "Net Menders' Guild" },
    "Description": { "text": "The fishers' guild that runs the town." },
    "Secrets": { "text": "The guild master owes the smugglers money." },
    "Discovery": { "initialKnown": false }
  }
}
```

Leave `Transform` out of a faction. A faction with one is refused before validation with HTTP 400 `invalid_game_state` on all three branches; see [On alpha (v39)](#on-alpha-v39).

**Remove `detailType`.** Older faction data carried a `detailType` field. The alpha notes call it obsolete and ask creators to remove it ([Alpha, September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1551727226649583727)). On December 15, 2026 it was an error on all three branches: `game-state.schema.invalid-value` ("Expecting FactionRole") plus an unknown-field warning. Before v39 reached them, prod and beta only warned. Prod also fixed worlds that failed to start because of obsolete faction settings ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)), and creators no longer need a retired faction-generation field to pass validation ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)).

### Linking NPCs and places to a faction

Two fields point at a faction by its entity id (December 15, 2026, all three branches):

| Field | Shape | Survey (prod read, v38) | Bad id |
| --- | --- | --- | --- |
| `NPC.faction` (`NPC.factionId` on alpha since December 22 and on beta since December 24 (revision 30)) | one id (string) | 874 of 1,034 NPCs | Warning, `game-state.invariant.invalid-reference` |
| `FactionPresence.factionIds` on a Region or Location | list of ids | 273 of 765 regions and 316 of 340 locations had a `factions` list | Warning (an error on prod until its December 22 release), `game-state.entity.invariant`: `"nope0001" does not exist. Choose an existing Faction or remove this reference.` |

Use the id, not the name. Setting `"faction": "Net Menders' Guild"` on the starter NPC drew the warning, and the message lists the allowed ids as `Name (id)`. A broken `NPC.faction` is only a warning, so check it yourself. A broken `FactionPresence` id was an error at first; it is now only a warning on all three branches (checked on December 23, 2026), and the notes say broken faction links no longer block playtesting or publishing ([Alpha, December 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-354e77f5d0e0); [Beta, December 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-e41416524e65)).

The v38 `factions` list inside `Region` or `Location` is gone: in `Region` it failed with "Expecting RegionRole" and an unknown-field warning. Areas have no faction link: `FactionPresence` on an area failed with `game-state.invariant.spatial-edit` ("FactionPresence.factionIds is managed by the game for this entity.").

### What Voyage does with factions in play

The notes describe these behaviors. In round 6 (December 2026, prod, engine v38), arriving at a location whose `Location.factions` (now `FactionPresence`) listed an undiscovered faction showed "Faction Update: You've discovered the faction: …", and the story then had one of its members speak; a visual detail from the faction's text did not come up. Earlier we tested discovery by name: in a December 2026 prod test, the first time the player asked about an undiscovered faction by name, a card read "Faction Update: You've discovered the faction: …" and the faction appeared in the journal. A member NPC who was never mentioned stayed out of the journal.

- **Voyage no longer makes factions.** It stopped creating or updating faction records; creator factions still appear in play and inform the AI ([Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461)).
- **NPCs get factions from your list.** The blank world's `aiInstructions.generateNPCDetails.faction_affiliation` tells the AI that affiliation is optional, to use only the factions provided, and to assign one only when membership is stated or strongly implied. Prod fixed newly detailed characters getting factions they had nothing to do with ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).
- **Discovery matters.** Quests no longer mention factions you haven't discovered ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). Earlier notes made faction discovery more selective ([Beta, June 4](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512203450996359219)) and more reliable ([Beta, June 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1515051687105007646)).
- **Players see faction details.** In our September 2026 play, NPC popups showed the NPC's faction.

**No faction triggers.** None of the condition or effect types the validator knows names a faction. We also tried an `npc-faction` condition and a `faction-known` effect: both were rejected on all three branches.

## NPC types

### Fields

An NPC type spreads its fields over four components (checked on all three branches, December 23, 2026):

| Field | Type | What the evidence says |
| --- | --- | --- |
| `Name.name` | string | Required. |
| `Description.text` | string | Required. |
| `DamageAffinities.vulnerabilities`, `.resistances`, `.immunities` | list of strings | Optional, each on its own. Each value should be a damage type from [`combatSettings.damageTypes`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/combatSettings.html). `"Fire"` drew a warning listing the allowed values in lowercase (`arcane`, `bludgeoning`, `dark`, `fire`, ...). |
| `NPCType.successBonus` | number | Optional. The default for NPCs of this type unless an NPC sets its own ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)). See [Skill checks](skill-checks.md#npc-side-of-checks). |

What the damage arrays do in combat is covered in [How damage and healing are calculated](combat-damage.md). In short, NPCs inherit their type's arrays at runtime.

This NPC type replaced the starter world's type and validated at the draft and publish stages on prod, beta and alpha on December 23, 2026, with no errors or warnings:

```json
"ntyp0001": {
  "id": "ntyp0001",
  "components": {
    "NPCType": {
      "successBonus": 3
    },
    "Name": { "name": "Sea Wraith" },
    "Description": { "text": "Drowned sailors who walk the marsh at the Grey Tide." },
    "DamageAffinities": { "vulnerabilities": ["fire"], "resistances": ["water"], "immunities": ["poisoning"] },
    "Template": {}
  }
}
```

`DamageAffinities` is optional: the same type without it validated. Production has used this layout since December 22, 2026 (compatibility revision 24, [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) and beta since December 21. Alpha moved first. On prod a type with `name` and `description` still inside `NPCType` fails with "NPCType requires Name." and "NPCType requires Description." (`game-state.entity.invariant`). On beta (revision 30) and alpha (revision 32) the same record validated on December 25, 2026 with only unknown-field warnings, and with no name or description at all it validated without a message, so check names yourself there. Damage arrays left inside `NPCType` draw only an unknown-field warning, so the world validates but the arrays may have no effect.

### What goes on the type and what goes on the NPC

An NPC type gives its NPCs only the damage arrays and the default `successBonus`. Every other per-character field belongs on the NPC. We put each of these on `NPCType`, and each drew `game-state.schema.unknown-field` on all three branches:

| Field | On `NPC` | On `NPCType` |
| --- | --- | --- |
| `tier` | One of `trivial`, `weak`, `average`, `strong`, `elite`, `boss`, `mythic` (any other value is an error) | Unknown field |
| `level` | Accepted | Unknown field |
| `faction` | Faction id | Unknown field |
| `initialRelationship` | -100 to 100 | Unknown field |
| `basicInfo`, `hiddenInfo`, `gender`, `visualDescription` | Accepted | Unknown field |
| `personality` | Accepted, as a list of strings (a plain string is an error) | Unknown field |
| `damageModifier`, `damageReductionModifier` | Accepted | Unknown field (see [Skill checks](skill-checks.md#npc-side-of-checks)) |
| `successBonus` | Accepted; overrides the type | Accepted; the default |

An unknown field is only a warning, so the world still saves, but the field "may have no effect" (the validator's words).

### Linking an NPC to its type

`NPC.type` holds the NPC type's entity id. All but 4 of the 1,034 surveyed NPCs set it. Writing the type's name (`"type": "Townsfolk"`) drew `game-state.invariant.invalid-reference`, which lists the allowed ids.

The notes say narrator-created NPCs use the world's NPC types ([Prod, August 24](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541504917217484951)). In September 2026 we still saw an encounter NPC get a type the world did not define. The type was not shown to players: NPC popups showed location, faction and tier, not type.

### The `npc-type` condition

[`npc-type`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-type) checks an NPC's type with `equals`, `notEquals`, `contains`, `notContains` or `regex`. The prod notes call the value "an NPC type key" ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). With `"value": "ntyp0001"` the trigger validated cleanly. With the name `"Townsfolk"` it drew a warning (`references missing npc-types "Townsfolk"`), so use the id. There is no effect that changes an NPC's type.

## World lore

A lore entry has a name and a text. Since Voyage 2.67 they sit in `Name.name` and `Description.text`, and the entry keeps an empty `WorldLore` component that marks it as lore ([Beta, December 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-manual-4e83a4980a46); [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369)). On December 15, 2026 the agent guides of all three branches list `Description` as required for `WorldLore` and `Name` as optional. Before 2.67 the two values were `WorldLore.name` and `WorldLore.text`; all 555 surveyed entries set both.

This second lore entry validated at the draft and publish stages on prod, beta and alpha on December 15, 2026, with no errors or warnings:

```json
"lore0002": {
  "id": "lore0002",
  "components": {
    "WorldLore": {},
    "Name": { "name": "Salt Tithe" },
    "Description": { "text": "Every boat pays one barrel of salt a season to the guild." }
  }
}
```

**Keep `"WorldLore": {}`.** It is empty, but it is what makes the entity a lore entry. A world builder reported to us that on beta a full-document save of lore records without it passed `POST /validate`, yet the save silently dropped the lore. In our own validator runs on December 15, the same entry without `WorldLore` failed on all three branches with `game-state.invariant.spatial-edit` ("Name.name is managed by the game for this entity."), but it validated with 0 errors once the world listed a mod, because a mod in `mods` skips that check ([Region maps](region-maps.md#on-alpha-v39)). So a clean validation of a world with mods does not prove your lore will be kept. Count lore entries before and after each save ([Saving and publishing safely](safe-saves.md)).

The old shape no longer validates. `WorldLore` with `name` and `text` failed on all three branches with "WorldLore requires Description." (`game-state.entity.invariant`) and an unknown-field warning for each field. An empty `WorldLore` with no `Description` failed the same way. Any other field in `WorldLore`, such as `hiddenInfo`, still draws `game-state.schema.unknown-field`.

What the validator does not check:

- An entry with no `Name` component, or with an empty `Name.name`, validated.
- Two entries with the same name validated. Studio is stricter: blank or duplicate names show an error there ([Alpha, October 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560070156540190803)). Studio also gained the missing Name field for renaming lore ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)).

What the evidence says about lore in play:

- **Size.** World Lore can hold 1,000,000 characters ([Beta, July 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1529565968207052941)). During play, lore can grow to 1.5 times the authored limit ([Prod, September 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1547326052966080523)). See [Limits](limits.md).
- **Books and letters.** In-game books, letters and journals take consistent contents from their subject and the world's lore ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067)).
- **Dates.** In our tests, a lore entry named after an event, with the date written out, kept the narrator's dates from drifting. See [Tracking dates and countdowns](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html#tracking-dates-and-countdowns).
- **Trait and lore names on v38.** In an October 2026 test, before v38, a `player-traits` add of a trait never reached the character while a lore entry had exactly the same name, and renaming the lore entry fixed it. In a December 2026 v38 test on prod, the same setup worked: the trait reached the character although a lore entry shared its name. On older worlds, keep the names different.
- **The narrator uses lore.** In a round 6 prod test (December 2026), asked about a world object, the narrator gave two details that only a lore entry held.
- **No lore triggers.** None of the effect types the validator knows writes lore, and a guessed `world-lore` effect was rejected on all three branches.

## Relationships

Each NPC has a relationship score toward the players, from -100 to 100. The world's `relationshipStages` setting turns the score into a named stage. Players see those names in play ([Alpha, July 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1526332385954893985)). In our September 2026 play, clicking an NPC's portrait showed "Relationship" with the stage name over a meter, and the journal's character list showed only the stage name.

### Relationship stages

The blank world on every branch has 11 stages:

| Stage | Scores |
| --- | --- |
| Nemesis | -100 to -81 |
| Antagonist | -80 to -61 |
| Hostile | -60 to -41 |
| Unfriendly | -40 to -21 |
| Cold | -20 to -1 |
| Neutral | 0 |
| Warm | 1 to 20 |
| Friendly | 21 to 40 |
| Confidant | 41 to 60 |
| Ally | 61 to 80 |
| Devoted | 81 to 100 |

Each stage is `{ "name", "minScore", "maxScore" }` in `initialGameState.relationshipStages`. You can rename the stages and change how many there are. The validator enforces these rules, the same on all three branches:

| Rule | Error code | Example message |
| --- | --- | --- |
| Every score from -100 to 100 is covered | `game-state.invariant.relationship-stage-gap` | "Relationship stages must cover every score from -100 to 100. Missing 1 to 9." |
| No two stages overlap | `game-state.invariant.relationship-stage-overlap` | "Relationship stage "Friend" overlaps another stage." |
| Scores stay within -100 to 100 | `game-state.invariant.relationship-stage-score-range` | "Relationship stage "Enemy" must stay within -100 to 100." |
| `minScore` and `maxScore` are numbers | `game-state.invariant.relationship-stage-score-number` | "Relationship stage "Enemy" must use finite numeric minScore and maxScore values." |
| `minScore` is not above `maxScore` | `game-state.invariant.relationship-stage-score-order` | "Relationship stage "A" minScore must be less than or equal to maxScore." |
| Scores are whole numbers | `game-state.invariant.relationship-stage-score-integer` | "Relationship stage "A" must use whole-number minScore and maxScore values." |
| Every stage has a name | `game-state.invariant.relationship-stage-name` | "Relationship stage 1 must have a non-empty name." |
| Names are unique | `game-state.invariant.relationship-stage-duplicate-name` | "Relationship stage name "Friend" is duplicated." |

An empty list fails the coverage rule, and leaving the setting out is an error. The order of the list does not matter, and a single stage for the whole range is valid. A stage that breaks a rule can bring a gap error with it, so fix the first message and validate again. An extra field on a stage (we tried `description`) drew `game-state.schema.unknown-field`.

Five custom stages, with a trigger that checks one of them, validated at the draft and publish stages on prod, beta and alpha, with no errors or warnings:

```json
"relationshipStages": [
  { "name": "Enemy", "minScore": -100, "maxScore": -51 },
  { "name": "Wary", "minScore": -50, "maxScore": -1 },
  { "name": "Stranger", "minScore": 0, "maxScore": 0 },
  { "name": "Friend", "minScore": 1, "maxScore": 50 },
  { "name": "Family", "minScore": 51, "maxScore": 100 }
]
```

```json
"conditions": [
  { "type": "npc-relationship-stage", "npc": "npc00001", "operator": "equals", "value": "Friend" }
],
"effects": [
  { "type": "story", "instruction": "Mara treats the player as a friend." }
]
```

When you rename stages, update every trigger that names the old ones. With the custom stages above, a condition on `"Friendly"` still validated but drew a warning: `references missing settings/relationships.json relationshipStages[].name "Friendly"`.

The notes say NPC chat takes a world's custom stages into account ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)).

### Starting relationship

Set `initialRelationship` on the NPC, from -100 to 100, or leave it out to let the AI choose. The details and range errors are in [NPC records](npc-records.md#starting-values-you-set-in-the-record). Two points not covered there:

- **The old `relationship` field is refused.** V37 replaced `relationship` with `initialRelationship` ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). An NPC with `"relationship": 30` failed on all three branches with code `runtime-only-field`: "`relationship` is runtime-only. Set `initialRelationship` to author the starting relationship." Remove it from records copied out of a played save.
- **It cannot go on a type.** `initialRelationship` on an `NPCType` is an unknown field, so set it per NPC.

### How scores move in play

The engine's NPC-update pass sets and changes scores. Its guidance lives in [`aiInstructions.generateNPCUpdates`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/aiInstructions.html); see [Narrator instructions and NPC intents](narrator-and-intents.md) for where the blocks sit.

- **`relationship_initialization`** picks a starting score from -100 to 100 for NPCs without one, using their background, personality, faction, history and the current story.
- **`relationship_change_updates`** changes scores only for direct, face-to-face help or harm by the player. The default guidance is +3 to +15 for real help and -1 to -10 for harm, rudeness or dislike. It tells the AI to ignore compliments and flattery.

You can edit both. The notes add:

- Updates can reflect an NPC's authored hidden motivations ([Prod, August 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1537166299162091530)).
- Small gains are no longer silently lost ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)). On alpha, gains of +1 or +2 apply and decimals are no longer cut off ([Alpha, September 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1553890119054917744)).
- Relationships swing less often for the wrong reasons ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)).
- Relationship changes made through the in-game Assistant now stick and can be undone ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)).

What we saw in September 2026 play: a trigger's `npc-relationship` effect and the engine's own update can both land on the same turn. The turn summary listed a relationship line only when the engine's update moved the score. A change made only by a trigger showed no line, though the log recorded `effect applied: npc-relationship`.

### Relationship triggers

| Type | Kind | Operators | Value |
| --- | --- | --- | --- |
| [`npc-relationship`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-relationship) | Condition | `equals`, `notEquals`, `greaterThan`, `lessThan`, `greaterThanOrEqual`, `lessThanOrEqual` | number |
| [`npc-relationship-stage`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-relationship-stage) | Condition | `equals`, `notEquals`, `contains`, `notContains`, `regex` | stage name (string) |
| [`npc-relationship`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-npc-relationship) | Effect | `add`, `subtract`, `multiply`, `divide`, `set` | number |

Write a stage name in full and in the same case. On production and alpha (December 31, 2026), `"friendly"` in lowercase drew the missing-stage warning, and so did `contains` with `"Frien"`. To match part of a name or several stages, use `regex`: `^(Ally|Devoted)$` drew nothing, but the validator does not check a `regex` value at all. It also says nothing about an empty stage name or a score outside -100 to 100 in a condition, such as 101. The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) lists stage names your world does not have.

There is no `npc-relationship-stage` effect: the validator rejects it on all three branches. To move an NPC into a stage, `set` the score to a number inside that stage's range.

The validator does not check the range of the effect's value. `"operator": "set", "value": 150` validated. In a December 2026 prod test, the engine clamped it: `set` 150 stored 100 ("Devoted") and `set` -150 stored -100 ("Nemesis"). In round 6, scores were whole numbers with halves rounded up: `multiply` 1.5 on 33 stored 50, and `divide` 4 on 50 stored 13. `npc-relationship-stage` matched the stage name ("Confidant" at 50, "Warm" at 13), and a regex on stage names matched too. A condition in the same turn as a `set` still saw the old score.

This trigger validated at the draft and publish stages on prod, beta and alpha, with no errors or warnings:

```json
"trig0001": {
  "id": "trig0001",
  "components": {
    "TriggerDefinition": {
      "conditions": [
        { "type": "npc-relationship", "npc": "npc00001", "operator": "greaterThanOrEqual", "value": 21 },
        { "type": "npc-in-scene", "npc": "npc00001", "operator": "equals", "value": true }
      ],
      "effects": [
        { "type": "story", "instruction": "Mara slips the player a free bowl of stew." },
        { "type": "npc-relationship", "npc": "npc00001", "operator": "add", "value": 2 }
      ]
    },
    "Name": { "name": "Inn welcome" },
    "Template": {}
  }
}
```

A `regex` on the default stages, such as `"value": "^(Ally|Devoted)$"`, also validated. An `npc` id that does not exist is only a warning (`references missing npcs`). To change every NPC that matched an in-scene condition, see [Act only on the NPCs that matched](trigger-recipes.md#11-act-only-on-the-npcs-that-matched).

The alpha notes say an effect a trigger already applied, such as a relationship change, is no longer applied again because the story describes it ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953)).

Validation shows these records are well formed. It does not prove how they play.

## On alpha (v39)

This section now applies to all three branches. Beta moved to the v39 layout on December 9, 2026 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), and production on December 15, 2026 (revision 9, the same as beta's; alpha's is revision 11). The faction rules in [Factions](#factions) above are the December 15 results on prod, beta and alpha. The history below is from alpha unless it says beta: in our December 10 refreshes, beta's blank world moved from compatibility revision 3 to revision 4 (alpha's stayed at revision 3), and its agent guide matched alpha's.

Alpha splits places and factions into shared components. A faction there is an entity with `Faction`, `Name`, `Description`, `Discovery` and, optionally, `Secrets`. On December 8 (compatibility revision 2), the alpha read of the survey also showed a `Transform` on 133 of the 134 factions, plus `Order`. Since compatibility revision 3 ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219)), the agent guide marks `Transform` as server-managed, and a faction must not carry one. The first two results below are from revision 2 (December 8); we have not rerun them on revision 3.

- **`Faction` holds only `factionType`**, and it is required: an empty `Faction` failed with "Expecting one of: "minor" "major"". The probe also reported "Faction requires Name." and "Faction requires Description."
- **The prod-style shape fails.** `name` and `basicInfo` inside `Faction` drew unknown-field warnings and the error "Expecting FactionRole".
- **Leave `Transform` out.** On revision 3, a faction with a `Transform` was refused before validation with HTTP 400 `invalid_game_state`: "Could not import initialGameState: Entity fact0001 can only supply components.Transform.position.x and y on a Location." The same faction without `Transform` validated. Beta refused it the same way at revision 4 (December 10), after validating it at revision 3 earlier that day. The agent guide on both branches marks `Transform` as server-managed, so leave it out. On revision 2 (December 8), a `Transform` with a `parentId` was optional and validated.

This faction, with no `Transform`, validated at the draft stage on alpha on December 9, 2026 (revision 3), with no errors or warnings:

```json
"fact0001": {
  "id": "fact0001",
  "components": {
    "Faction": { "factionType": "minor" },
    "Name": { "name": "Net Menders' Guild" },
    "Description": { "text": "The fishers' guild that runs the town." },
    "Discovery": { "initialKnown": true }
  }
}
```

Places point at factions through a `FactionPresence` component, `{ "factionIds": ["fact0001"] }`, instead of a `factions` list. The revision 3 agent guide puts it on the Region or Location, and the revision 3 starter location carried it. A bad id there was an **error** at first, and all three branches only warn since late December 2026 (see [Factions](#factions)). On revision 3 it was `game-state.entity.invariant` at `FactionPresence.factionIds["0"]`, with the message `"nope0001" does not exist. Choose an existing Faction or remove this reference.` Beta gave the same error on December 10. On revision 2 (December 8), `FactionPresence` also validated on an area, the bad-id message was "Expected zzZZ9999 to reference an entity with Faction.", and a `factions` list inside `Region` failed with "Expecting EmptyPlaceRole". We have not rerun the area and `factions` list cases on revision 3. See [Region maps](region-maps.md#on-alpha-v39) for the rest of the v39 place layout.

On alpha, deleting a faction in Studio also clears it from the Affiliated Factions lists of locations and regions ([Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897)). We have not checked whether the same cleanup happens when a world is saved through the API.

On December 22, 2026 (revision 30), alpha renamed `NPC.faction` to `NPC.factionId` and moved most other NPC fields into shared components ([Alpha, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-5182bfa56874); [NPC fields on alpha](npc-records.md#on-alpha-npc-fields-are-components)). A bad id is still a warning there. Beta had the same change on December 24 (revision 30).

These did not change up to December 15: `NPC.faction` (one id, a warning when bad), `relationshipStages`, and all three relationship trigger types. `NPCType` changed on alpha first and on production on December 22, and `WorldLore` on all three branches with 2.67; both are covered above.

The [Alpha, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1581116909519372369) notes introduced the lore shape now used on every branch: an empty `components.WorldLore` object, the text in `components.Description.text` and an optional title in `components.Name.name`. Studio shows separate Name and Description sections, and the wand fills only the description. We have not looked at the Studio side ourselves.

The alpha notes describe some changes that prod and beta notes don't list yet. We have not tested them.

- Faction names no longer show as internal labels, and faction membership, discovery and quest context use the right faction when its name differs from its internal label ([Alpha, November 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570236222742208573)).
- NPC relationship displays use the selected character's relationships, and returning characters keep their personal relationships ([Alpha, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1570981219003400192)).
- Studio can reorder Relationship Stages along with NPC types and factions ([Alpha, September 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1554678793690550272)).

## Branch differences

On December 15, 2026 prod, beta and alpha gave the same answer to every faction, lore, relationship and link probe in this guide. All three use the v39 faction layout (`factionType` required; text in `Name`, `Description` and `Secrets`; no `Transform`; `FactionPresence` on places, where a bad id was an error that day) and the 2.67 lore shape. The one difference that day was the NPC type, which only alpha kept in `Name`, `Description` and `DamageAffinities`; beta and production followed on December 21 and 22. On December 8, before v39 reached them, prod and beta used the v38 faction fields shown in [Factions](#factions).

## Summary

- A faction is `Faction.factionType` (`major` or `minor`, required) plus `Name`, `Description`, optional `Secrets` and `Discovery.initialKnown`, with no `Transform`. NPCs link to it with `faction` (a bad id is a warning), regions and locations with `FactionPresence.factionIds` (a bad id is a warning too).
- No trigger reads or changes factions or lore. Voyage no longer creates factions itself, and NPCs get factions only from your list.
- An NPC type needs `Name` and `Description`. Its optional damage arrays go in `DamageAffinities` and take lowercase values from `combatSettings.damageTypes`; `NPCType` itself holds the optional `successBonus`. Tier, level, faction and starting relationship go on the NPC.
- `NPC.type` and the `npc-type` condition both take the type's id, not its name.
- A lore entry is an empty `"WorldLore": {}` plus `Name.name` and `Description.text`. Keep the empty component: without it a save can drop the lore. The validator checks neither for blank nor duplicate names.
- `relationshipStages` must cover -100 to 100 with no gaps, overlaps or duplicate names. Triggers that name a stage must use the world's current stage names.
- Use `initialRelationship`, never `relationship`, which fails as `runtime-only-field`. Read scores with `npc-relationship` or `npc-relationship-stage`, and change them with the `npc-relationship` effect. There is no stage effect.
- All three branches are on v39: production since December 15, 2026, alpha and beta since December 9.

**Read more:** [NPC records](npc-records.md), [Skill checks](skill-checks.md), [How damage and healing are calculated](combat-damage.md), [Narrator instructions and NPC intents](narrator-and-intents.md), [Character creation](character-creation.md), [Region maps](region-maps.md), [Working with the v38 entity format](v38-entities.md), [Limits](limits.md).
