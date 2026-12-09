# Trigger effect `music-track-set` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-09 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## music-track-set

- <a id="f-effects-music-track-set-trackId"></a>`trackId`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "music-track-set", "trackId": "Calm"}
```

### What it is

Pins one music family so it plays instead of the contextual music until a clear. Use it for a boss theme or a story moment. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects`. `trackId` names a key of `initialGameState.gameplayMusicSettings.tracks`. Every world has the stock catalog (for example `Calm`, `Fighting`). [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. `Calm` and `Fighting` validated with no other change; a trigger with an `npc-in-combat` condition and `Fighting` validated on all three branches. An empty `trackId` passed validation. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

Not tested yet in play. The patch notes say it persistently selects a family; one field notes note says it overrides contextual music until `music-track-clear` runs and another says a grief-theme trigger validated but was not yet seen playing (2026-10-27). Test: set a family, check it plays through a combat cue, save and reload, and clear it. Also untested: what an empty `trackId` does, and how `matchTags` and `cues` interact with a set family. [not yet tested]

### Pitfalls

- **Unknown family:** error `gameplay-music.trigger-track-missing`: `Trigger container "trig0001" references music family "trck0001", which is not present in settings/audio.json.` Add the family or use a stock one. [validator 2026-12-09]
- **Case matters:** `"calm"` failed, `"Calm"` passed. [not yet tested]
- **Replacing the catalog removes the stock families**, so `"Fighting"` then fails with the same error. [validator 2026-12-09]
- Note the stock spelling "Travelling" (field notes note). [not yet tested]

### Branch notes

Same on prod, beta and alpha. Announced alpha July 29 and beta August 3, 2026. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes: stock family, wrong case, missing family, replaced catalog (the “Music and audio” article, Dec 8, 2026).
- Patch notes: alpha July 29, beta August 3, 2026.
- Field notes.
