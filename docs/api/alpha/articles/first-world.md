---
title: "Your first world in 30 minutes"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-23
order: 6
evidence:
  - "POST /validate of the world after every step (the blank world, then steps 2 to 7 added one at a time) and of the final world, draft and publish stages, prod, beta and alpha, 2026-12-09: all valid with 0 errors and 0 warnings; nothing was saved"
  - "POST /validate of common mistakes on the same world, draft and publish, prod, beta and alpha, 2026-12-09: an area missing from its location's areas, names instead of ids, a location 80 units from its region's center, a story effect with query, a premade without gender, a story start and a trigger without Template, prod-layout places on alpha"
  - "Official agent guide and OpenAPI contract for each branch (Discover the contract, Safe world edit loop, World content shape; EditableWorld, ValidationRequest, ValidationResponse, GET and PUT /worlds/{shortId}), fetched 2026-12-08"
  - "Official blank world for each branch, fetched 2026-12-08"
  - "World checker, this wiki's in-browser copy of the validator's link and limit rules, run on the final world for each branch, 2026-12-09: one info note, no error or warning"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: five setup screens, the opening as turn 0, action-text keyword triggers firing on the typed action with their lines in the Logs, new records under 8-character keys keeping them on a save"
  - "Live play and test rounds, Sep-Dec 2026, as recorded in Trigger phases: action and action-text triggers run in the planning phase and their story notes reach the narrator the same turn"
  - "Live play on v38 test worlds, Dec 2026, as recorded in NPC records and The scene strip: an NPC joins the scene strip when the story names them; private chat reads hiddenInfo and tends to hint at it"
  - "Field notes from test worlds on engine v37, Oct 2026: action-text regex takes no flags; patterns match words, not intent; a start with no locations opened in an arbitrary region"
  - "Validator length probes, 2026-12-08, as recorded in Limits and AI task instructions: narratorStyle 2,000 and worldBackground 5,000 characters at publish"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Oct 5, Oct 12, Dec 5), Alpha (Aug 19, Nov 9), 2026"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: action-text equals and contains were case-sensitive"
  - "Daily refresh, 2026-12-10: beta's blank world is version 39, compatibility revision 4 (revision 3 in the first refresh that day; alpha's is revision 3); the final world with the v39 place records validated on beta at draft and publish with 0 errors and 0 warnings (Example worlds); Beta patch notes of December 9, 2026 (2.65.0): the v39 layout reached beta"
  - "POST /validate on beta and alpha, draft, 2026-12-10, beta at compatibility revision 4 and alpha at revision 3: the place mistake probes (missing or wrong parentLocation, parentRegion and parentRealm, gridPosition missing or 1.5, two regions in one cell, entryAreaId missing or wrong, a bad FactionPresence id, the old areas map in Location, a realm without Place, a faction, realm or region with a Transform, a new Location with Transform.position at several positions and at publish, an Area with Transform or CircleCollider2D) gave the same answers on both branches; earlier that day, at revision 3, beta had validated a faction with a Transform"
  - "POST /validate on beta and alpha, draft and publish, 2026-12-10: the starter world with any entry in mods, even an id that does not exist, validated a new Location with Transform.position, a Location far outside its region (warnings only), two regions in one cell and an Area with CircleCollider2D, all game-state.invariant.spatial-edit errors without it; a faction with a Transform was still refused before validation"
  - "Daily refresh and POST /validate, 2026-12-15: production's blank world is v39 revision 9 and its agent guide and OpenAPI contract match beta's; the starter world validated at draft and publish on prod, beta and alpha only with lore, voice and trait-category names and text in Name and Description (otherwise \"WorldLore requires Description.\", \"WorldVoice requires Name.\", \"TraitCategory requires Name.\", game-state.entity.invariant, plus game-state.schema.unknown-field warnings for the old fields); alpha (revision 11) also required Name and Description on NPCType and StoryStart, with DamageAffinities and StartingItems components; Beta patch notes of December 14, 2026 (2.67.0)"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "A beginner walkthrough: build one small world on production step by step, check it with the World checker and the official validator, save it safely and play-test the first five turns."
---
This walkthrough builds one small world, *The Last Lighthouse*: a realm, an island region, a lighthouse with one room, its keeper, a story start, a premade hero and one keyword trigger. Each step adds a few lines of JSON to the blank world. At the end you check the world, save it and play the first five turns.

Each step's world, and the final world, went to the official validator at the draft and publish stages on prod, beta and alpha on December 9, 2026. Every result was valid, with 0 errors and 0 warnings.

> **Note** Production moved to the v39 layout (version 39, compatibility revision 9) on December 15, 2026. The v38 place records in step 3 now fail there, so on every branch use the v39 places from the collapsed section under step 3. With those places, the final world validated on prod, beta and alpha at the draft and publish stages with 0 errors and 0 warnings in the daily refresh of December 15, 2026 ([Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html)). Since production's December 22 release ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) the story start of step 5 and the trigger of step 7 keep their names in `Name`; the records below use that shape. Validation shows the JSON is well formed. It does not show how the world plays. We have not played this exact world: the "In play" notes come from tests of the same features in our other test worlds, and each one says where it comes from.

## Before you start

