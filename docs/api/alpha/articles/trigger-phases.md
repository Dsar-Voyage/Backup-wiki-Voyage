---
title: "Trigger phases and same-turn order"
section: engine
branches: [prod, beta, alpha]
verified: 2027-01-02
evidence:
  - "Validator and live play, Sep-Dec 2026 (25-tester rounds on one event chain)"
  - "Trigger logs showing state-phase moves arriving the next turn, Dec 2026"
  - "Validator condition probe (conditions.json) on prod, beta and alpha, 2026-12-08: npc-in-scene, npc-region, npc-realm, npc-type, skill-value, action-success-level and npc-relationship-stage accepted"
  - "POST /validate of an action-success-level trigger on the starter world, draft and publish, prod, beta and alpha, 2026-12-08: valid; combined with a story condition it is error trigger-action-success-level-story"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Sep 2), Production (Sep 14, 2026)"
  - "Live play evidence comes from prod and beta worlds; alpha is covered by validation only"
  - "Live play logs, Nov 2026: on travel turns, planning conditions were checked before the engine traveled and planning scripts ran after"
  - "Test worlds before v38, 2026: a derived value lagged a tick when its trigger was listed before the trigger that changed the source; scripts listed last were skipped on busy turns"
  - "v38 test worlds, Dec 2026: npc-in-scene read from script check() is keyed by NPC id (generated NPCs get random 8-character ids); engine placements of story-named NPCs landed after state-phase triggers"
  - "Test rounds, Nov-Dec 2026: a typed write-boolean was not seen by other triggers' conditions the same turn; a flag set by a script-based dispatcher did chain within the turn; a value a state-phase script saved in storage was read by planning-phase triggers the next turn; a planning-phase script read story-text as empty"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: triggers with Order 1-3 ran 1, 2, 3 on two turns and passed a storage value from script to script; npc-region, npc-realm and npc-type matched ids, never names; skill-value >= 0 matched an untrained skill, >= 99 did not"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: typed number, string, array, relationship, known, time-of-day, party and moveTo writes were unseen by same-turn conditions; never-written keys read as 0, empty string and empty list; tick-0 and story-start triggers fired at the opening in the state phase only; a script read the previous script's storage write the same turn"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-30, nothing saved: broken, flagged and working regex values on all 17 condition types that take regex, draft and publish; empty values on the five npc- id conditions (draft)"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-30, nothing saved: every id and key field of the probed trigger conditions and effects emptied in turn, 74 fields, draft and publish"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31 UTC, nothing saved: empty and space-only query in story and action conditions and instruction in a story effect, draft and publish; pairs of story, story-text, action, action-text and action-success-level conditions on one trigger"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31, nothing saved: write-boolean effects with set and toggle, with and without a value, draft and publish"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2027-01-01, draft and publish, nothing saved: quest-next-step-set and party-next-step-set with empty and space-only text"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2027-01-02, nothing saved: music-track-set with an empty trackId, known-entity and location-hidden set without a value, and empty ids in the item, place and event effects"
summary: "Voyage runs triggers in two phases: the PLANNING phase and the STATE phase."
---
Voyage runs triggers in two phases: the PLANNING phase and the STATE phase. Knowing which phase a trigger uses, and the order of events within a turn, helps your story effects, flags, movement triggers, and resource clamps work as you expect.

## Planning phase vs. state phase

A trigger's phase controls when its output reaches the narrator.

| Phase | Triggers that run here | When output reaches the narrator |
| --- | --- | --- |
| PLANNING | Triggers with an `action`, `action-text`, or `action-success-level` condition | Same turn (story effects) |
| STATE | All other triggers (run after the turn) | Following turn (story notes) |

If you have a mechanical trigger that needs to run in the planning phase instead of the state phase, move it into planning with:

```
phase: "planning"
```

The `phase` field takes `planning` or `state` ([Alpha, September 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1544874259526983750)).

### The action-success-level condition

[`action-success-level`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-action-success-level) reacts to the player's [skill-check outcome](skill-checks.md#reacting-to-the-tier-action-success-level). It is named in the [Alpha, September 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1544874259526983750) notes and reached prod on [September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568). The validator condition probe accepts it on all three branches, and a direct check did too: on 2026-12-08, a trigger with `{ "type": "action-success-level", "operator": "equals", "value": "Critical Success" }` and a `story` effect validated at draft and publish on prod, beta and alpha.

You cannot put it on the same trigger as a `story` or `story-text` condition. That is an error on all three branches:

