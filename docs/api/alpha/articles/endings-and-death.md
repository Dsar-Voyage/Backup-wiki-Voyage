---
title: "Endings, death and permadeath"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-23
evidence:
  - "Blank-world defaults for initialGameState.endGame, initialGameState.death and the health Resource, prod, beta and alpha, fetched 2026-12-08"
  - "Validator effect lists for win-game, lose-game, end-game and game-over, each branch, 2026-12-08"
  - "POST /validate probes on the starter world at the draft and publish stages, prod, beta and alpha, 2026-12-08: four ending triggers, a QuestTrigger and an onCompleteEffects ending, bad endScope and othersOutcome values, endGame and death variants"
  - "Field survey of 2 real worlds per branch (endGame and death settings)"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Aug 25, Sep 28, Oct 12, Oct 19, Oct 23, Dec 2, Dec 5), Beta (May 7, May 21, Jul 20, Sep 25, Nov 30), Alpha (Jul 15, Aug 19, Sep 23, Oct 16, Oct 21, Nov 30)"
  - "Live tests on test worlds: an ordered ally at 1 health, health deductions, native Subdued results (Nov-Dec 2026)"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: win-game, lose-game and end-game each used their own endGame instruction, ended the game with a banner and Play Again, and left the text box enabled"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: health set to 0 without permadeath: Near Death, Dying, Recover, then the next day at the inn with 28 of 80 health and the death instructions' closing line; no permadeath option at game setup"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: end-game with empty end instructions still closed with a short ending paragraph; after any ending the send button was disabled"
  - "Live play on a private production test world (engine v38), round 2, Dec 9, 2026: permadeath true: Near Death, Dying, Dead with only Continue buttons, a past-tense epilogue ending on the lose instructions' closing line, a 'You Lost' banner and a disabled text box"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: win-game in a quest's onCompleteEffects ended the game but closed on a generic line, not the win text's sentence; lose-game from a QuestTrigger ended the game on the lose sentence; a companion at 0 with no revive went Near Death then Dying and stayed behind when the party moved; an off-scene NPC set to 0 got no card; win instructions of 20,001 characters validated"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 10, 2026), NPCs brought back to life by the story return with at least 35% health; Beta (Dec 11, 2026), revived NPCs no longer stay dead"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), revived NPCs no longer stay dead"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
summary: "How a Voyage game ends: the endGame and death settings, the win-game, lose-game and end-game effects, permadeath, and what the notes and our tests say about downed and dead NPCs."
---
A Voyage game can end in two ways: a trigger fires an ending effect, or the party dies in a permadeath world. Two world settings shape the final text: `endGame` holds one instruction per kind of ending, and `death` turns permadeath on or off. This page covers both settings, the three ending effects, and what is known about death and defeat in play.

## The endGame setting

[`endGame`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/endGame.html) sits in `initialGameState` next to the other world settings. It holds three objects, one per outcome. Each has an `endCondition` and `instructions` for the narrator.

| Key | `endCondition` | Blank-world `instructions` (summary) |
| --- | --- | --- |
| `win` | `"win"` | A satisfying victory that celebrates what the party did and resolves the major stakes |
| `lose` | `"lose"` | A meaningful failure that makes the consequences clear and still gives closure |
| `end` | `"end"` | A neutral ending that closes the adventure gracefully |

The validator checks this setting strictly. On prod, beta and alpha, at both the draft and publish stages:

| What we sent | Result |
| --- | --- |
| All three objects with your own instructions | Valid |
| All three objects with empty `instructions` strings | Valid |
| `lose` left out | Error `game-state.schema.invalid-value`: ``Expecting { endCondition: "lose", instructions: string } at 0.endGame.lose`` |
| `win` with `endCondition: "lose"` | Error `game-state.schema.invalid-value`: ``Expecting "win" at 0.endGame.win.endCondition`` |
| The whole `endGame` setting left out | Error `game-state.schema.invalid-value` |

