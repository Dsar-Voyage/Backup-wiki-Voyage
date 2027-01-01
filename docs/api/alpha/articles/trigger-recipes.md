---
title: "Trigger recipes"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-31
evidence:
  - "Live play logs: scripts with a bare top-level return never ran (431 of 436 scripts in one large world), Oct 2026"
  - "Live play logs: a trigger that pushed 11 effects applied 10; the 11th was lost (same turn) or applied a tick later, Sep and Dec 2026"
  - "25-tester rounds on one event chain: a typed write-boolean was not seen by same-turn conditions, Nov 2026"
  - "About 50 test games of a multi-round tournament event, Nov 2026"
  - "Date-tracking tests over 25 tester runs, Oct-Nov 2026"
  - "Live play logs: a killed clock script left the world clock about 20 days behind the story; a one-shot trigger whose script set skip ran every turn, Oct 2026"
  - "Playtests with ~150 per-turn scripts vs ~20, Oct 2026"
  - "Same 20-turn route replayed on a large world with 9 builds of different trigger/storage shapes, Oct 2026"
  - "A trait added by PUT to two copies of the same world got a different id in each, and a script that named it did nothing, Dec 2026"
  - "Effect shapes from the validator's TriggerDefinition effect list in this wiki's production build kit, 2026-12-08"
  - "POST /validate of the starter world with the recipe 5, 7, 10 and 11 triggers, draft and publish, prod, beta and alpha, 2026-12-08: all valid with no warnings; satisfyingNPCs without an anySceneNPC/anyPartyNPC condition is error trigger-npc-selector"
  - "POST /validate of the starter world trigger with 5 and 6 read-boolean conditions, draft and publish, prod, beta and alpha, 2026-12-08: 6 fails at publish only, game-state.limit.trigger-condition-count"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Oct 16), Production (Oct 23, 2026)"
  - "Live play evidence comes from prod and beta worlds; alpha is covered by validation only"
  - "Live play on a private production test world (engine v38), round 4, Dec 9, 2026: a never-written flag passed equals false and notEquals true but not equals true"
  - "Live play on a private production test world (engine v38), round 4, Dec 9, 2026: the revive-companion recipe fired in the same turn a trigger set the companion's health to 0 and set it to 10"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: recipe 2 and 3 snippets ran as written (11 pushed writes, 10 applied); the recipe 10 typed trigger granted the trait the same turn the script set the flag; a script read the previous script's storage write the same turn"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: this page's record examples with names and descriptions in Name and Description; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, 2026-12-25 UTC, nothing saved, at draft (the main records also at publish), prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32): the starter trigger without Name and with the name inside TriggerDefinition"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31 UTC, nothing saved: the five NPC selectors in conditions (npc-in-scene, npc-relationship, npc-relationship-stage) and in npc-health, npc-in-party, npc-placement, npc-portrait and npc-relationship effects"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: write-number divide by 0 left the key null with no error line, and its readers stopped matching; POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2026-12-31, nothing saved: the same effect passed draft and publish"
summary: "Copy-paste patterns for world triggers that held up in live play, each with the reason it works and the article that explains it."
---
These are trigger patterns that held up in live play. Each recipe says when to use it, shows the pattern, explains why it works, and links to the article with the evidence. Condition and effect shapes come from the validator's lists, and every full trigger shown here validated on the starter world. Validation shows the JSON is well formed; the play evidence is in each recipe.