```text
game-state.invariant.trigger-action-success-level-story: Trigger "<trigger id>" cannot combine action-success-level with story or story-text. Put the story check on a separate trigger.
```

The value is a tier name. Tier names, operators and warnings are in [Skill checks](skill-checks.md).

## Same-turn order and resource clamps

Within a turn, movement, triggers, and narrator resource changes happen in this order:

1. **Player movement**: The engine applies the player's own movement before triggers run. On travel turns the logs showed a split: planning-phase conditions were checked before the engine traveled, and planning-phase scripts ran after it (November 2026).
2. **PLANNING phase triggers**: Triggers in the planning phase run, so their story effects reach the narrator on the same turn.
3. **STATE phase triggers**: All other triggers run after the turn, and their story notes reach the following turn.
4. **AI-driven resource changes**: Changes the narrator applies, such as a strain or mana cost, land after state-phase triggers. Resource records are covered in [Levels, XP, abilities and resources](progression.md#resources).

Because AI-driven resource changes land after state-phase triggers, a clamp on that resource has to run in the planning phase of the next turn.

## Sharing values between triggers in the same turn

Whether a value written by one trigger is available to other triggers in the same turn depends on how you write it. This is what our test rounds showed:

- **Typed `write-boolean`**: A flag written by one trigger with a typed `write-boolean` effect is not visible to other triggers' conditions in the same turn.
- **A script-set flag**: A flag set by a script-based dispatcher trigger did chain to other triggers within the same turn.
- **Script `storage`**: `storage` is shared across triggers. A value a state-phase script saved was read by planning-phase triggers on the next turn.
- **`story-text` in planning**: A planning-phase script read `story-text` as empty. Anything that must see the narration belongs in the state phase.
- **Every typed write, round 6 (December 2026, prod)**: the same held for typed `write-number`, `write-string` and `write-array`, and for the `npc-relationship`, `known-entity`, `time-of-day`, `npc-in-party` and `npc-placement` `moveTo` effects: a condition in the same turn saw the old value, and the next turn saw the new one. A script listed last in the phase read the typed writes as not yet set.
- **Keys never written**: `read-number` `equals` 0, `read-string` `equals` `""` and `read-array` `notContains` all matched a key that was never written.
- **The opening turn**: state-phase triggers on `game-tick` `equals` 0 and on `story-start` (by id) fired at the opening. A planning-phase twin of the tick-0 trigger did not.

- **List order within a phase**: Triggers in one phase ran in the order the world lists them. A value derived by a trigger listed before the trigger that changed its source lagged one tick, and on busy turns the scripts listed last were the ones skipped (both seen before v38). In v38 the list order is each record's `Order` component; see [Working with the v38 entity format](v38-entities.md#ordering-records). In a December 2026 v38 test, three planning-phase triggers given `Order` 1, 2 and 3 (placed in the file in the reverse order) ran 1, 2, 3 on two separate turns. The server had renumbered `Order` on save and stored the records in that order, so list order and `Order` agreed.

In the same test, each of the three scripts appended a letter to one `storage` value, and each saw the letters the earlier ones wrote: the value read B, then BC, then BCA. In round 6, a second script (Order 2) read a value the first script had just written to `storage`, the same turn. Earlier, one script-to-script handoff in the same phase failed ([Trigger scripts](trigger-scripts.md#effect-cap-per-trigger)), so check a same-phase handoff in play before you rely on it.

> **Warning**: Do not gate follow-up triggers on a typed `write-boolean` flag written by a starter trigger in the same turn. To other triggers' conditions, that flag is still false. Gate follow-up triggers on the same conditions as the starter trigger instead.

## Movement triggers and travel intent

Because the engine applies the player's own movement before triggers run, keep these two behaviors in mind:

- A trigger keyed on `party-area` equal to the old area misses when the player's action walks elsewhere. Key one-shot moves on `party-location` instead.
- When the player says "I leave", Voyage's own travel intent may pick a different neighboring area than your trigger expected.

To check where an NPC is rather than where the party is, the validator also accepts [`npc-in-scene`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-in-scene), [`npc-region`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-region), [`npc-realm`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-realm) and [`npc-type`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-type) on all three branches, and [`skill-value`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-skill-value) checks a skill level. Of these, only `npc-in-scene` has been used in our tests, read from scripts with `check()` on v38 test worlds (December 2026):

- The scene is keyed by NPC id. People the game generates during play get random 8-character ids, so a script that looks for them by name misses them.
- The engine's own placements of NPCs the story names land after the state-phase triggers. A state-phase check right after the story saw none of the stray NPCs that testers saw on screen (0 in 4 turns); only the next turn's planning-phase triggers could react to them.

A December 2026 v38 test checked the other four on an NPC standing in the starting location:

- `npc-region`, `npc-realm` and `npc-type` matched when the value was the record's id (`regn0001`, `realm001`, `ntyp0001`). The NPC record has no region or realm field, so the engine works them out from the NPC's location.
- The same three with a name as the value ("Saltmarsh Coast") never matched. The validator warns about a name value with `invalid-reference`. Use ids.
- A wrong-region control never matched.
- `skill-value` with `athletics` `greaterThanOrEqual` 0 matched, even though the player had not trained athletics; `greaterThanOrEqual` 99 did not.

If an NPC is placed but missing from the scene, see [When a party member or companion is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html).

## Patterns in conditions

Seventeen condition types take the operator `regex`, among them `action-text`, `story-text`, `read-string`, `time-of-day`, `quest-status` and the `party-` and `npc-` place conditions. Three things to know before you use it:

- **The validator does not check the pattern.** On December 30, 2026, a value of `([`, which is not a valid pattern, passed the draft and publish stages on production and alpha with no error or warning, on all 17 types. `(?i)inn` and `/inn/i` passed too. What the game does with a broken pattern is untested. The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) warns about patterns that do not compile.
- **Place and type conditions compare ids.** A pattern such as `^(loc00001|loc00002)$` validates with no warning, while a name used with `equals` or `contains` draws `invalid-reference`. In play, patterns have matched a time of day, a quest status and a relationship stage; a pattern over ids has not been tested yet.
- **A pattern can hold 98 characters.** That is the limit for any text `value`, a backslash counts as 2, and only the publish stage checks it. See [Text values in triggers](limits.md#text-values-in-triggers).

## Empty ids

The validator reports an id that is not in your world (`invalid-reference`), but not an id you left empty. On December 30, 2026, we emptied each id and key field in the trigger conditions and effects we have working examples for, one at a time, on production and alpha:

- **Conditions:** every one passed the draft and publish stages with no error or warning. That covers `npc`, `item`, `skill`, `resource`, `entity`, `questId`, `eventId` and `key`, and the `value` of the place, trait and quest conditions.
- **Effects:** nearly all passed the same way. The exception is `npc-placement` with `moveTo`: an empty `location` or `area` is an error (`game-state.invariant.trigger-npc-placement`).

Blank text passes too. On December 31, a `story` or `action` condition with an empty `query`, and a `story` effect with an empty `instruction`, passed both stages on production and alpha with no message. So did text made of one space. On January 1, 2027, the `text` of `quest-next-step-set` and `party-next-step-set` behaved the same way. A `write-boolean` effect with the `set` operator and no `value` passed as well; `toggle` needs none. So did [`known-entity`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-known-entity) and [`location-hidden`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-location-hidden) with `set` and no `value`, and `music-track-set` with an empty `trackId` (January 2, 2027, production and alpha).

What the game does with an empty id, blank text or a missing flag value is untested. The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) lists them, so you can fill them in before you save.

## Summary

- Triggers with an `action`, `action-text`, or `action-success-level` condition run in the PLANNING phase (same-turn story effects). All other triggers run in the STATE phase after the turn (next-turn story notes), unless you move a mechanical trigger with `phase: "planning"`.
- `action-success-level` validated on all three branches; it cannot share a trigger with a `story` or `story-text` condition.
- A typed `write-boolean` is not visible to other triggers' conditions in the same turn, so gate follow-up triggers on the starter's conditions. A script-set flag did chain within the turn, and script `storage` is shared across triggers (a state-phase value was read by planning triggers the next turn). Planning-phase scripts see `story-text` as empty.
- Within a phase, triggers ran in the order the world lists them (seen before v38; in v38 that order is the `Order` component).
- Player movement runs before triggers, so key one-shot moves on `party-location` instead of checking `party-area` against the old area.
- When the player says "I leave", Voyage's own travel intent may pick a different neighboring area than your trigger expected.
- AI-driven resource changes land after state-phase triggers, so run a clamp on that resource in the planning phase of the next turn.

**Read more:** [Trigger scripts](trigger-scripts.md), [Trigger recipes](trigger-recipes.md), [Skill checks](skill-checks.md), [Narrative events](narrative-events.md), [Levels, XP, abilities and resources](progression.md), [The scene strip and NPC placement](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).