Keep all three objects, and keep each `endCondition` equal to its key. Both surveyed worlds on each branch carried all three. Empty instructions pass the validator. In a December 2026 prod test with empty `end` instructions, the narrator still closed the game with a short, generic ending paragraph; see [The ending effects](#the-ending-effects) below.

## The death setting

[`death`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/death.html) has two required fields:

| Field | Type | Blank-world value |
| --- | --- | --- |
| `permadeath` | boolean | `false` |
| `instructions` | string | The character is knocked out instead of dying, wakes healed the next day in a nearby city with the party, memories and items intact, and the adventure goes on from there |

Leaving out `instructions` fails with ``Expecting string at 0.death.instructions``, and leaving out the whole setting fails too. An extra field such as `resurrectionInstructions` only draws the warning `game-state.schema.unknown-field` ("may have no effect"). All three branches answered the same way.

**What `instructions` is for.** Studio now labels `death.instructions` "Resurrection instructions". The notes say this text guides successful revivals and the party's final ending in permadeath games, not ordinary injury or death scenes ([Alpha, September 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1552452221453737997), [Beta, September 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1553182215486050366), [Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). The knockout text became the default for new worlds in October; existing worlds keep the text they saved ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953)).

**The health resource carries death rules too.** The blank world's `health` [Resource](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/records/Resource.html) (`isHealth: true`) has `usageInstructions` that say, among other things:

- positive healing clears Near Death or Dying;
- in non-permadeath games, explicit healing from an NPC, player action, item, spell or story event can revive a Dead character, but passive recharge and ordinary rest cannot;
- in permadeath games, a Dead character cannot be revived;
- Recover and Revive restore 35% of maximum health.

If you rewrite that text, keep the death rules your world needs. In our tests, health losses followed the health resource's `usageInstructions` (including its "Don't Deduct Health When" list), not the wording of the action-resolution instructions (`generateActionInfo`), and a narrated injury counted as a deduction. See [How damage and healing are calculated](combat-damage.md) for the numbers.

### What happens at 0 health

In a December 2026 prod test, a trigger set the player's health to 0 in a world with `permadeath` false. The game did not end:

1. The character was marked Near Death. A card read "You Are Near Death" with a Continue button, and the action box was disabled.
2. Continue led to "You Are Dying" with a Recover button. Health was still 0 and the box stayed disabled.
3. Recover played a knockout scene. The story cut to the next morning at the inn, the day changed from 1 to 2, and health came back to 28 of 80, then 56 after the narration's own healing. The closing line that the `death` instructions asked for appeared in this scene.
4. After that, the player could type actions again.

**With `permadeath` true** (same test, a second game), the flow ended in death instead:

1. "You Are Near Death" with a Continue button.
2. "You Are Dying" with Continue again. No Recover button was offered.
3. The character was marked Dead. The narration described the death, then a past-tense epilogue ("passed away on the docks of Gullhaven, a quiet end…") about what the character left unfinished. Its last line was the closing sentence from the `lose` ending instructions.
4. A "You Lost" banner with Play Again appeared, and the text box was disabled and read-only.

Health stayed at 0 through all of it. The game setup still offered no permadeath choice to the player; the world setting alone decided it.

A [`player-resource`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-player-resource) condition on `health` with `lessThanOrEqual` 0 matched on the turn health reached 0. The narration did not need to describe a wound: the story said only that the character's legs gave way.

### Permadeath in the patch notes

We played one permadeath game; the flow is above. In December 2026 prod tests, with `permadeath` false and with it true, the game setup offered no permadeath choice: Customize Settings held only Difficulty (Very Easy, Easy, Medium as the default, Hard, Very Hard), Narration (Synced or Independent) and Narration Speed. The notes say:

- Near Death, Dying and Dead are consistent across combat, character details, narration, prompts and multiplayer. Recovery restores 35% health when allowed, and permanent party deaths receive a shared ending ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).
- Permadeath produces an AI-written denouement instead of a canned paragraph ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986); [Alpha, August 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1539765243918684195)).
- In solo permadeath worlds, the downed flow shows Continue at the right time, so the player moves on into the final death turn instead of recovering ([Beta, May 7](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1501987890274766938)).
- The recovery prompt appears in the story feed, and the input bar stays editable while dying or dead; revive narration focuses on the death or revival itself ([Beta, May 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1507098036038402221)).
- Same-turn damage and healing resolve as one total, which prevents incorrect revivals ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)).

Worlds can also set music for the `near-death`, `dying`, `dead` and `recovery` moments; see [Music and audio](music-and-audio.md).

## The ending effects

Three trigger effects end a game. The validator gives all three the same shape on prod, beta and alpha:

```
{ type: "win-game" | "lose-game" | "end-game" }
  & Partial<{ endScope: "game" | "players", othersOutcome: "won" | "lost" | "ended" }>
```

| Effect | Outcome |
| --- | --- |
| [`win-game`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-win-game) | Win |
| [`lose-game`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-lose-game) | Loss |
| [`end-game`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-end-game) | Neutral end |

Both extra fields are optional; the bare `{ "type": "win-game" }` validates. Any other value for `endScope` or `othersOutcome` fails with `game-state.schema.invalid-value`. There is no `game-over` effect.

