---
title: "Advanced narrator techniques"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "Marker tests on a private production test world (engine v38), round 3, Dec 9, 2026: a new generateStory section's marker appeared in 5 of 13 replies; an unknown task's marker never appeared"
  - "Test worlds, Sep-Dec 2026: game-mode text overriding a world-wide rule; a standing story rule beating a contradicting trigger note; record wording beating a narrator rule (a pet name on 12 of 14 turns, then 0 of 14 after it was removed from about 165 records); region text beating an encounter rule; a rule at the end of the story instructions holding better than the same rule in the middle"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: npc-region, npc-realm and npc-type conditions matched ids, never names; a time-of-day trigger fired every matching turn wherever the party was"
  - "Live play on a private alpha test world, Dec 9, 2026: NPCs created in play took levels from the region's and the location's level range (7 and 40)"
  - "properName test: 3 of 3 live runs with no duplicate NPC, Nov 2026"
  - "Our own POST /validate runs on the starter world, draft and publish, prod, beta and alpha, 2026-12-09: the routing triggers on this page"
  - "Voyage patch notes stored verbatim in this wiki's changelog, linked where used"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: the party-realm condition matched ids; with newSkillGenerationEnabled false only authored skills were offered"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), long world instructions no longer lose middle sections"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "Steering the narrator past the basics: which instruction wins when two disagree, routing rules by place, realm and time, limiting what the game invents, and which popular tricks are still untested."
---
The basic guides cover where instructions go and how to word them. This page is about the harder cases: two instructions that disagree, rules that should apply only in one place, and keeping the game from inventing things your world doesn't allow. Each technique is marked with how much evidence it has. Where we have none, the page says so instead of guessing.

Start with [Writing the AI task instructions](writing-ai-instructions.md), [Narrator instructions and NPC intents](narrator-and-intents.md) and [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html) if you haven't.

## Which instruction wins

The narrator reads text from many places at once. When two of them disagree, these are the outcomes we have seen:

| Conflict | What won | Evidence |
| --- | --- | --- |
| A game mode's text vs a world-wide rule | The mode's text. NPCs kept attacking because every mode's `npcIntentInstructions` told them to, despite a world-wide cap. | One test world. See [Game modes](game-modes.md#mode-text-overrides-your-world-wide-rules). |
| A standing `generateStory` rule vs a trigger's story note | The standing rule. | Our test worlds |
| An NPC record's wording vs a narrator rule | The record. A pet name written in records showed up on 12 of 14 turns despite a rule against repetition; after it was removed from about 165 records, 0 of 14. | December 2026 |
| A region's description vs an encounter rule | The region. A region described as dangerous got local trouble even when an encounter rule said otherwise. | September 2026 |
| A fixed NPC record vs a per-turn note | The record. Private chat reads the record but not storage or trigger notes. | See [NPC records](npc-records.md) |

What this means in practice:

- **Put the exception where the rule is.** If a standing rule has an exception, write the exception into the standing rule. A trigger note that contradicts it will lose.
- **Check the most specific text first.** When NPCs or the narrator ignore a world-wide rule, read every game mode's text and the records involved before you rewrite the rule.
- **Describe habits, don't name tokens.** A word written into a record gets repeated. See [Record wording beats narrator rules](narrator-and-intents.md#record-wording-beats-narrator-rules).

### Position and headers

In one December 2026 run series, a rule at the end of the story instructions held better than the same rule in the middle. That is one observation, not a law. Voyage fixed long world instructions losing middle sections before they reach the AI on alpha ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)), beta ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)) and production ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)), but very long text can still be shortened.

