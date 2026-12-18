# Trigger effect `npc-portrait` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-portrait

- <a id="f-effects-npc-portrait-npc"></a>`npc`: string, required [validator]
- <a id="f-effects-npc-portrait-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-npc-portrait-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-portrait", "npc": "npc00001", "operator": "set", "value": "https://images.aidungeon.com/user_content/your-upload.png"}
```

### What it is

Sets an NPC's displayed picture from a trigger, by image link or by a named portrait key. See the wiki article for how and when to use swaps. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. `npc` is one named NPC id (group selectors are not allowed for portraits). Named portraits live in the NPC's `portraits` object (name to link, at most 8). [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. Link limit: 512 characters counted as a JSON string, quotes included (510 characters of link), checked only at publish with `game-state.limit.trigger-item-value`; 510 passed, 511 failed, 800 passed in a draft (alpha Sep 15 note and the 2026-12-08 test). One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): (private technique) a key "night" swapped the scene-strip image; a full official link swapped it; key "day" swapped back from the link to the default portrait. [tested prod v38 2026-12-09] [retest due]

Not tested yet: the visual novel view after a swap. [not yet tested]

### Pitfalls

- **Short link:** a `uploads/...` short link or a link on another host fails with the invariant `trigger-npc-portrait-url`: "npc-portrait must use an official Latitude image-hosting URL or a key in the named NPC's portraits." Use the full link. [validator 2026-12-18]
- **Key mismatch:** a key the NPC lacks, the right key in other letter case (`"evening"`), or a key on an NPC with no `portraits` fails with the same invariant. [validator 2026-12-18]
- **Link over 510 characters** fails at publish only; a draft accepts it. [validator 2026-12-18]
- **Record versus trigger link forms:** record image fields store short links; the effect needs the full form. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same on prod, beta and alpha. Announced with the NPC trigger effects on alpha Sep 14; the 512-character URL limit on alpha Sep 15, 2026. Named portraits: prod Oct 26, Nov 2, Nov 17; beta Oct 23, Nov 16; alpha Oct 23, Nov 16, 2026. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes of link forms, operators and key values, draft and publish, prod, beta, alpha, Oct 2026 and Dec 8, 2026 (the “Portrait swaps: changing an NPC's picture during play” article, the “Limits” article).
- Patch notes: alpha Sep 14 and Sep 15, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 step 10 (private technique, keep out of the wiki).