The effects arrived with Studio's "End of Game Rules". The notes say that when an ending fires, the turn finishes, the final story text appears, gameplay input is locked, and Play Again starts a fresh room ([Beta, July 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1528853176541774045); [Alpha, July 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1527077397554528467)). The stored prod notes start in August, after this release, but prod's validator accepts all three effects. In a December 2026 prod test, each effect used its own instruction: `win-game` the `win` text, `lose-game` the `lose` text and `end-game` the `end` text. Each text asked for a different closing sentence, and in that test the sentence was the last line of the final story every time. A later test (round 6) broke the pattern once: a `win-game` fired from a quest's `onCompleteEffects` ended on a generic line ("The adventure reaches its victorious end.") instead of the sentence the `win` text asked for, so don't count on an exact closing line. The game then showed a banner ("You Won", "You Lost" or "The Game Is Over", each with "Click to play again") and a Play Again button, and the Abilities, Skills and Items buttons disappeared. After `end-game` the text box still took typing, but the send button was disabled and pressing Enter did nothing, so play is over in practice.

With the `end` instructions left empty (`""`), the ending still came: the narrator closed the scene with a short paragraph that read like a soft ending ("The morning, and the story, close on a good ring."), and the same banner followed. Empty text works, but it gives you no say over the last lines.

The ending effects validated in all three places that take effects:

- a `TriggerDefinition`;
- a `QuestTrigger`;
- a quest's `onCompleteEffects`.

**In play (round 6, December 2026, prod):** both less common places worked. A `win-game` in a quest's `onCompleteEffects` ended the game on the turn the quest completed ("You Won" banner, Play Again, a greyed-out action box). A `lose-game` in a `QuestTrigger` whose only condition was an action keyword ended the game the same turn, with the "You Lost" banner; its last line was the `lose` text's closing sentence, and the State Editor named the quest trigger under the party's End Game State. A length probe found no limit on the `win` instructions: 20,001 characters validated at draft and publish.

## Example triggers

These records validated with no errors or warnings at the draft and publish stages on prod, beta and alpha. They use the [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/build.html#starter), which holds the quest `ques0001`. Validation shows the records are well formed. It does not show how they play.

### Win when a quest completes

```json
{
  "trig0101": { "id": "trig0101", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [
      { "type": "quest-status", "questId": "ques0001", "operator": "equals", "value": "completed" }
    ],
    "effects": [
      { "type": "story", "instruction": "The whole town turns out on the docks to cheer the new nets." },
      { "type": "win-game" }
    ]
  }, "Name": { "name": "Win when Fresh Nets is done" }, "Template": {} } }
}
```

[`quests-completed`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-quests-completed) with `"operator": "contains", "value": "ques0001"` works in place of [`quest-status`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-quest-status). A shorter route also validated: put `{ "type": "win-game" }` in the quest's own `onCompleteEffects`. See [Quests and story arcs](quests-and-arcs.md) for how quests complete.

### Lose when health reaches 0

No condition reads the party's health as a whole: the validator rejects `player-health`, `player-health-percent` and `party-size`. [`player-resource`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-player-resource) with the blank world's `health` resource is the closest fit:

```json
{
  "trig0103": { "id": "trig0103", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [
      { "type": "player-resource", "resource": "health", "operator": "lessThanOrEqual", "value": 0 }
    ],
    "effects": [ { "type": "lose-game" } ]
  }, "Name": { "name": "Lose at zero health" }, "Template": {} } }
}
```

The `resource` value is the resource's id. A missing id, such as `stamina` on a blank world, only draws the warning `game-state.invariant.invalid-reference`. We have not tested whether this condition reads one player or each player, or how it interacts with the downed flow and the knockout text in `death.instructions`. For a real defeat rule, permadeath may be the better tool; test either one before you publish.

### End the game for the players only

```json
{
  "trig0104": { "id": "trig0104", "components": { "TriggerDefinition": {
    "recurring": false,
    "conditions": [
      { "type": "story", "query": "The player boards the last ferry out of Gullhaven for good." }
    ],
    "effects": [
      { "type": "end-game", "endScope": "players", "othersOutcome": "ended" }
    ]
  }, "Name": { "name": "Leave on the last ferry" }, "Template": {} } }
}
```

An [AI playtest](ai-playtests.md) can stop when a named trigger fires (`stopWhen` `trigger-fired`), so it can reach an ending trigger without you playing to the end.

## Multiplayer: endScope and othersOutcome

We never test multiplayer, so this section comes only from the validator and the notes. Which multiplayer choices belong to players and hosts is in [Game modes and difficulty](game-modes.md#what-players-and-hosts-choose).

- `endScope` takes `game` or `players`. The notes say `endScope: game` ends the whole game.
- `othersOutcome` takes `won`, `lost` or `ended`. The notes say `othersOutcome: ended` gives everyone else in multiplayer a neutral ending instead of winning ([Beta, July 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1528853176541774045)).

Our sources don't say which players `players` covers, or what `endScope` defaults to when it is left out. For `othersOutcome`, the note's wording ("instead of winning") implies that without it, the other players of a `win-game` share the win; we have not checked this. Each value of both fields validated on all three branches: `endScope: game` alone, and the combinations `players` + `won`, `players` + `lost`, `players` + `ended` and `game` + `ended`.

## Death, defeat and NPCs

The engine tracks NPC health and death on its own; see [NPC records](npc-records.md) for what the NPC-update pass may report. The conditions [`npc-health`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-health) and [`npc-health-percent`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-health-percent) and the `npc-health` effect read and change an NPC's health.

**From the patch notes (not tested by us):**

- Dead NPCs no longer follow the party to the next scene ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964); [Beta, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614); [Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)).
- On alpha, NPCs that are successfully subdued keep their health and show as Subdued ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). Prod and beta notes don't list this yet.
- New living NPCs no longer take the identity of an NPC who already died ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)), and a new enemy that shares a name with a defeated one no longer appears already dead ([Prod, December 5](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1578863514242646037)).
- Companions healed by a trigger in the same turn are no longer described as Near Death or shown as downed ([Prod, October 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1561835820418338956)).
- The Assistant and in-game Studio can revive dead, dying or incapacitated NPCs, restoring at least 35% of maximum health and marking them as recovering ([Prod, September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)). Revived NPCs are no longer treated as permanently recovering ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)).
- Triggers can affect only the NPCs that met their conditions, for example to revive just the companion who went down ([Prod, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1563268275587121212)).
- On alpha, dead characters' portraits turn grayscale and return to color when revived ([Alpha, October 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1562626488275312700)).
- On alpha, when the story brings an NPC in the scene back to life, they return with at least 35% of their maximum health before any later damage or healing that turn. Turns saved earlier do not change ([Alpha, December 10](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580734235218681897)).
- On beta and production, NPCs the story clearly brings back to life no longer stay dead: they return with some health restored, and earlier turns are not corrected ([Beta, December 11](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1581102741907050588); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).