**Override headers are not yet tested.** Some creators open a section with a header such as "PRIORITY" or "OVERRIDE" so the model treats it as more important. We have no test showing that a header changes how often a rule is followed. Section names in `aiInstructions` are free text, and a new `generateStory` section was read (its marker showed in 5 of 13 replies), but we did not compare header wording. If you try one, use the [marker method](writing-ai-instructions.md#how-to-test-one-of-your-sections) with and without the header, and count.

## Routing rules by place, realm and time

There is no instructions field on a realm, region or location, so rules that apply in one place come from two sources: the place's own description, and triggers that add a story note while the party is there.

### Story notes from triggers (tested pieces)

A trigger with a `party-location`, `party-region` or `party-realm` condition and a `story` effect adds a note on every turn the party is in that place. These two triggers validated at draft and publish on prod, beta and alpha, added to the starter world:

```json
"trig0301": {
  "id": "trig0301",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "party-region", "operator": "equals", "value": "regn0001" }
      ],
      "effects": [
        { "type": "story", "instruction": "On the Saltmarsh Coast the tide decides travel: the mudflats flood at night and the causeway is under water." }
      ]
    },
    "Name": { "name": "Coast rules" },
    "Template": {}
  }
},
"trig0302": {
  "id": "trig0302",
  "components": {
    "TriggerDefinition": {
      "recurring": true,
      "conditions": [
        { "type": "party-location", "operator": "equals", "value": "loc00001" },
        { "type": "time-of-day", "operator": "equals", "value": "night" }
      ],
      "effects": [
        { "type": "story", "instruction": "At night Gullhaven's inn is crowded with sailors and the innkeeper keeps the back door barred." }
      ]
    },
    "Name": { "name": "Inn after dark" },
    "Template": {}
  }
}
```

What we know about the pieces:

- **Use ids.** In December 2026 play, place and type conditions on NPCs (`npc-region`, `npc-realm`, `npc-type`) matched ids and never names. A realm name in `party-realm` drew `invalid-reference` on all three branches. See [Trigger phases](trigger-phases.md).
- **Recurring notes fire every matching turn.** A time-of-day trigger fired on every matching turn, wherever the party was. Each note counts toward the turn's trigger budget ([Limits](limits.md#triggers-and-scripts)).
- **Notes lose to standing rules.** Use the note for facts about the place, not to overturn a world-wide rule (see the table above).
- **Phrase notes as background facts.** Dialogue-style rules and example values leak into the story ([Getting reliable behavior](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html#writing-notes-that-do-not-leak)).
- `party-realm` matched the realm's id in play (round 6, December 2026); the effect alone does not move the party into the realm's regions. See [Realms](realms.md#different-rules-in-each-realm).

### Routing inside the instruction text (not yet tested)

The other way is to write the branching into `generateStory` itself: "In the Far Reach, there is no sun." We have not tested whether the narrator applies such a rule only in the named place, or how reliably. The trigger form above is the one with evidence.

### Per mode

A game mode's `instructions` and `npcIntentInstructions` apply while that mode is active (agent guide), and they won over a world-wide rule in our test. A mode is a whole-game switch picked at the start, so use it for play styles, not for places. See [Game modes and difficulty](game-modes.md).

## Limiting what the game invents

Voyage creates NPCs, places, regions, skills and items as the story needs them. Some settings and fields narrow that.

| Control | What it does | Evidence |
| --- | --- | --- |
| `skillSettings.newSkillGenerationEnabled: false` | Stops new skills, so characters keep the world's skills | Notes ([Beta, June 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1512601707299733554)); in our round 6 games only the world's own skills were offered (a light check) |
| NPC level ranges on regions and locations | NPCs created in play take a level from the range | Tested on alpha: NPCs created in a region set to 7-9 and a location set to 40-42 came in at 7 and 40 ([Beta, May 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1504211243676733490)) |
| `properName` on an NPC | Stops a duplicate NPC when the story uses the real name behind a title | 3 of 3 runs ([NPC records](npc-records.md#names-aliases-and-story-notes)) |
| `npc-placement` effect | Puts a named NPC you wrote into the scene, instead of hoping the story names them | Tested on v38 ([The scene strip](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html)) |
| `nameFilterSettings` | Replaces overused generated names | Notes only ([Generation settings](generation-settings.md#name-filter-and-random-names)) |
| Archetypes and author seeds | The material generated NPCs, places and regions draw on | Default text and notes only ([Generation settings](generation-settings.md#authorseeds-and-the-three-archetype-maps)) |
| `locationSettings.newRegionGenerationEnabled` | The name suggests it stops new regions | No source describes it; not tested |
| `locationSettings.encountersEnabled: false` | Stops travel encounters | Tested, September 2026 |

**Restricted spawn lists are not yet tested.** A popular technique is a rule in `generateStory` or `generateNewNPC` such as "only these characters may appear; never invent new named people". We have no test of how well the narrator keeps to such a list. What we do know points the other way for names: the engine creates an NPC record when the story names someone new, and `properName` was what stopped duplicates. If you need a closed cast, give each allowed NPC a record with the right `properName`, put them in scenes with `npc-placement`, and count new NPC cards over a dozen turns to see whether a list rule helps.

## A fixed opening

To control the very first scene, a story start can carry an authored opening that replaces the generated one. The validator rules and what we saw in play are in [Story starts and openings](story-starts.md#fixed-openings). For every other start, the `generateInitialStart` task's `custom` section is where rules for openings go; its effect in play is still untested ([Writing the AI task instructions](writing-ai-instructions.md#generateinitialstart)).

## How many checks a turn can run

Triggers whose conditions the AI judges, such as a [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story) condition, count as semantic in the validator, and a world can hold 500 of them at publish ([Limits](limits.md#world-size)). We found no patch note that states a per-turn budget for those checks, and we have not measured one. The only per-turn rule in the notes is on alpha: story-based quest checks wait until the quest is accepted and "run at most once per turn" ([Alpha, December 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1579652217672040462)). Until a per-turn limit is documented, keep semantic triggers for moments that need judgment, and use mechanical conditions (place, time, flags) for everything else.

## Not yet tested

- Priority or override headers, and whether they change how often a rule is followed.
- Place-conditional rules written inside `generateStory`.
- `party-realm` as a routing condition in play.
- A closed list of allowed NPCs in instruction text.
- `newSkillGenerationEnabled` and `newRegionGenerationEnabled` in play.
- A per-turn budget for semantic checks, and which condition types count as semantic besides `story`.

## Summary

- When instructions disagree, the more specific text won in our tests: game mode over world-wide rules, records over narrator rules, standing rules over trigger notes.
- For place-specific rules, use a recurring trigger with a `party-location`, `party-region` or `party-realm` condition (by id) and a `story` note. Writing the branching into the story text is untested.
- To narrow what the game invents, use level ranges, `properName`, `npc-placement`, the name filter and the generation switches. Spawn lists in instruction text are untested.
- Override headers have no evidence yet. Test any of these with markers and counts before relying on them.

**Read more:** [Writing the AI task instructions](writing-ai-instructions.md), [Narrator instructions and NPC intents](narrator-and-intents.md), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html), [Trigger recipes](trigger-recipes.md), [Generation settings](generation-settings.md).
