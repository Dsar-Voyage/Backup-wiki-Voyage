# Record `TriggerDefinition` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## TriggerDefinition

### What it is

A trigger is a rule: when its conditions hold, its effects run. Triggers read the story, the action or the game state and push story notes to the narrator or change state (quests, items, NPCs, places, flags). Optional scripts can decide and push effects in code. [official]

### Where it lives

- Entity with a `TriggerDefinition` component plus `Template` (world definition; replaces the old `triggerDefinitions`). 2,117 surveyed. Same on all branches. [survey]
- Conditions and effects are typed objects; the lists are in the wiki's trigger condition list and trigger effect list. `QuestTrigger` shares the lists (`QuestTrigger` record). [official]
- List order is the `Order` component (`Order` record). [official]
### Fields

- <a id="f-record-TriggerDefinition-conditions"></a>`conditions` (array; required [validator]; seen in 2,248 surveyed records [survey])
- <a id="f-record-TriggerDefinition-effects"></a>`effects` (array; required [validator]; seen in 2,248 surveyed records [survey])
- <a id="f-record-TriggerDefinition-phase"></a>`phase` (string; optional; seen in 299 surveyed records [survey])
- <a id="f-record-TriggerDefinition-recurring"></a>`recurring` (boolean; optional; seen in 2,248 surveyed records [survey])
- <a id="f-record-TriggerDefinition-scope"></a>`scope` (string; optional; seen in 299 surveyed records [survey])
- <a id="f-record-TriggerDefinition-script"></a>`script` (string; optional; seen in 1,306 surveyed records [survey])
- Required companion components: TriggerDefinition requires Name. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "trig0001": {
  "id": "trig0001",
  "components": {
   "TriggerDefinition": {
    "conditions": [
     {
      "type": "story",
      "query": "The player enters the Lantern Inn"
     }
    ],
    "effects": [
     {
      "type": "story",
      "instruction": "Mara greets the player by the fire."
     }
    ]
   },
   "Template": {},
   "Name": {
    "name": "Inn welcome"
   }
  }
 }
}
```

### Shape

Other limits (validator, publish only): one trigger record 10,000 characters (`game-state.limit.trigger-size`); a `story` effect `instruction` or `story` condition `query` 1,000 characters; `write-string` `value` 98 characters of text. An empty trigger fails `game-state.invariant.trigger-malformed` ("missing conditions or effects"). [validator 2026-12-26]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-26): [validator 2026-12-26]

```json
"trig0001": {
  "id": "trig0001",
  "components": {
    "TriggerDefinition": {
      "conditions": [ { "type": "story", "query": "The player enters the Lantern Inn" } ],
      "effects": [ { "type": "story", "instruction": "Mara greets the player by the fire." } ]
    },
    "Name": { "name": "Inn welcome" },
    "Template": {}
  }
}
```

### How it works in play

The layout itself is not tested in play: all play below is from v38, where these were flat fields. [tested prod v38 2026-12-09] [retest due]

Live play (private production test world, v38, Dec 8-9, 2026, plus 25-tester rounds Sep-Dec 2026): [tested prod v38 2026-12-09] [retest due]

- Two phases: triggers with an `action`, `action-text` or `action-success-level` condition run in PLANNING (story effects reach the narrator the same turn); all others run in STATE (story notes arrive next turn). [tested prod v38 2026-12-09] [retest due]
- Within a phase triggers ran in list (`Order`) order: `Order` 1, 2, 3 ran 1, 2, 3 on two turns. [tested prod v38 2026-12-09] [retest due]
- A typed `write-boolean` is not seen by other triggers' conditions the same turn; a flag set by a script-based dispatcher did chain; script `storage` is shared (a state-phase value was read by planning triggers next turn); a planning-phase script read `story-text` as empty. [tested prod v38 2026-12-09] [retest due]
- Five 150 ms planning-phase scripts: 3 finished, the 4th timed out, the 5th was skipped with a "Trigger scripts (planning): 1 failed, 1 skipped (timeout)" warning; their typed effects still applied. Budget is about 500 ms per phase per tick. [validator 2026-12-26]
- A bare top-level `return` in a script never ran (431 of 436 scripts in one large world, Oct 2026); wrap in `(function () { ... })();`. [tested 2026-10] [retest due]
- A trigger that pushed 11 effects applied 10. [tested prod v38 2026-12-09] [retest due]
- `npc-region`, `npc-realm`, `npc-type` conditions matched ids only; `skill-value` >= 0 matched an untrained skill. [tested prod v38 2026-12-09] [retest due]
- On travel turns, planning conditions were checked before the engine traveled and planning scripts ran after it (Nov 2026). [tested 2026-11] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `scope` accepts only `player` and `party` at draft (`game`, `everyone` and 5 error "Expecting one of: party, player"). What `party` changes needs more than one player. [validator 2026-12-09]

### Pitfalls

- **Prod is stricter than beta and alpha.** On prod (revision 24) a trigger without its name component, or in the old layout, fails: `game-state.entity.invariant`, "TriggerDefinition requires Name.". On beta (revision 30) and alpha (revision 32) both validate, the old field with only an unknown-field warning, so a name can be lost without an error. [validator 2026-12-26]
- `action-success-level` cannot share a trigger with `story` or `story-text`: error `game-state.invariant.trigger-action-success-level-story`. [validator 2026-12-26]
- Typed effects still apply when the script is skipped, and a one-time trigger may still be used up. Push conditional effects from the script and leave typed effects empty. [tested prod v38 2026-12-09] [retest due]
- The 5-condition and size limits pass the draft and fail at publish. Keep drafts within them. [validator 2026-12-26]
- New records get generated ids in v38; add or check them only through typed triggers, never by a hard-coded id in a script. [tested prod v38 2026-12-09] [retest due]
- Do not name a trigger `constructor`, `toString` or `__proto__` on branches without the Alpha Nov 13 fix. [tested alpha]
- Wrong ids in effects and conditions are warnings, not errors. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Layout: all three branches use this layout: prod at compatibility revision 24, beta at 30, alpha at 32 (checked 2026-12-26). The 5-condition publish limit gave the same answer again. [validator 2026-12-26]
- Alpha notes (untested): script-failure warnings (Oct 21), `perCharacter: true` in `check()` for multiplayer (Nov 18), trigger counts persist across reloads (Nov 13), story-based quest checks timing (Dec 7). [validator 2026-12-26]

Evidence:
- Validator: empty TriggerDefinition, limit probes (conditions, size, text), `action-success-level` combo, Dec 8, 2026, all branches; survey 2,117 triggers.
- Live play: private production test world, engine v38, Dec 8-9, 2026; Oct-Dec 2026 logs (trigger-phases, trigger-scripts, script-kills articles).
- Patch notes: Alpha Sep 2, Oct 21, Nov 13, Nov 18; Prod Sep 14, Oct 26, Nov 19.
- `POST /validate`, Dec 26, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1226.py` and its per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC (component list per record type).

Key rule: Template. Add `"Template": {}` to every world-definition record you create. The validator rejects Arc, NarrativeEvent, Quest, QuestTrigger and Trait without it (`game-state.invariant.unowned-entity`, draft and publish, prod, 2026-12-26). Ability, GameMode, ItemDefinition, NPCType, PremadeCharacter, Resource, Skill, StoryStart, TraitCategory, TriggerDefinition and WorldVoice passed without it, but the blank world and the starter world carry it on all of them. [validator]
