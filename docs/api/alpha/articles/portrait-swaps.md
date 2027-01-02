---
title: "Portrait swaps: changing an NPC's picture during play"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Validator effect list for TriggerDefinition and QuestTrigger effects on each branch, 2026-12-08"
  - "Starter world NPC and trigger records validated at the draft and publish stages, production, 2026-12-08"
  - "Field survey of NPC and TriggerDefinition fields in 2 real worlds read through the production host, 2026-12-08"
  - "Official agent guide for each branch, direct image upload flow section, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Jul 13, Sep 14, Sep 15 and Oct 21, 2026), Production (Sep 21 and Oct 26, 2026)"
  - "Validator condition probe (conditions.json) on prod, beta and alpha, 2026-12-08, and POST /validate of a time-of-day swap and an npc-relationship-stage condition on the starter world, draft and publish, all three branches, 2026-12-08"
  - "Validator runs at the draft and publish stages on npc-portrait operators and link forms, Oct 2026"
  - "POST /validate of the NPC portraits field and npc-portrait effects that name a key, starter world, draft and publish, prod, beta and alpha, 2026-12-08: object of strings, at most 8, exact keys, 8 candidate starting-portrait field names unknown"
  - "Voyage patch notes on named portraits: Production (Oct 26, Nov 2, Nov 17), Beta (Oct 23, Nov 16), Alpha (Oct 23, Nov 16, 2026)"
  - "Server rewrite of record image links to short uploads/ links seen on GET after compatibility revision 22, Nov 2026"
  - "Player reports of outfits that stopped changing, compared by branch, Nov 2026"
summary: "How the npc-portrait trigger effect changes an NPC's picture in play, what link it needs, and how to pair a swap with the story."
---
An NPC's picture does not have to stay the same all game. A trigger can swap it when the story calls for it: a uniform at school, a bandaged arm after a fight, or a new look after a transformation. This article covers how the swap works and what tends to go wrong.

## The npc-portrait effect

The validator's effect list has this shape for both `TriggerDefinition` and `QuestTrigger` effects:

```text
({ operator: "set", value: string } & { type: "npc-portrait", npc: string })
```

In a world document, that looks like this:

```json
{
  "type": "npc-portrait",
  "npc": "npc00001",
  "operator": "set",
  "value": "https://images.aidungeon.com/user_content/<your image>"
}
```

- `npc` is the NPC's entity id.
- `operator` is always `"set"`. In our October 2026 validator runs, `"clear"` and `"reset"` were rejected.
- `value` is the new picture's link, or the key of one of the NPC's named portraits (below).

Patch notes added the effect on alpha on [September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1549224253537263636) and on production on [September 21](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1551680245076074636), 2026. Since [September 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1549575096572842184) (alpha), the link can be up to 512 characters.

There is no undo. To go back, set the original picture again with a second swap.

## Named portraits

Studio can hold up to eight named portraits per NPC, with a starting portrait, and triggers can switch between them ([Prod, October 26](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564325848658477067); [Beta, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1563307165496770641); [Alpha, October 23](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1563344169684967454)). In the world file they are the NPC's `portraits` field, an object that maps each portrait's name to its link. A trigger then switches by name:

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": {
      "name": "Mara Venn",
      "basicInfo": "The innkeeper of the Lantern Inn.",
      "currentLocation": "loc00001",
      "currentArea": "area0002",
      "faction": "fact0001",
      "worldVoiceId": "voic0001",
      "type": "ntyp0001",
      "portraits": {
        "Evening": "https://images.aidungeon.com/user_content/<evening look>"
      }
    }
  }
}
```

```json
{ "type": "npc-portrait", "npc": "npc00001", "operator": "set", "value": "Evening" }
```

This NPC and a trigger with that effect validated at draft and publish on prod, beta and alpha with no errors or warnings. Since December 22, 2026, alpha (and beta since December 24 (revision 30)) keeps `portraits` in a `Portrait` component and the default picture in `Image.url` ([NPC fields on alpha](npc-records.md#on-alpha-npc-fields-are-components)). What else the validator said, the same on all three branches:

- **Shape.** `portraits` is an object of strings. An array or a number fails with ``Expecting NPCPortraits (at most 8 named portraits)``, and an object as a value fails with ``Expecting string``. An empty object validated.
- **At most eight.** Eight entries validated; nine failed with the same "at most 8" error.
- **Keys must match exactly.** A key the NPC does not have, the right key in other letter case (`"evening"`), or a key on an NPC with no `portraits` fails with the invariant `trigger-npc-portrait-url`: "npc-portrait must use an official Latitude image-hosting URL or a key in the named NPC's portraits." Keys may contain spaces. A full link still works on an NPC that has named portraits.
- **The links inside are not checked.** A short `uploads/...` link, a link on another host and an empty string all validated as `portraits` values. Validation does not prove they display, so use uploaded, approved images as for any portrait.
- **No starting-portrait field found.** Eight likely names, such as `startingPortrait`, `defaultPortrait` and `activePortrait`, each drew `game-state.schema.unknown-field`. We did not find how the file marks the starting portrait.
- **NPCs only.** `portraits` on a `PremadeCharacter` drew `unknown-field`.

Publishing prepares visual novel cutouts for named portraits ahead of time, so the first switch does not wait; existing worlds get this when they are republished ([Prod, November 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256); [Beta, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1572029541562716392); [Alpha, November 16](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572046889065644044)). The Studio Agent can create and switch named portraits too ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). We have not tested a switch by key in play.

## Use the full official link

When `value` is a link rather than a named-portrait key, it must be a full Latitude-hosted image link that starts with `https://images.aidungeon.com/user_content/`. In October 2026, a short `uploads/...` link and links on any other host failed validation at both the draft and publish stages. The validator reported the invariant `trigger-npc-portrait-url`.