**From our own tests on test worlds:**

- **Low health does not keep an ally down.** A companion whose health a trigger held at 1 still got up and fought when the player ordered it, then went down again. Allies the player orders act and deal damage even outside the party and at 1 health. Taking them out of the party did not block it (Nov 2026).
- **A companion at 0 health with no revive (round 6, December 2026).** A trigger set a party companion's health to 0. Her strip badge read "Near Death", then "Dying" the next turn, and she kept talking in the story. When the party moved on, she stayed behind at the inn, which fits the December 2 note above (the party panel could not be read to confirm).
- **An off-scene NPC set to 0 (round 6).** `npc-health` `set` 0 on an NPC who was not in the scene left him at 0 health with no card and no mention in the story.
- **Subdued can come early.** In bare-handed fights, the first strike that landed often came back as Subdued, even against a target at full health. Later strikes dealt normal damage. Rules added to the AI instructions did not change this in 6 of 6 runs, and no documented setting controls it (Dec 2026).

If an NPC must stay down, the engine will not do it for you. Your world has to say so in its own text or triggers, and you should test it.

## Branch differences

Every probe on this page got the same answer on prod, beta and alpha: the `endGame` and `death` defaults, the ending effects' shape, and every valid and invalid example. The notes differ. The Subdued health change is on alpha only so far. The ending effects were announced on alpha (July 15) and beta (July 20); the stored prod notes start later, in August.

## Summary

- `endGame` needs `win`, `lose` and `end`, each with a matching `endCondition` and an `instructions` string.
- `death` needs `permadeath` and `instructions`. Studio labels `instructions` "Resurrection instructions": it guides revivals and the final permadeath ending, not ordinary injuries.
- The blank world's health resource text also carries death and revival rules.
- `win-game`, `lose-game` and `end-game` end a game from a trigger, a quest trigger or `onCompleteEffects`; all three places worked in play. `endScope` and `othersOutcome` are optional; their multiplayer behavior is untested here.
- The narrator usually ends on the closing sentence your ending text asks for, but not always: one `win-game` from `onCompleteEffects` ended on a generic line.
- No condition reads party health; `player-resource` on `health` reads the player's own health, and `lessThanOrEqual` 0 matched in play.
- At 0 health without permadeath, the game did not end: Near Death and Dying gave way to a Recover turn, the character woke the next day with some health back, and the `death` instructions shaped that scene.
- With `permadeath` true, 0 health led through Near Death and Dying (Continue only) to death, an epilogue that ended on the `lose` closing line, a "You Lost" banner and a locked text box.
- The engine does not keep a downed NPC down when the player orders it to fight.

**Read more:** [How damage and healing are calculated](combat-damage.md), [Quests and story arcs](quests-and-arcs.md), [NPC records](npc-records.md), [Trigger recipes](trigger-recipes.md), [AI playtests](ai-playtests.md).