The trigger fields used below are the ones real worlds carry: `name`, `recurring`, `conditions`, `effects`, and `script`. Ids such as `loc00001` come from the [starter world](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/build.html#starter); use ids from your own world. The JSON blocks below show a trigger's fields in short form. In a world file the trigger's name goes in a `Name` component next to `TriggerDefinition` (`"Name": { "name": "..." }`), and a `name` left inside `TriggerDefinition` fails on prod since the December 22 release ([Prod, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-c204e3a73bd5)). Beta (revision 30) and alpha (revision 32) only warn about the old field, and say nothing when the trigger has no name. The [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html) writes the full record.

## 1. Wrap every script in a function

**Use it when:** you write any trigger script.

```js
(function () {
  if (check({ type: "party-location" }) !== "loc00001") return;
  effects.push({ type: "story", instruction: "Mara looks up from the fire." });
})();
```

**Why it works:** Voyage runs each script at the top level of a sandboxed JavaScript isolate. A bare `return` outside a function is a syntax error ("Illegal return statement"), so the whole script never runs and Studio shows no error. Inside a function, `return` is legal. In one large world, 431 of 436 scripts had a bare `return` and never ran.

Compile-check scripts at the top level before you save, for example with Node's `vm.Script`. Testing them with `new Function(...)` hides this error.

**Read more:** [Trigger scripts](trigger-scripts.md).

## 2. Let the script decide, and push the effects

**Use it when:** a script decides whether something should happen.

```json
{
  "name": "Night market opens",
  "recurring": true,
  "conditions": [
    { "type": "story", "query": "The party reaches the town square after dark." }
  ],
  "effects": [],
  "script": "(function () { ... effects.push({ type: \"story\", instruction: \"...\" }); })();"
}
```

**Why it works:** when a script is skipped (the phase's time budget, reported as 500 ms, ran out) or throws, the trigger's typed effects still apply. If the typed `effects` list is empty and the script pushes the effects itself, a skipped script does nothing instead of applying half the work.

Keep every gate that can be a typed condition in typed conditions (at most 5 per trigger: a sixth passes draft validation and fails at publish with `game-state.limit.trigger-condition-count`, "condition count exceeds the limit of 5 by 1", on prod, beta and alpha), and split a trigger per case instead of OR-ing cases inside a script.

**Read more:** [Trigger scripts](trigger-scripts.md).

**Try it:** open the example in the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html#ex-script-decides) or download it from [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html).

## 3. Stay under 10 effects per trigger

**Use it when:** one event has to apply many effects, such as moving a whole group onto the scene strip.

```js
(function () {
  var ids = JSON.parse(storage.pendingMoves || "[]");
  effects.push({ type: "story", instruction: "The rest of the crew arrives." });
  ids.slice(0, 9).forEach(function (id) {
    effects.push({ type: "npc-placement", npc: id, operation: "moveHere" });
  });
  storage.pendingMoves = JSON.stringify(ids.slice(9));
})();
```

A follower trigger runs the same script shape on whatever is left in `storage.pendingMoves`.

**Why it works:** one trigger applies at most 10 effects in a turn, and effects pushed by its script count toward that cap. In live play, a script that pushed 11 moves and a story note applied 10 moves; the 11th move and the note were lost. A round 6 prod test (December 2026) matched: of 11 pushed storage writes, the first 10 applied and the 11th was dropped with no log line. Putting the story note first protects the most important effect, and follower triggers pick up the rest from `storage`.

A state-phase trigger's `npc-placement` moves show on the next turn.

**Read more:** [Trigger scripts](trigger-scripts.md), [The scene strip and NPC placement](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).

**Try it:** open the example in the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html#ex-npc-moves-here) or download it from [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html).

## 4. Chain triggers within one turn

**Use it when:** a starter trigger should set off follow-up triggers.

- Gate each follow-up trigger on the **same conditions as the starter**, not on a flag the starter writes.
- If the starter is a script, let it set the flag or write `storage`. In our tests a flag set by a dispatcher script did chain within the turn, and script `storage` is shared across triggers: a value a state-phase script saved was read by planning-phase triggers on the next turn.
- If the follow-up can wait a turn, write the flag and let the follow-up read it next turn.

**Why it works:** a flag written with a typed `write-boolean` effect is not visible to other triggers' conditions in the same turn, so a follow-up gated on it sees the flag as still false. In the same tests, a flag set by a dispatcher script did chain within the turn.

> **Warning**: In one earlier test, a handoff from one script to another script in the same phase failed. In a round 6 test (December 2026), it worked: a script given `Order` 2 read the value a script with `Order` 1 had saved in `storage` that turn. If a same-turn handoff matters, check it in your logs, or hand off across turns. A value saved by a state-phase script was read on the next turn by planning-phase triggers without trouble.

Two more ordering facts help here:

- A planning-phase script could not read the story text: `check({ type: "story-text" })` came back empty. Anything that must see the narration belongs in the state phase.
- The engine applies the player's own movement before triggers run, so key one-shot moves on `party-location` rather than on the old `party-area`.

**Read more:** [Trigger phases and same-turn order](trigger-phases.md).

## 5. Count steps across turns

**Use it when:** an event has rounds, turns, or a rotation that must happen in order, such as a tournament.

Drive the event with a step counter and fixed notes instead of asking the narrator to keep count:

1. Fix the teams and the order before the event starts.
2. Add one end-of-step trigger per step. It has a `story` condition that asks whether *that* step ended (never a recap) plus a typed condition that the counter equals that step, and it sets the counter to the next step:

```json
{
  "name": "Round 2 ends",
  "recurring": false,
  "conditions": [
    { "type": "story", "query": "The second match, Team B against Team C, ends in the story. A recap of an earlier match does not count." },
    { "type": "read-number", "key": "round", "operator": "equals", "value": 2 }
  ],
  "effects": [
    { "type": "write-number", "key": "round", "operator": "set", "value": 3 }
  ]
}
```

This trigger validated at the draft and publish stages on prod, beta and alpha.

3. Add one note trigger per step, gated on the counter (`read-number` with `equals` and that step's number), whose `story` effect says exactly what happens now and previews the next step.
4. Announce the next step only on the turn after a step ends.
5. Close the sequence with a final note that says the event is over.

**Why it works:** the narrator cannot keep a tally over many turns. Rules like "each team fights once" did not hold: it redrew teams, copied example text, stopped early, or ran on. A narrator-judged counter double-counted on recap turns. The fixed setup above passed 3 of 3 runs. Every remaining failure was a same-turn announcement made under the old note, which is why the next step waits a turn.

Never put example values in a rule; they get copied into the story.

**Never divide a counter by 0.** The validator accepts `write-number` with `divide` and `0`, with no message. In a December 2026 prod test it left the stored value empty (`null`), logged no error, and the triggers that read the key stopped matching. The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) lists such effects.

**Read more:** [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html).

**Try it:** open the example in the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html#ex-step-counter-1) or download it from [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html).

## 6. Keep the date from drifting

**Use it when:** your story counts down to a dated event, or your world keeps its own day counter.

For the narrator, put the date in writing:

- A lore entry named after the event, with the date written out.
- A day-by-day "days left" table.
- Short notes such as:

```text
the raid is on the evening of Saturday, August 3. Today is Saturday, July 27: the raid is 7 days from today.
```

For the world clock, add a catch-up path. The `day` effect moves the world day:

```json
{ "type": "day", "operator": "add", "value": 1 }
```

One large world added a state-phase script that reads the story text and, when the narration says days have passed, pushes a `day` effect to bring the clock forward, capped at 31 days. It has to run in the state phase, because a planning-phase script sees no story text (recipe 4).

**Why it works:** naming today's weekday next to the target date bled into it, and "the next day it is N-1" got subtracted twice; the written-out date and table held. On the clock side, a script killed mid-turn once left the world clock about 20 days behind the story for the rest of the game. Any clock change that the narration also shows needs a way to catch up.

The day's note is picked before a sleep turn moves the clock, so give the note on the eve of the event only the date.

**Read more:** [Time and the clock](time-and-clock.md), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html), [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

## 7. A one-shot that retries until it is done

**Use it when:** something must happen exactly once, and its script could be skipped or killed.

- Make the trigger `recurring: true`.
- Gate it with a typed `read-boolean` condition on its done flag.
- Set the done flag inside the script, in the same run that does the work:

```json
{
  "name": "Festival bells",
  "recurring": true,
  "conditions": [
    { "type": "story", "query": "The festival begins in Gullhaven." },
    { "type": "read-boolean", "key": "festivalOpened", "operator": "equals", "value": false }
  ],
  "effects": [],
  "script": "(function () {\n  effects.push({ type: \"story\", instruction: \"The festival bells ring for the first time.\" });\n  effects.push({ type: \"write-boolean\", key: \"festivalOpened\", operator: \"set\", value: true });\n})();"
}
```

This is the same trigger as the Trigger builder example below, which validated at the draft and publish stages on prod, beta and alpha. A gate of `"operator": "notEquals", "value": true` also validated on all three. A flag that was never written counts as `false` in play. In a December 2026 prod test, three triggers read a key nothing had written: `equals false` fired, `notEquals true` fired, and `equals true` did not. The key did not appear in storage until something wrote it.

**Why it works:** a skipped script pushes nothing, so neither the work nor the flag lands, and the recurring trigger tries again next turn until both land together. A script killed mid-run also kept none of its storage writes, so a trigger like this retries while the kills last.

> **Warning**: Do not end a one-shot by setting `skip = true` in its script. A non-recurring trigger whose script skipped itself was never counted as fired, so it ran every turn for the rest of the game.

To clear a storage value, set it to `""`. Deleting the key with `delete storage[key]` did not stick in testing.

**Read more:** [Trigger scripts](trigger-scripts.md).

**Try it:** open the example in the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html#ex-one-shot-done-flag) or download it from [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html).

## 8. Keep every-turn scripts few

**Use it when:** your world has many events, characters, or schedules that each want a script every turn.

- Replace many per-event scripts with one dispatcher script that decides what is due and sets flags.
- Give the work to script-free triggers gated by typed conditions on those flags; they clear the flag with a typed effect.
- Give the dispatcher itself typed gates, so it runs only when it has work.

**Why it works:** all scripts in one phase share one time budget per tick (reported as 500 ms; we have not measured it), and scripts past it are skipped. In one large world, about 150 scripts a turn came with mid-turn script kills; that world now aims for about 20 scripts on an ordinary turn.

Do not go the other way: folding script-less typed triggers into every-turn scripts made script kills worse, and so did any collector or interpreter script that runs every turn.

**Read more:** [Trigger scripts](trigger-scripts.md), [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html).

## 9. Pack storage into strings

**Use it when:** a large world loses scripts mid-turn ("Isolate was disposed during execution" in the logs), or you keep a lot of data in `storage`.

```js
(function () {
  var state = JSON.parse(storage.eventState || "{}");
  // read and change state here
  storage.eventState = JSON.stringify(state);
})();
```

- Store each value as one JSON string per key, and parse it only when a script needs it.
- Keep an event's follow-up triggers packed in storage and add them only while the event is active.

**Why it works:** script kills followed the number of objects loaded into the script isolate (trigger records plus storage arrays and objects), not the size in bytes. Adding ~470 KB of storage as many small arrays raised kills to 0.94 per turn; adding ~600 KB as long strings stayed at 0.24. Packing storage, gated dispatchers, and on-demand follow-up triggers took a full story route from 0.92 to about 0.12 kills per turn.

Keep each trigger under the 10,000-character limit checked at publish; long packed data in one trigger can pass draft validation and fail at publish. Measure kills with one test game at a time: 8 games at once on one account roughly tripled the counts.

**Read more:** [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html), [Saving and publishing safely](safe-saves.md).

## 10. Add new v38 records through typed triggers

**Use it when:** a full-document upload adds a record (a trait, an item, a quest) and a script needs to add, remove, or check it.

Let the script decide and set a flag, without naming the new record:

```js
(function () {
  effects.push({ type: "write-boolean", key: "grantSeaBorn", operator: "set", value: true });
})();
```

Then a typed trigger, gated by a `read-boolean` condition on `grantSeaBorn`, adds the record with a typed effect that names it and clears the flag:

```json
{
  "name": "Grant Sea-Born",
  "recurring": true,
  "conditions": [
    { "type": "read-boolean", "key": "grantSeaBorn", "operator": "equals", "value": true }
  ],
  "effects": [
    { "type": "player-traits", "operator": "add", "value": "trat0001" },
    { "type": "write-boolean", "key": "grantSeaBorn", "operator": "set", "value": false }
  ]
}
```

With the starter world's trait `trat0001`, this validated at the draft and publish stages on prod, beta and alpha. The Trigger builder example below does the same with an item (`item-add`); for shops and item rewards, see [Items](items.md#example-a-shop).

Here the flag comes from a script, and in a round 6 prod test (December 2026) the typed trigger saw it the same turn: the trait was granted on the turn the script ran, once. That fits recipe 4, where flags set by scripts chained within the turn. A flag written by a typed `write-boolean` effect would only be seen on the next turn.

**Why it works:** a record added under a key that is not a valid id gets a server-generated 8-character id, and that id is different in every world. On save, typed conditions and effects that name the record are converted to its id; text inside scripts is not. In testing, a script that pushed a new trait by name silently did nothing, and the same trait got a different id in two copies of the same world.

If a script must name a new record, add it under your own valid key: eight ASCII letters, digits, underscores, or hyphens. Never hard-code a generated id.

**Read more:** [Working with the v38 entity format](v38-entities.md), [Building and saving a world](save-a-world.md).

**Try it:** open the example in the [Trigger builder](https://dsar-voyage.github.io/Backup-wiki-Voyage/builder.html#ex-flag-then-typed-record-1) or download it from [Example worlds](https://dsar-voyage.github.io/Backup-wiki-Voyage/examples.html).

## 11. Act only on the NPCs that matched

**Use it when:** an effect should hit only the NPCs that met the trigger's condition, such as reviving just the companion who went down.

```json
{
  "name": "Revive the fallen companion",
  "recurring": true,
  "conditions": [
    { "type": "npc-health", "npc": "anyPartyNPC", "operator": "lessThanOrEqual", "value": 0 }
  ],
  "effects": [
    { "type": "npc-health", "npc": "satisfyingNPCs", "operator": "set", "value": 10 },
    { "type": "story", "instruction": "The fallen companion stirs and gets back up." }
  ]
}
```

- A condition with `"npc": "anyPartyNPC"` or `"npc": "anySceneNPC"` selects NPCs.
- An effect with `"npc": "satisfyingNPCs"` then targets only the NPCs that met all of the trigger's NPC conditions. The alpha notes say the same NPCs stay the targets through all the effects ([Alpha, October 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1560843112602017953)); prod added it on [October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1563268275587121212).

This trigger validated at the draft and publish stages on prod, beta and alpha. So did one with an `npc-in-scene` condition on `anySceneNPC` and an `npc-relationship` effect on `satisfyingNPCs`. Without a selecting condition, the validator refuses `satisfyingNPCs` on every branch:

```text
game-state.invariant.trigger-npc-selector: triggerDefinitions.<trigger id> effect "npc-health" uses satisfyingNPCs without an anySceneNPC or anyPartyNPC condition to select them.
```

#### Which NPC selector goes where

Five words can stand in for an NPC id in the `npc` field. Each works on one side of a trigger only (validator, production and alpha, December 31, 2026):

| Selector | Conditions | Effects |
| --- | --- | --- |
| `anySceneNPC`, `anyPartyNPC` | Yes | Error |
| `satisfyingNPCs` | Error | Yes, with a condition on `anySceneNPC` or `anyPartyNPC` in the same trigger |
| `allSceneNPCs`, `allPartyNPCs` | Error | Yes, with no such condition needed |

The effects we checked are `npc-health`, `npc-in-party`, `npc-placement` and `npc-relationship`. **`npc-portrait` takes none of them:** it needs one NPC id, although its error message lists the effect selectors as if they were allowed. A selector on the wrong side fails at draft and publish:

```text
game-state.invariant.trigger-npc-selector: triggerDefinitions.<trigger id> effect "npc-relationship" cannot use "anySceneNPC"; conditions take anySceneNPC or anyPartyNPC and effects take allSceneNPCs, allPartyNPCs, or satisfyingNPCs.
```

**Tested once (December 2026, prod):** a trigger set a party companion's health to 0. In the same turn the recipe fired and set it to 10, and the player saw one card: "loses 90 health" then "recovers 10 health". The companion never showed a downed label, because the revive came first. It did not fire again on later turns, since her health stayed above 0. The `story` line was not played out that turn; she got up in the next reply. This shows the recipe catches a 0 set by a trigger. We have not checked a companion knocked out in a real fight.

**Read more:** [When a party member or companion is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html), [Trigger conditions](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-health), [Trigger effects](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-npc-health).

## Shops and item rewards

Triggers can give, take and check items ([Prod, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1563268275587121212)). A validated shop and our live shop findings are in [Items](items.md).

## Summary

- Wrap every script in `(function () { ... })();`, push conditional effects from the script, and leave the typed `effects` list empty.
- Put the story note first, apply at most 10 effects per trigger, and hand leftovers to follower triggers through `storage`.
- A typed `write-boolean` is not seen by same-turn conditions: gate follow-ups on the starter's conditions, or let them act next turn. A flag pushed by a script was seen the same turn in our tests.
- Run multi-turn events from a step counter, per-step notes, and an AI story check on each step's end, never a narrator rule.
- Keep dates in a lore entry and a "days left" table, and give the world clock a catch-up path with the `day` effect.
- Make one-shots recurring with a done flag set in the same run; never end them with `skip = true`.
- Keep every-turn scripts near 20, use gated dispatchers, and pack storage as one JSON string per key.
- In v38, add, remove, and check records added by an upload through typed triggers, or give them your own valid 8-character keys.
- To act only on the NPCs that matched, pair an `anyPartyNPC` or `anySceneNPC` condition with `satisfyingNPCs` in the effect.
- To end a game from a trigger, use `win-game`, `lose-game` or `end-game`; see [Endings, death and permadeath](endings-and-death.md).

**Read more:** [Trigger scripts](trigger-scripts.md), [Trigger phases and same-turn order](trigger-phases.md), [Items](items.md), [Endings, death and permadeath](endings-and-death.md), [Narrative events](narrative-events.md), [Places: hidden, discovered and moving](places.md), [Time and the clock](time-and-clock.md).