This matters when you swap back. An NPC's own picture lives in its record's `portraitUrl` field. Record image fields are stored as short links, but the effect needs the full link. Write the full form of the original picture into the swap-back effect, or store the everyday picture as a named portrait too and swap back by its key.

The image must also be uploaded and approved for this world first. Use the `NPC_PORTRAIT` upload target, which needs at least 600 x 600 pixels and recommends 750 x 1000. Approval is per world, and uploads have a daily cap. See [Images and uploads](images-uploads.md).

## Pair every swap with a story note

The swap changes what players see. To make the narrator mention the new look, add a short `story` effect to the same trigger so the story shows the change once. After the story has shown a change, it carries forward.

Name the NPC in the note. A note that describes someone without a name can make Voyage create a stand-in NPC card. See [NPC records](npc-records.md).

Here is a one-time swap that uses the starter world's ids:

```json
{
  "name": "Mara after the harbor fire",
  "recurring": false,
  "conditions": [
    { "type": "story", "query": "Mara Venn is hurt in the harbor fire" }
  ],
  "effects": [
    {
      "type": "npc-portrait",
      "npc": "npc00001",
      "operator": "set",
      "value": "https://images.aidungeon.com/user_content/<bandaged look>"
    },
    {
      "type": "story",
      "instruction": "Mara Venn's left arm is bandaged and her apron is scorched from the harbor fire."
    }
  ]
}
```

## When to swap

Typical uses:

- **Outfits for situations.** A uniform in class, casual clothes off duty, armor on patrol.
- **Aftermath.** An injury, torn clothes, or soot after a story event.
- **Growth or transformation.** A new look after a time skip, a curse, or a power-up.

Pick a condition that matches the moment:

- **Story conditions.** [`story`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-story) with a `query`, as in the starter world's trigger, or [`action`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-action).
- **NPC state.** [`npc-health`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-health), [`npc-in-party`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-in-party), [`npc-in-scene`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-in-scene), [`npc-location`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-location) and [`npc-relationship`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-relationship) are in the validator's condition list on all three branches.
- **Relationship stage.** [`npc-relationship-stage`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-relationship-stage) is in the validator's condition list on all three branches, and a direct check accepted it: `{"type": "npc-relationship-stage", "npc": "npc00001", "operator": "equals", "value": "Friendly"}` validated at draft and publish. The value must be a stage name from the world's `relationshipStages`; an unknown name drew the warning `game-state.invariant.invalid-reference`. Stage rules and renaming are in [Relationship stages](factions-and-lore.md#relationship-stages). The notes added it on alpha on [July 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1526332385954893985).
- **Time of day.** [`time-of-day`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-time-of-day) is accepted on prod, beta and alpha. See [Time and the clock](time-and-clock.md).
- **Quest progress and stored values.** [`quest-status`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-quest-status) takes a `questId`, and [`read-boolean`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-read-boolean) and the other `read-*` conditions take a `key` that other triggers stored.

This evening outfit swap validated at the draft and publish stages on prod, beta and alpha:

```json
{
  "name": "Mara evening dress",
  "recurring": false,
  "conditions": [
    { "type": "time-of-day", "operator": "equals", "value": "evening" }
  ],
  "effects": [
    {
      "type": "npc-portrait",
      "npc": "npc00001",
      "operator": "set",
      "value": "https://images.aidungeon.com/user_content/<evening look>"
    },
    { "type": "story", "instruction": "Mara Venn has changed into her evening dress." }
  ]
}
```

Validation shows the shape is right, not how it plays. A one-shot like this swaps once; to swap back in the morning, add a second trigger.

## Bigger changes: stage records

A swap changes only the picture. An NPC's authored text stays fixed during play, and triggers cannot change its level or tier. For real growth, author a separate stage record with its own text and picture, and swap it in with triggers. See [NPC records](npc-records.md) and [The scene strip and NPC placement (v38)](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).

## Keep the checks cheap

Outfit swaps tempt you to check every NPC every turn. Scripts in one phase share a time budget, and very large worlds can see scripts killed mid-turn. Keep every-turn checks few. Prefer typed conditions and one-shot triggers (`recurring: false`) for changes that happen once. See [Script kills and the object budget](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/script-kills.html) and [Trigger recipes](trigger-recipes.md).

## If a swap seems stuck

In November 2026, players on beta and alpha reported outfits that stopped changing more often than players on production. If a player reports a stuck picture, ask which branch they play on before you change the world.

## Summary

- `{"type": "npc-portrait", "npc": "<npc id>", "operator": "set", "value": "<image link>"}` changes an NPC's picture. `"set"` is the only operator.
- The link must be a full `https://images.aidungeon.com/user_content/...` link, up to 510 characters (the 512 in the patch note counts the two quotes), uploaded and approved for this world. Short `uploads/...` links fail validation.
- Named portraits are the NPC's `portraits` object (name to link, at most eight). An `npc-portrait` effect can set one by its exact key instead of a link.
- To swap back, set the original picture again, using its full link or a named-portrait key.
- Pair each swap with a `story` note that names the NPC, so the narrator shows the change once.
- For text, level, or tier changes, swap in a stage record. Keep every-turn checks few, and ask which branch a player is on when a swap seems stuck.

**Read more:** [Images and uploads](images-uploads.md), [NPC records](npc-records.md), [Factions, NPC types, lore and relationships](factions-and-lore.md), [Time and the clock](time-and-clock.md), [Trigger recipes](trigger-recipes.md).
