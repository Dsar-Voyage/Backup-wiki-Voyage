---
id: effect/music-track-clear
kind: effect
title: "music-track-clear"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html
---
# music-track-clear

## What it is

Returns the music to contextual selection after `music-track-set` pinned a family. Use it to release a pinned track.

## Where it lives

A trigger effect in `TriggerDefinition.effects`. It undoes `music-track-set`. Music families live in `initialGameState.gameplayMusicSettings.tracks`.

## Shape

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `type` | string | yes | `"music-track-clear"` |

```json
{ "type": "music-track-clear" }
```

Validated bare on prod, beta and alpha (probe 2026-12-08, draft and publish for the wiki's music triggers). Adding a `trackId` to it only draws an unknown-field warning. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied).

## How it works in play

Not tested yet. The patch notes say it restores contextual (mood-matched) music. The field notes advise one release per pinned track: `music-track-set` overrides contextual music until a clear runs, so use a flag so the clear fires once, because a stray later clear would release another event's pinned track. Test: set a track, play two turns, clear, and confirm the contextual cue returns; also reload the save between.

## Pitfalls

- **Stray clears** release other events' pinned tracks. Guard each clear with its own flag.
- **Extra `trackId`** only produces an unknown-field warning and is ignored.

## Branch notes

Same on prod, beta and alpha. Announced with world music settings on alpha July 29 and beta August 3, 2026.

## Related

- [`music-track-set`](music-track-set.md)
- [Music and audio](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html)

## Evidence

- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Patch notes: alpha July 29, beta August 3, 2026 (restores contextual music).
- Field notes note: field notes.
