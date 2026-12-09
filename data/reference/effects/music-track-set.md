---
id: effect/music-track-set
kind: effect
title: "music-track-set"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html
---
# music-track-set

## What it is

Pins one music family so it plays instead of the contextual music until a clear. Use it for a boss theme or a story moment.

## Where it lives

A trigger effect in `TriggerDefinition.effects`. `trackId` names a key of `initialGameState.gameplayMusicSettings.tracks`. Every world has the stock catalog (for example `Calm`, `Fighting`).

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"music-track-set"` |
| `trackId` | string | yes | A family key in `tracks`, matching case |

```json
{ "type": "music-track-set", "trackId": "Calm" }
```

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. `Calm` and `Fighting` validated with no other change; a trigger with an `npc-in-combat` condition and `Fighting` validated on all three branches. An empty `trackId` passed validation. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): (state only, audio muted) `trackId` "Calm" set Party Music Track Calm and a Music Track Override Calm; both survived a reload.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): `trackId` "" is valid; an unknown family or wrong case ("calm") fails with `gameplay-music.trigger-track-missing`.

Not tested yet: playback (audio was muted), a combat cue against a set family, an empty `trackId` in play, how `matchTags` and `cues` interact with a set family.

## Pitfalls

- **Unknown family:** error `gameplay-music.trigger-track-missing`: `Trigger container "trig0001" references music family "trck0001", which is not present in settings/audio.json.` Add the family or use a stock one.
- **Case matters:** `"calm"` failed, `"Calm"` passed.
- **Replacing the catalog removes the stock families**, so `"Fighting"` then fails with the same error.
- Note the stock spelling "Travelling" (field notes note).

## Branch notes

Same on prod, beta and alpha. Announced alpha July 29 and beta August 3, 2026.

## Related

- [`music-track-clear`](music-track-clear.md)
- [`npc-in-combat` condition](../conditions/npc-in-combat.md)
- [Music and audio](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Validator probes: stock family, wrong case, missing family, replaced catalog (the “Music and audio” article, Dec 8, 2026).
- Patch notes: alpha July 29, beta August 3, 2026.
- Field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 8, probe P10.