- **A Voyage account with Creator Studio**, and for the API route a Creator API key. Keys are made in Studio, and the key belongs in a file, never in a chat or a script. See [Building a world with an AI agent](building-with-an-ai-agent.md#keep-the-key-out-of-the-conversation).
- **Production.** Build on production unless you have a reason not to. All three branches now store places in the v39 layout (alpha and beta since December 9, 2026, production since December 15). That version of step 3 is in a collapsed section under the step. Everything else below is the same there, except the alpha story start noted in step 5.
- **A text editor**, and Python 3 or `curl` if you use the API.

Each step ends with evidence pills. They mean the same as the badges in every article's evidence list:

- [Validator] The official validator (`POST /validate`) answered it.
- [Tested in play] We saw it in a game on a private test world. The pill names the branch and engine when we know them.
- [Official docs] Voyage's agent guide, OpenAPI contract or blank world says so.
- [Patch note — not yet tested] A Voyage patch note says so. We have not checked it.
- [Not yet tested] Nobody has checked it yet. Treat it as open.

The world uses these record ids. Each id is eight letters, digits, underscores or hyphens. A full-document save keeps a key like that. Any other key gets a generated id that differs in every world ([How record ids are assigned](v38-entities.md#how-record-ids-are-assigned)).

| Step | Id | Record | Reference page |
| --- | --- | --- | --- |
| 3 | `fwRealm1` | The Northern Strait | [Realm](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Realm.html) |
| 3 | `fwRegn01` | Gray Isle | [Region](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Region.html) |
| 3 | `fwLoc001` | Gray Point Lighthouse | [Location](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Location.html) |
| 3 | `fwArea01` | The Lamp Room | [Area](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Area.html) |
| 4 | `fwNpc001` | Wren Calloway | [NPC](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NPC.html) |
| 5 | `fwStrt01` | Storm Night | [StoryStart](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/StoryStart.html) |
| 6 | `fwPrem01` | Ash Morrow | [PremadeCharacter](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/PremadeCharacter.html) |
| 7 | `fwTrig01` | Ring the storm bell | [TriggerDefinition](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/TriggerDefinition.html) |

## Step 1. Get the blank world

**In Studio:** create a new world. The official guide points creators to `https://voyage.io/studio` to review their worlds.

**Through the API:** [`GET /worlds`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds) lists the worlds you own, and [`GET /worlds/{shortId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-get-worlds-shortid) downloads one. Keep the file as a checkpoint, and keep the `ETag` response header: you need it to save in step 9.

```sh
curl -s -D headers.txt -o download.json \
  -H "Authorization: Bearer $(cat /path/outside/your/project/voyage.key)" \
  https://api.aidungeon.com/creator/v1/worlds/YOUR_SHORT_ID
```

The download wraps the world in `data.world`. On production the blank world looks like this, shortened:

```text
data
  revision
  world
    shortId, title, description, ...
    initialGameState
      entities            18 records: the health resource, 7 skills,
                          the "Random" story start, 9 social_npc_* triggers
      narratorStyle       ""
      storySettings       { worldBackground: "", questGenerationGuidance: "" }
      ... other settings ...
      heroesVersion       39
      compatibilityRevision 9
```

Keys such as `Random` and `health` are older, name-like ids. Keep them as they are. If you have no world yet, this wiki's copy of the official [blank world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/skeleton.html) ([download](../../prod/skeleton.json)) is fine for validator experiments. Saving needs a world of your own.

**In play:** nothing to play yet. A start with an empty `locations` list, like `Random`, opened in an arbitrary region in a v37 test world ([Story starts](story-starts.md#opening-variety)). The blank world you get through the API has only `Random`. The alpha notes say new Studio worlds include a Write Your Own start by default ([Alpha, August 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539765243918684195)).

**Evidence:** [Official docs] [Validator · prod, beta, alpha · 2026-12-09] [Tested in play · v37 · Oct 2026] [Patch note — not yet tested · Alpha, Aug 19]

**Most common mistake: working on the wrong branch.** A draft saved through beta or alpha can be upgraded beyond what production supports, and publishing on production does not downgrade it. Use one host for the whole world. If the download has `data.pendingVersionUpgrade`, read [Read and check the version first](save-a-world.md#read-and-check-the-version-first) before you change anything. See also the [troubleshooting entry](troubleshooting.md#my-world-won-t-open-or-publish-on-production-after-i-worked-on-beta-or-alpha).

## Step 2. Name the world and set the narrator style

```json
{
  "title": "The Last Lighthouse",
  "description": "Keep the lamp burning on a storm-beaten island while ships search for the harbor.",
  "initialGameState": {
    "narratorStyle": "Second person, present tense. Plain, vivid sentences. Keep each reply to two or three short paragraphs and end on something the player can act on.",
    "storySettings": {
      "worldBackground": "Gray Isle is a rocky island at the mouth of a busy northern strait. Storms roll in most nights, and the lighthouse on its northern cliff is all that keeps ships off the rocks.",
      "questGenerationGuidance": ""
    }
  }
}
```

Change only these fields and keep everything else in the download.

- `title` and `description` are world fields. They sit next to `initialGameState`, not inside it. `POST /validate` does not check them, because it takes only `initialGameState`. The alpha notes cap a new or edited world card description at 260 characters ([Alpha, November 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1569502069923119328)).
- [`narratorStyle`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/narratorStyle.html) is one string, empty in the blank world. See [narratorStyle](ai-instructions.md#narratorstyle).
- [`storySettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/storySettings.html)`.worldBackground` describes the setting. The field is required, and the default NPC details text points the AI to it ([storySettings](ai-instructions.md#storysettings)).

**In play:** no source describes what the narrator does with `narratorStyle`, and we have not measured how closely it follows one. Check it yourself in step 10.

**Evidence:** [Official docs] [Validator · prod, beta, alpha · 2026-12-09] [Patch note — not yet tested · Alpha, Nov 9] [Not yet tested · narrator style in play]

**Most common mistake: text that saves as a draft and fails at publish.** `narratorStyle` may be 2,000 characters at publish and 3,000 in a draft (`game-state.limit.narrator-style`). `worldBackground` may be 5,000 at publish and 7,500 in a draft. Always validate at the publish stage too ([Limits](limits.md#text-fields)).

## Step 3. Add a realm, a region, a location and an area

Add these four records to `initialGameState.entities`:

```json
"fwRealm1": {
  "id": "fwRealm1",
  "components": {
    "Realm": {
      "name": "The Northern Strait",
      "basicInfo": "A cold strait dotted with small islands.",
      "initialKnown": true
    }
  }
},
"fwRegn01": {
  "id": "fwRegn01",
  "components": {
    "Region": {
      "name": "Gray Isle",
      "basicInfo": "A rocky island of cliffs, sheep fields and one small harbor.",
      "x": 0,
      "y": 0,
      "realm": "fwRealm1",
      "initialKnown": true
    }
  }
},
"fwLoc001": {
  "id": "fwLoc001",
  "components": {
    "Location": {
      "name": "Gray Point Lighthouse",
      "basicInfo": "A whitewashed lighthouse on the island's northern cliff.",
      "hiddenInfo": "The great lens is cracked. One more bad storm could shatter it.",
      "x": 10,
      "y": 10,
      "region": "fwRegn01",
      "areas": { "fwArea01": true },
      "initialKnown": true
    }
  }
},
"fwArea01": {
  "id": "fwArea01",
  "components": {
    "Area": {
      "name": "The Lamp Room",
      "description": "A round glass room at the top of the tower that smells of lamp oil and salt.",
      "paths": []
    }
  }
}
```

The map has four levels, and each level points at the one above by id:

- A [Region](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Region.html) needs `name`, `basicInfo` and numeric `x` and `y`. Its `realm` names the [Realm](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Realm.html). A region with no realm also validated ([Realms](realms.md#how-a-realm-links-to-the-map)). We keep one, as this wiki's starter world does, because we have not played a world without one.
- A [Location](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Location.html) needs `name`, `basicInfo`, `region`, `x` and `y`. Its `x` and `y` are counted from the region's center, and must stay within 50 units of it.
- An [Area](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Area.html) needs `description` and `paths`. It belongs to the location that lists it in `areas`.
- `initialKnown: true` makes each place known from the start. See [Places](places.md#known-and-hidden-are-two-flags).

**In play:** in December 2026 prod tests, a place the party did not know yet was discovered when the story named it, and a known but hidden location stayed off the map ([Places](places.md)). In November 2026 tester runs, players saw the location's image and saw area art only after turning that display option on ([Images, uploads and approval](images-uploads.md)). On alpha, an area's text reached the narrator on arrival (December 9 test).

**Evidence:** [Validator · prod, beta, alpha · 2026-12-09] [Official docs] [Tested in play · prod v38 · 2026-12-09] [Tested in play · alpha v39 · 2026-12-09]

**Most common mistake: an area its location does not list.** With `"areas": {}`, the world failed at both stages on prod, and on beta before it moved to v39, with [`game-state.invariant.area-location-required`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-invariant-area-location-required): "Area "fwArea01" has no Location. Assign it to a Location before saving or publishing." The official guide says a save that leaves an area unlisted is rejected. A location at `x` 80 drew the warning [`game-state.invariant.invalid-map`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-invariant-invalid-map) ("outside the local region bounds"); the world still validated.

**On alpha, beta and (since December 15) production: the same four places in the v39 layout**
Alpha and beta store every place as one entity built from shared components: `Place`, one role (`Realm`, `Region`, `Location` or `Area`), `Name` and `Description`. Since compatibility revision 3 (the alpha patch notes of December 9, 2026; beta moved to this layout the same day, [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)), each place names its parent on its role: `Region.parentRealm`, `Location.parentRegion` and `Area.parentLocation`. A region's map cell is `Region.gridPosition`, a location names its first area in `entryAreaId`, and an area lists its connections in `PlacePaths`. The location's secret goes in `Secrets`. The server manages `Transform`, so leave it out. See [Region maps: on alpha and beta](region-maps.md#on-alpha-v39). Production used the v38 records above until December 15, 2026.

```json
"fwRealm1": { "id": "fwRealm1", "components": {
  "Realm": {}, "Place": {},
  "Name": { "name": "The Northern Strait" },
  "Description": { "text": "A cold strait dotted with small islands." },
  "Discovery": { "initialKnown": true } } },
"fwRegn01": { "id": "fwRegn01", "components": {
  "Region": { "parentRealm": "fwRealm1", "gridPosition": { "x": 0, "y": 0 } }, "Place": {},
  "Name": { "name": "Gray Isle" },
  "Description": { "text": "A rocky island of cliffs, sheep fields and one small harbor." },
  "Discovery": { "initialKnown": true } } },
"fwLoc001": { "id": "fwLoc001", "components": {
  "Location": { "parentRegion": "fwRegn01", "entryAreaId": "fwArea01" }, "Place": {},
  "Name": { "name": "Gray Point Lighthouse" },
  "Description": { "text": "A whitewashed lighthouse on the island's northern cliff." },
  "Secrets": { "text": "The great lens is cracked. One more bad storm could shatter it." },
  "Discovery": { "initialKnown": true } } },
"fwArea01": { "id": "fwArea01", "components": {
  "Area": { "parentLocation": "fwLoc001" }, "Place": {},
  "Name": { "name": "The Lamp Room" },
  "Description": { "text": "A round glass room at the top of the tower that smells of lamp oil and salt." },
  "PlacePaths": { "placeIds": [] } } }
```

With these places, the final world validated on alpha at draft and publish with 0 errors and 0 warnings (December 9, 2026, alpha's blank world from our snapshot, version 39, compatibility revision 3). It did the same on beta in the daily refreshes of December 10, 2026 (beta's blank world, version 39, compatibility revision 3 and then revision 4).

**Mistakes alpha rejected on December 9, 2026 (revision 3):**
- A place without `Place`: "Realm requires Place." (`game-state.entity.invariant`).
- A new location with `Transform.position`: `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). Any other `Transform` shape on a location, or a `Transform` on another place, was refused before validation ("can only supply components.Transform.position.x and y on a Location").
- On beta (December 10, revision 4), every case above gave the same answer.
- These location checks are skipped when the world lists any mod. See [Region maps: on alpha and beta](region-maps.md#on-alpha-v39).
- Earlier, on revision 2, the production records above failed with `game-state.schema.invalid-value` ("Expecting EmptyPlaceRole at entities.fwRealm1.components.Realm").

The layout is still moving. Before you build on alpha or beta, download a world through that host and copy its shape. Saving through alpha or beta can upgrade a world beyond production ([Building and saving a world](save-a-world.md#errors-and-branch-layouts)).

## Step 4. Add an NPC

```json
"fwNpc001": {
  "id": "fwNpc001",
  "components": {
    "NPC": {
      "name": "Wren Calloway",
      "gender": "female",
      "basicInfo": "The old lighthouse keeper. Gruff and kind, and too stubborn to admit her knees are failing.",
      "hiddenInfo": "She has not slept properly in a week because she fears the cracked lens will fail in the next storm.",
      "currentLocation": "fwLoc001",
      "currentArea": "fwArea01"
    }
  }
}
```

`basicInfo` is what anyone can know about Wren. `hiddenInfo` is her secret. `currentLocation` and `currentArea` put her in the lamp room, by id. An empty [NPC](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/NPC.html) component validated with no diagnostic, so every field is up to you. Every field is in [NPC records](npc-records.md).

**On alpha (December 22, 2026) and beta (December 24, 2026):** this NPC fails as written, because they moved most NPC fields into shared components. The name goes in `Name.name`, `basicInfo` in `Description.text`, `hiddenInfo` in `Secrets.text`, and the location and area in `Placement`. The [downloadable alpha world](../examples/first-world-world.json) has Wren in that layout, and it validated at draft and publish with no errors or warnings. See [NPC fields on alpha](npc-records.md#on-alpha-npc-fields-are-components).

**In play:** in v38, an NPC joins the scene strip when the story names them. Being placed in the party's area is not enough on its own ([The scene strip](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html#how-npcs-join-and-stay-on-the-strip)). Private chat with an NPC reads the whole record, `hiddenInfo` included, and tends to hint at it ([Secrets and private chat](npc-records.md#secrets-and-private-chat)). Wren's worry is fine to hint at. A secret that must stay hidden belongs in a narrator-only trigger note.

**Evidence:** [Validator · prod, beta, alpha · 2026-12-09] [Tested in play · prod v38 · Dec 2026]

**Most common mistake: names where ids belong.** With `"currentLocation": "Gray Point Lighthouse"`, the world still validated on all three branches. The validator only warned, with [`game-state.invariant.invalid-reference`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-invariant-invalid-reference): "Invalid currentLocation "Gray Point Lighthouse" ... Allowed IDs: Gray Point Lighthouse (fwLoc001)." A second warning followed for `currentArea`, which no longer matched any location. Read the warnings, not just `valid`. The message lists the ids you can use.

## Step 5. Add a story start that opens at the lighthouse

```json
"fwStrt01": {
  "id": "fwStrt01",
  "components": {
    "StoryStart": {
      "storyStart": "The player has just arrived at Gray Point Lighthouse as Wren Calloway's new apprentice. A storm is rolling in, and Wren is in the lamp room trimming the wick.",
      "locations": ["fwLoc001"],
      "locationAreas": ["fwArea01"],
      "isDefault": true
    },
    "Name": { "name": "Storm Night" },
    "Description": { "text": "A storm hits on your first night as the keeper's apprentice." },
    "Template": {}
  }
}
```

A [StoryStart](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/StoryStart.html) needs `Name.name`, `Description.text`, `storyStart`, `locations` and `locationAreas`. The description is the pitch on the Story Start screen. `storyStart` is the guidance the AI writes the opening from. `locations` and `locationAreas` set where the party wakes up. `isDefault` marks this start as the default; keep exactly one. The blank world's `Random` start stays, so players see both. Every field is in [Story starts](story-starts.md#what-a-story-start-holds).

**In play:** in a December 2026 prod test, a new single-player game showed five setup screens: Singleplayer or Multiplayer, Game Settings, Story Start, Character and Review. The opening scene was turn 0 and the first action was turn 1 ([Story starts](story-starts.md#before-the-first-turn)). In our v37 test worlds, people named in a start's text were placed in the start area before any trigger ran. We have not rechecked that on v38. What `isDefault` changes on the setup screen is not yet tested.

**Evidence:** [Validator · prod, beta, alpha · 2026-12-09] [Tested in play · prod v38 · 2026-12-09] [Tested in play · v37 · Oct 2026] [Not yet tested · isDefault]

**Name and Description are separate components.** Production has used this layout since December 22, 2026 (compatibility revision 24, [Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)) and beta since December 21. Alpha moved first. With `name` and `description` inside `StoryStart`, prod and beta fail with "StoryStart requires Name." See [Record names live in Name and Description](save-a-world.md#record-names-live-in-name-and-description).

**Most common mistake: leaving out `"Template": {}`.** Every world definition (story starts, premades, triggers, traits, quests and the rest) carries `"Template": {}` in a download. {{template-rule}} The error reads "Entity ... is not a world record or listed by any owner" ([Building and saving a world](save-a-world.md#validate-before-saving)). This start and the step 7 trigger are among the types that pass without it, so the validator will not always catch the slip. Add it every time.

## Step 6. Add a premade character

```json
"fwPrem01": {
  "id": "fwPrem01",
  "components": {
    "PremadeCharacter": {
      "name": "Ash Morrow",
      "gender": "male",
      "description": "A young fisher who took the apprentice job to pay off his family's debt. Good with knots, bad with heights.",
      "traits": []
    },
    "Template": {}
  }
}
```

A [PremadeCharacter](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/PremadeCharacter.html) is a ready-made hero on the Character screen. It needs `name`, `gender` and `description`. `traits` lists trait ids. Ash has none, so the world needs no trait records. Custom characters stay available, because `characterCreationSettings.customizationEnabled` is `true` in the blank world. See [Character creation](character-creation.md#premadecharacter).

**In play:** in October and December 2026 tests, the Character screen offered Custom and each premade by name.

**Evidence:** [Validator · prod, beta, alpha · 2026-12-09] [Official docs] [Tested in play · prod v38 · 2026-12-08]

**Most common mistake: a premade without a required field, or with traits that do not exist.** Without `gender`, the world failed at both stages on every branch with [`game-state.schema.invalid-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-schema-invalid-value): "Expecting string at entities.fwPrem01.components.PremadeCharacter ... gender". The validator does not check `traits` links, so check them by hand. If you add new traits in the same save, save the traits first ([Character creation](character-creation.md#gotchas)).

## Step 7. Add a keyword trigger with the Trigger builder

The trigger fires when the player's typed action contains "bell", and hands the narrator a story note.

1. Open the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html) and pick **prod** as the branch.
2. Set **Record id** to `fwTrig01` and **Name** to `Ring the storm bell`. Tick **Recurring**, so it can fire again on later turns.
3. Add the condition `action-text`. Set its operator to `contains` and its value to `bell`.
4. Add the effect `story` and write the instruction.
5. Copy the output into `entities`. The builder's output already holds `"Template": {}` next to `TriggerDefinition`.

```json
"fwTrig01": {
  "id": "fwTrig01",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "action-text", "operator": "contains", "value": "bell" }
      ],
      "effects": [
        { "type": "story", "instruction": "The storm bell clangs over the cliff. Down in the harbor, lanterns flicker on as fishers run to secure their boats." }
      ]
    },
    "Name": { "name": "Ring the storm bell" },
    "Template": {}
  }
}
```

The [`action-text` condition](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/conditions/action-text.html) compares the player's typed action with a string. Its operators are `equals`, `notEquals`, `contains`, `notContains` and `regex` ([all conditions](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-action-text)). The [`story` effect](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/effects/story.html) gives the narrator an instruction, up to 1,000 characters ([all effects](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-story)). A sixth condition fails at publish, and a trigger applies at most 10 effects a turn ([Limits](limits.md#triggers-and-scripts)).

**In play:** in December 2026 prod tests, `action-text` `contains` triggers fired on the action the tester typed. The Logs showed a line naming the trigger with "condition triggered: action-text", then "effect applied:" and the effect type. A trigger with an `action-text` condition runs in the planning phase, so its story note reaches the narrator the same turn ([Trigger phases](trigger-phases.md#planning-phase-vs-state-phase)). In v37 field notes, a `regex` value took no flags, and patterns matched words, not intent: "killing time" matched a violence pattern. In round 6 (December 2026, prod), `action-text` was case-sensitive: lowercase `equals` and `contains` missed an action typed with capitals. To match "Bell" too, use `"operator": "regex", "value": "[Bb]ell"`, which also validated on all three branches.

**Evidence:** [Validator · prod, beta, alpha · 2026-12-09] [Tested in play · prod v38 · 2026-12-09] [Tested in play · v37 · Oct 2026] [Not yet tested · letter case in contains]

**Most common mistake: mixing up the `story` condition and the `story` effect.** The condition asks a question with `query`; the effect gives an order with `instruction`. A `story` effect written with `query` failed at both stages on every branch with `game-state.schema.invalid-value` ("Expecting one of: { type: "story", instruction: string } ..."), plus a [`game-state.schema.unknown-field`](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html#game-state-schema-unknown-field) warning for `query`. More trigger patterns that held up in play are in [Trigger recipes](trigger-recipes.md).

## Step 8. Check the world: World checker, then POST /validate

First, paste the whole file into the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) and pick the branch. It runs in your browser and sends nothing. It accepts a world or a `GET` download as it is. On the final world it reported one info note on each branch, an estimate of the trigger size ("about 50 arrays and objects"), and no errors or warnings.

Then ask the official validator. [`POST /validate`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-validate) takes `{"stage": "draft" or "publish", "world": {"initialGameState": ...}}` and never saves. `publish` is the stronger check. This script checks a file at both stages. We ran it on the final world on December 9, 2026.

```python
# validate.py: check a world file at both stages.
# Usage: VOYAGE_KEY_FILE=/path/outside/your/project/voyage.key python validate.py world.json
import json, os, sys, urllib.request

HOST = "https://api.aidungeon.com/creator/v1"
KEY = open(os.environ["VOYAGE_KEY_FILE"]).read().strip()  # the key stays in its file

doc = json.load(open(sys.argv[1], encoding="utf-8"))
world = doc["data"]["world"] if "data" in doc else doc  # a GET download or a bare world
for stage in ("draft", "publish"):
    body = json.dumps({"stage": stage, "world": {"initialGameState": world["initialGameState"]}}).encode()
    req = urllib.request.Request(HOST + "/validate", data=body, method="POST", headers={
        "Authorization": "Bearer " + KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as response:
        result = json.load(response)["data"]
    print(stage, "valid" if result["valid"] else "NOT VALID",
          len(result["errors"]), "errors,", len(result["warnings"]), "warnings")
    for issue in result["errors"] + result["warnings"]:
        print("  ", issue["code"], "at", issue["path"], "-", issue["message"])
```

On Windows PowerShell, set the variable first with `$env:VOYAGE_KEY_FILE = "C:\path\to\voyage.key"`.

Our results, December 9, 2026. Each step's world held all the steps before it.

| World | prod draft | prod publish | beta draft | beta publish | alpha draft | alpha publish |
| --- | --- | --- | --- | --- | --- | --- |
| Blank world (step 1) | valid | valid | valid | valid | valid | valid |
| Each of steps 2 to 7 | valid | valid | valid | valid | valid | valid |
| Final world | valid | valid | valid | valid | valid | valid |

Every cell had 0 errors and 0 warnings. Alpha used the v39 places from step 3. These runs were on December 9, when beta still used the v38 layout. Since beta moved to v39, the refresh of December 10 validated the final world with the v39 places on beta at both stages, 0 errors and 0 warnings, and since production moved too, the refresh of December 15 did the same on prod, beta and alpha. The mistakes shown in each step gave these answers:

| Mistake | Step | Answer | Branches |
| --- | --- | --- | --- |
| Area missing from `areas` | 3 | error, `area-location-required` | prod, beta (v38, Dec 9) |
| Location 80 units from its region's center | 3 | warning, `invalid-map` | prod, beta (v38, Dec 9) |
| Production place records on alpha | 3 | error, `invalid-value` | alpha |
| Location name instead of id | 4, 5 | warning, `invalid-reference` | all three |
| Story start or trigger without `Template` | 5, 7 | no diagnostic | all three |
| Premade without `gender` | 6 | error, `invalid-value` | all three |
| `story` effect with `query` | 7 | error, `invalid-value`, plus `unknown-field` | all three |

If a message is new to you, paste it into [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).

**Evidence:** [Validator · prod, beta, alpha · 2026-12-09] [Official docs]

**Most common mistake: stopping at the draft stage, or reading only `valid`.** Some limits are checked only at publish, such as a trigger over 10,000 characters or a sixth condition ([troubleshooting](troubleshooting.md#a-trigger-passes-draft-validation-but-publishing-fails)). And a link to a missing id is only a warning, so `valid: true` can hide a broken world.

## Step 9. Save safely

**Through the API.** Put your changes into the world from your step 1 download and send it back with [`PUT /worlds/{shortId}`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-put-worlds-shortid). The body is `{"world": ...}`: the whole `data.world` object, with its `shortId`, its `title` and the complete `initialGameState`. Put the `ETag` from your download in `If-Match`, exactly as it came, quotes included.

```sh
curl -s -X PUT https://api.aidungeon.com/creator/v1/worlds/YOUR_SHORT_ID \
  -H "Authorization: Bearer $(cat /path/outside/your/project/voyage.key)" \
  -H "Content-Type: application/json" \
  -H 'If-Match: "THE-ETAG-FROM-YOUR-DOWNLOAD"' \
  --data-binary @put-body.json
```

This wiki makes read-only calls, so we did not run this save for this page. It follows the official contract and [Building and saving a world](save-a-world.md#add-records-or-save-full-documents). In a December 2026 prod test, new records saved under 8-character keys kept them ([v38 entities](v38-entities.md#how-record-ids-are-assigned)), so `fwLoc001` stays `fwLoc001`.

After the save, download the world again and check that all eight records are there under the same keys ([Count collections before and after a save](safe-saves.md#count-collections-before-and-after-a-save)).

Another way is [`POST /worlds/{shortId}/entities`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-entities), one record per call. The server then picks each id, so later records must use the ids it returns, and an area also needs its location's `locationId` ([Building and saving a world](save-a-world.md#add-records-or-save-full-documents)).

**In Studio.** The patch notes say a pasted full world JSON keeps the order you gave story starts and trait categories ([Prod, October 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1556717366841450626)), and that Studio's creator tools have searchable JSON editing ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). We have not tested pasting this world into Studio.

**Evidence:** [Official docs] [Tested in play · prod v38 · 2026-12-09] [Patch note — not yet tested · Prod, Oct 5 and Oct 12]

**Most common mistake: saving over a newer draft.** If the world changed since your download, the save fails with `412 revision_conflict`. Download again, redo your change on the fresh copy and save with the new `ETag`. Never resend an old full document. A missing `If-Match` gets `428` ([API errors](api-errors.md#etag-and-if-match)).

## Step 10. Play-test the first five turns

Start a new game for every test, because a running game keeps the world it started with ([Story starts](story-starts.md#pitfalls)). In Studio, the notes say Save & Play gives a freshly generated opening, while a repeat Save & Quick Play can reuse the last one ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)). Turn numbers below are as the Logs count them: the opening is turn 0.

| Turn | Do this | Look for |
| --- | --- | --- |
| Setup | Pick Singleplayer, then the start and the character | "Storm Night" and "Random" on the Story Start screen; Custom and "Ash Morrow" on the Character screen |
| 0, the opening | Read it | The party in Gray Point Lighthouse, The Lamp Room. Is Wren named, and is she on the scene strip? If the story never names her, she is not shown. |
| 1 | Type `I ring the storm bell.` | Lanterns in the harbor in this turn's narration. In the Logs, a "Ring the storm bell condition triggered: action-text" line and an "effect applied" line for it. |
| 2 | Type an action without the word | No line for the trigger. Then try `I ignore the bell.`: it fires too, because the condition reads words, not intent. |
| 3 | Do anything | Is the narration in second person and present tense, in two or three short paragraphs? We have not tested how well the narrator keeps a style. |
| 4 | Talk to Wren in private chat | She may hint at her worry about the lens: private chat reads `hiddenInfo`. |
| 5 | Open the map and journal | Gray Isle and the lighthouse are known from the start (`initialKnown`). |

For a hands-off run, Studio AI Playtests send hosted testers through the world and do not charge for the opening turn ([Studio AI Playtests](ai-playtests.md)). When the first five turns look right, work through [Before you publish](publish-checklist.md) before you publish.

**Evidence:** [Tested in play · prod v38 · 2026-12-09] [Patch note — not yet tested · Prod, Dec 5] [Not yet tested · this exact world]

**Most common mistake: testing in an old game.** A changed start, record or trigger does not reach a game that is already running. Start fresh.

## The final world

This is everything the walkthrough adds, as first written for production's v38 layout. Save it as `first-world.json`, using the Copy button. Since December 15, 2026 every branch uses v39, so replace the four v38 place records with the ones from step 3's v39 section .

The whole world, these records on the blank world, is also a download that is revalidated on every refresh: [prod](../../prod/examples/first-world-world.json), [beta](../../beta/examples/first-world-world.json) and [alpha](../examples/first-world-world.json) (all three use the v39 place records since December 15, 2026). Each is `{"note", "initialGameState"}`; see [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html#first-world).

```json
{
  "title": "The Last Lighthouse",
  "description": "Keep the lamp burning on a storm-beaten island while ships search for the harbor.",
  "initialGameState": {
    "narratorStyle": "Second person, present tense. Plain, vivid sentences. Keep each reply to two or three short paragraphs and end on something the player can act on.",
    "storySettings": {
      "worldBackground": "Gray Isle is a rocky island at the mouth of a busy northern strait. Storms roll in most nights, and the lighthouse on its northern cliff is all that keeps ships off the rocks."
    },
    "entities": {
      "fwRealm1": { "id": "fwRealm1", "components": { "Realm": {
        "name": "The Northern Strait", "basicInfo": "A cold strait dotted with small islands.", "initialKnown": true } } },
      "fwRegn01": { "id": "fwRegn01", "components": { "Region": {
        "name": "Gray Isle", "basicInfo": "A rocky island of cliffs, sheep fields and one small harbor.",
        "x": 0, "y": 0, "realm": "fwRealm1", "initialKnown": true } } },
      "fwLoc001": { "id": "fwLoc001", "components": { "Location": {
        "name": "Gray Point Lighthouse", "basicInfo": "A whitewashed lighthouse on the island's northern cliff.",
        "hiddenInfo": "The great lens is cracked. One more bad storm could shatter it.",
        "x": 10, "y": 10, "region": "fwRegn01", "areas": { "fwArea01": true }, "initialKnown": true } } },
      "fwArea01": { "id": "fwArea01", "components": { "Area": {
        "name": "The Lamp Room", "description": "A round glass room at the top of the tower that smells of lamp oil and salt.", "paths": [] } } },
      "fwNpc001": { "id": "fwNpc001", "components": { "NPC": {
        "name": "Wren Calloway", "gender": "female",
        "basicInfo": "The old lighthouse keeper. Gruff and kind, and too stubborn to admit her knees are failing.",
        "hiddenInfo": "She has not slept properly in a week because she fears the cracked lens will fail in the next storm.",
        "currentLocation": "fwLoc001", "currentArea": "fwArea01" } } },
      "fwStrt01": { "id": "fwStrt01", "components": { "StoryStart": {
        "storyStart": "The player has just arrived at Gray Point Lighthouse as Wren Calloway's new apprentice. A storm is rolling in, and Wren is in the lamp room trimming the wick.",
        "locations": ["fwLoc001"], "locationAreas": ["fwArea01"], "isDefault": true }, "Name": { "name": "Storm Night" }, "Description": { "text": "A storm hits on your first night as the keeper's apprentice." }, "Template": {} } },
      "fwPrem01": { "id": "fwPrem01", "components": { "PremadeCharacter": {
        "name": "Ash Morrow", "gender": "male",
        "description": "A young fisher who took the apprentice job to pay off his family's debt. Good with knots, bad with heights.",
        "traits": [] }, "Template": {} } },
      "fwTrig01": { "id": "fwTrig01", "components": { "TriggerDefinition": {
        "recurring": true,
        "conditions": [{ "type": "action-text", "operator": "contains", "value": "bell" }],
        "effects": [{ "type": "story", "instruction": "The storm bell clangs over the cliff. Down in the harbor, lanterns flicker on as fishers run to secure their boats." }] }, "Name": { "name": "Ring the storm bell" },
        "Template": {} } }
    }
  }
}
```

This script merges it into your step 1 download and writes `world.json`. Check that file with `validate.py`, then save its contents as the `world` of your `PUT` body. We ran the merge on the production blank world, and the result validated at both stages with 0 errors and 0 warnings.

```python
# merge.py: add first-world.json to download.json (a GET /worlds/{shortId} download).
import json

doc = json.load(open("download.json", encoding="utf-8"))
world = doc["data"]["world"]
add = json.load(open("first-world.json", encoding="utf-8"))

world["title"] = add["title"]
world["description"] = add["description"]
state, new = world["initialGameState"], add["initialGameState"]
state["narratorStyle"] = new["narratorStyle"]
state["storySettings"].update(new["storySettings"])
state["entities"].update(new["entities"])

with open("world.json", "w", encoding="utf-8") as f:
    json.dump(world, f, indent=2, ensure_ascii=False)
```

## Where to go next

- Grow the map: [Places](places.md), [Region maps](region-maps.md), [Realms](realms.md).
- Bring people to life: [NPC records](npc-records.md), [Factions, NPC types, lore and relationships](factions-and-lore.md).
- Shape the start: [Story starts](story-starts.md), [Character creation](character-creation.md), [Designing traits](designing-traits.md).
- Add goals: [Quests and story arcs](quests-and-arcs.md), [Items](items.md).
- More triggers: [Trigger recipes](trigger-recipes.md), [Trigger phases](trigger-phases.md), the [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html).
- Save and ship: [Building and saving a world](save-a-world.md), [Saving and publishing safely](safe-saves.md), [Before you publish](publish-checklist.md).
- Build with an agent: [Building a world with an AI agent](building-with-an-ai-agent.md).
- When something breaks: [Troubleshooting](troubleshooting.md), [Validator messages](https://dsar-voyage.github.io/Backup-wiki-Voyage/messages.html).

## Summary

- Start from a fresh `GET /worlds/{shortId}` on production, keep the `ETag`, and keep every record you did not add.
- Add records under 8-character ids, link them by id, give each area its location in `Area.parentLocation` (v39; in v38 the location listed it in `areas`), and give every world definition `"Template": {}`.
- Check with the [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html), then `POST /validate` at draft and publish. Read the warnings, not only `valid`.
- Save with `PUT` and `If-Match`, download again and count your records.
- Test in a new game, and check the opening, a keyword turn, the narrator style, private chat and the map.
- All three branches use the v39 place layout (production since December 15, 2026); use the places from step 3's v39 section. Story starts and triggers keep their names in `Name`.

**Read more:** [Building and saving a world](save-a-world.md), [Working with the v38 entity format](v38-entities.md), [Story starts](story-starts.md), [Trigger recipes](trigger-recipes.md), [Before you publish](publish-checklist.md), [Troubleshooting](troubleshooting.md).
