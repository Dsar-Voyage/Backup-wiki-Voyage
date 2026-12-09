---
id: setting/storySettings
kind: setting
title: "storySettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# storySettings

## What it is

`storySettings` holds two free-text fields that feed AI generation: `worldBackground` (the setting in a few paragraphs) and `questGenerationGuidance` (how quests should be built).

## Where it lives

`initialGameState.storySettings`, a top-level world setting. The default NPC details text points the AI at `worldBackground` for the setting. `worldBackground` is also an optional string in the area, location and region-map image requests of the Creator API.

## Shape

| Field | Type | Required | Default | Limit, publish (draft) |
| --- | --- | --- | --- | --- |
| `worldBackground` | string | yes | `""` | 5,000 (7,500) characters; error `game-state.limit.story-world-background` |
| `questGenerationGuidance` | string | no | `""` | 5,000 (7,500) characters; error `game-state.limit.story-quest-generation-guidance` |

- Counted as plain characters (not JSON): a 4,896-character `worldBackground` with 204 line breaks passed the 5,000 publish limit.
- Unknown field: warning `game-state.schema.unknown-field`.
- Survey: both worlds per branch carry both fields.

```json
"storySettings": {
  "worldBackground": "A windy salt-marsh coast of fishing villages. Storms close the roads for days at a time.",
  "questGenerationGuidance": "Start quests from local trouble: missing boats, flooded roads, debts owed to the harbor guild."
}
```

Validated at draft and publish on prod, beta and alpha, merged into the blank world with the starter records (wiki ai-instructions example, 2026-12-08).

## How it works in play

Tested in round 6 for `questGenerationGuidance` (see the end of this section). What the sources say:
- The default `generateNPCDetails` instructions tell the AI the setting is in `worldBackground`.
- Studio gave clearer guidance for both fields on Prod Aug 25.

Test: write a distinctive fact into `worldBackground`, start a new game, and check whether generated NPCs, locations and quests reflect it; do the same for `questGenerationGuidance` with a quest-heavy session. Remember that running games keep their original world text.

- Tested (v38, prod, round 6, Dec 9, 2026): `questGenerationGuidance` ("every new quest title begins with Saltwork") was followed by all four generated quests seen across three games.
- Round 6 (Dec 9, 2026) did not settle it: a `worldBackground` fact (blue street lamps) did not come up in one daytime visit.

## Pitfalls

- **Over the limit.** 5,000 characters at publish; a draft can hold 7,500 and then fail to publish.
- **Missing `worldBackground`.** It is required; send `""` if unused.
- **Testing in an old game.** Games in progress keep the world they started with.

## Branch notes

Same defaults, limits and validator answers on prod, beta and alpha (2026-12-08, no differences).

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`aiInstructions` setting](ai-instructions.md)
- [`authorSeeds` setting](author-seeds.md), [`characterArchetypes` setting](character-archetypes.md)
- [Working with the v38 entity format](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html)

## Evidence

- Blank-world `storySettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/storySettings.json`).
- `POST /validate` length probes Dec 8, 2026, draft and publish (wiki ai-instructions, limits).
- Official OpenAPI: `worldBackground` appears only in image-generation requests.
- Field survey, 2 real worlds per branch.
- Patch note: Prod Aug 25.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 6, M1, M6.
