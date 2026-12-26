# World setting `storySettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## storySettings

### What it is

`storySettings` holds two free-text fields that feed AI generation: `worldBackground` (the setting in a few paragraphs) and `questGenerationGuidance` (how quests should be built). [official]

### Where it lives

`initialGameState.storySettings`, a top-level world setting. The default NPC details text points the AI at `worldBackground` for the setting. `worldBackground` is also an optional string in the area, location and region-map image requests of the Creator API. [official]

### Fields

- <a id="f-setting-storySettings-worldBackground"></a>`worldBackground` (string): Default: `""`; Limit, Publish (Draft): 5,000 (7,500) characters; error `game-state.limit.story-world-background`
- <a id="f-setting-storySettings-questGenerationGuidance"></a>`questGenerationGuidance` (string): Default: `""`; Limit, Publish (Draft): 5,000 (7,500) characters; error `game-state.limit.story-quest-generation-guidance`

Official default [official]:

```json
{
 "worldBackground": "",
 "questGenerationGuidance": ""
}
```

### Shape

- Counted as plain characters (not JSON): a 4,896-character `worldBackground` with 204 line breaks passed the 5,000 publish limit. [validator 2026-12-26]
- Unknown field: warning `game-state.schema.unknown-field`. [validator 2026-12-26]
- Survey: both worlds per branch carry both fields. [survey]

```json
"storySettings": {
  "worldBackground": "A windy salt-marsh coast of fishing villages. Storms close the roads for days at a time.",
  "questGenerationGuidance": "Start quests from local trouble: missing boats, flooded roads, debts owed to the harbor guild."
}
```

Validated at draft and publish on prod, beta and alpha, merged into the blank world with the starter records (wiki ai-instructions example, 2026-12-08). [validator 2026-12-08]

### How it works in play

Tested in round 6 for `questGenerationGuidance` (see the end of this section). What the sources say: [tested prod v38 2026-12-09] [retest due]

- The default `generateNPCDetails` instructions tell the AI the setting is in `worldBackground`. [tested prod v38 2026-12-09] [retest due]
- Studio gave clearer guidance for both fields on Prod Aug 25. [tested prod]

Test: write a distinctive fact into `worldBackground`, start a new game, and check whether generated NPCs, locations and quests reflect it; do the same for `questGenerationGuidance` with a quest-heavy session. Remember that running games keep their original world text. [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): `questGenerationGuidance` ("every new quest title begins with Saltwork") was followed by all four generated quests seen across three games. [tested prod v38 2026-12-09] [retest due]
- Round 6 (Dec 9, 2026) did not settle it: a `worldBackground` fact (blue street lamps) did not come up in one daytime visit. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- **Over the limit.** 5,000 characters at publish; a draft can hold 7,500 and then fail to publish. [validator 2026-12-26]
- **Missing `worldBackground`.** It is required; send `""` if unused. [tested prod v38 2026-12-09] [retest due]
- **Testing in an old game.** Games in progress keep the world they started with. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same defaults, limits and validator answers on prod, beta and alpha (2026-12-08, no differences). [validator 2026-12-08]

Evidence:
- Blank-world `storySettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/storySettings.json`).
- `POST /validate` length probes Dec 8, 2026, draft and publish (wiki ai-instructions, limits).
- Official OpenAPI: `worldBackground` appears only in image-generation requests.
- Field survey, 2 real worlds per branch.
- Patch note: Prod Aug 25.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 6, M1, M6.
