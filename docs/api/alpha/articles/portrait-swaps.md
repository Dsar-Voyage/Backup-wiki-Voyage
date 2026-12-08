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
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Jul 13, Sep 15, Sep 16 and Oct 22, 2026), Production (Sep 21, 2026)"
  - "Validator runs at the draft and publish stages on npc-portrait operators and link forms, Oct 2026"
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
- `value` is the new picture's link.

Patch notes added the effect on alpha on September 15, 2026, and on production on September 21, 2026. Since September 16, 2026 (alpha), the link can be up to 512 characters.

There is no undo. To go back, set the original picture again with a second swap.

## Use the full official link

The `value` must be a full Latitude-hosted image link that starts with `https://images.aidungeon.com/user_content/`. In October 2026, a short `uploads/...` link and links on any other host failed validation at both the draft and publish stages. The validator reported the invariant `trigger-npc-portrait-url`.

This matters when you swap back. An NPC's own picture lives in its record's `portraitUrl` field. Record image fields are stored as short links, but the effect needs the full link. Write the full form of the original picture into the swap-back effect.

The image must also be uploaded and approved for this world first. Use the `NPC_PORTRAIT` upload target, which needs at least 600 x 600 pixels and recommends 750 x 1000. Approval is per world, and uploads have a daily cap. See [Images and uploads](../engine/images-uploads.md).

## Pair every swap with a story note

The swap changes what players see. To make the narrator mention the new look, add a short `story` effect to the same trigger so the story shows the change once. After the story has shown a change, it carries forward.

Name the NPC in the note. A note that describes someone without a name can make Voyage create a stand-in NPC card. See [NPC records](../engine/npc-records.md).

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

- **Story conditions.** The validator accepts `{"type": "story", "query": "..."}`, as in the starter world's trigger, and an `action` form.
- **NPC state.** Patch notes say triggers can check an NPC's health, whereabouts, and party membership (September 2026), and relationship (`npc-relationship` and `npc-relationship-stage`, July 2026).
- **Time of day.** Triggers can check it since October 22, 2026 (alpha).
- **Quest progress and stored values.** In surveyed worlds, conditions carry `questId` for quest checks and `key` for values that other triggers stored.

We have not confirmed the exact shape of every one of these conditions. Download a world that uses one, or read what `POST /validate` reports.

## Bigger changes: stage records

A swap changes only the picture. An NPC's authored text, level, and tier stay fixed during play. For real growth, author a separate stage record with its own text and picture, and swap it in with triggers. See [NPC records](../engine/npc-records.md) and [The scene strip and NPC placement (v38)](../engine/scene-strip.md).

## Keep the checks cheap

Outfit swaps tempt you to check every NPC every turn. Scripts in one phase share a time budget, and very large worlds can see scripts killed mid-turn. Keep every-turn checks few. Prefer typed conditions and one-shot triggers (`recurring: false`) for changes that happen once. See [Script kills and the object budget](../engine/script-kills.md) and [Trigger recipes](../guides/trigger-recipes.md).

## If a swap seems stuck

In November 2026, players on beta and alpha reported outfits that stopped changing more often than players on production. If a player reports a stuck picture, ask which branch they play on before you change the world.

## Summary

- `{"type": "npc-portrait", "npc": "<npc id>", "operator": "set", "value": "<image link>"}` changes an NPC's picture. `"set"` is the only operator.
- The link must be a full `https://images.aidungeon.com/user_content/...` link, up to 512 characters, uploaded and approved for this world. Short `uploads/...` links fail validation.
- To swap back, set the original picture again, using its full link.
- Pair each swap with a `story` note that names the NPC, so the narrator shows the change once.
- For text, level, or tier changes, swap in a stage record. Keep every-turn checks few, and ask which branch a player is on when a swap seems stuck.

**Read more:** [Images and uploads](../engine/images-uploads.md), [NPC records](../engine/npc-records.md), [Trigger recipes](../guides/trigger-recipes.md).
