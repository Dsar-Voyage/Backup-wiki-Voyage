---
id: setting/gameplayMusicSettings
kind: setting
title: "gameplayMusicSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html
---
# gameplayMusicSettings

## What it is

`gameplayMusicSettings` is the world's music catalog: families of interchangeable tracks, each tied to situations (cues) or mood tags, plus the family used during character creation. Triggers can pin a family with `music-track-set`.

## Where it lives

`initialGameState.gameplayMusicSettings`, a top-level world setting (Studio shows it as `settings/audio.json`, and validator messages name that file). `characterCreationMusic` (`"fantasy"` or `"nonfantasy"`) is a separate top-level setting. Effects `music-track-set` and `music-track-clear` refer to family ids.

## Shape

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| `characterCreationTrackId` | string | yes | must name a family in `tracks`, else `gameplay-music.character-creation-track-missing`; blank world: `CharacterCreationFantasy` |
| `tracks` | object of families | yes | at least one family, else `gameplay-music.empty-catalog` |
| `tracks.{id}` | object | | a family; the key is its id (case matters) |
| `tracks.{id}.variants` | array | yes, 1 or more | else `gameplay-music.empty-variants` |
| `tracks.{id}.matchTags` | array of strings | no | contextual selection by mood |
| `tracks.{id}.cues` | array | no | allowed: `character-creation`, `combat`, `travel`, `near-death`, `dying`, `dead`, `recovery`; anything else is an error |
| `tracks.{id}.variants[].url` | string | one of the URLs is required | one track for every situation |
| `variants[].narrationUrl` | string | | version played during narration |
| `variants[].gameplayUrl` | string | | version played during play |
| `variants[].title` | string | no | |
| `variants[].recordingNames` | object `{ main, narration, gameplay }` strings | no | all optional |

- Each variant needs at least one HTTPS link (`gameplay-music.variant-without-url`); `http://` links and bare file names fail with `gameplay-music.non-https-url`. Any HTTPS link passed, including other hosts and `.flac`; whether the game plays other hosts or formats is untested.
- Blank world: 21 families: `CharacterCreationFantasy`, `CharacterCreationFuturistic`, `Investigatory`, `Apprehensive`, `Awestruck`, `Calm`, `Dead`, `Distraught`, `Eulogizing`, `Exuberant`, `Fighting`, `Happy`, `Morose`, `Pursued`, `Spooked`, `Triumphant`, `Unconscious`, `Travelling`, `Near_Dead`, `Dying`, `Recover`. Cue owners: `combat` Fighting, `travel` Travelling, `near-death` Near_Dead, `dying` Dying, `dead` Dead, `recovery` Recover, `character-creation` the two CharacterCreation families. Other families have `matchTags` only.
- About 70 guessed field names at family, variant and setting level (lyrics, loop, volume, ...) all drew `game-state.schema.unknown-field`. The catalog.py stub lists only `variants[].url`; the other URL fields come from the blank world and the wiki.
- Music uploads and generation return a link only; you place it in a variant and save with the safe edit flow. The server shortens image links but keeps music links in full.

```json
"gameplayMusicSettings": {
  "characterCreationTrackId": "HarborTheme",
  "tracks": {
    "HarborTheme": {
      "cues": ["character-creation"],
      "variants": [{ "url": "https://example.com/music/harbor-theme.mp3" }]
    }
  }
}
```

Validated at draft and publish on prod, beta and alpha on the starter world, with two music triggers (wiki music-and-audio, 2026-12-08). Replacing the catalog removes the stock families, so a later `music-track-set` of `"Fighting"` fails with `gameplay-music.trigger-track-missing`.

## How it works in play

Mostly not tested.
- Field notes: the 0 HP flow plays the cues `near-death`, `dying`, `dead` and `recovery`; `music-track-set` overrides contextual music until `music-track-clear`; one pinned track per release is wise, with a flag so the release fires once (v37).
- A `music-track-set` for a grief theme validated on production (field notes).
- Patch notes: character creation cycles through all of its music tracks (Prod Oct 27).

Not tested yet: how `matchTags` and `cues` pick music, how a pinned family interacts with them, whether files on other hosts or formats play, how `characterCreationMusic` relates to `characterCreationTrackId`, and whether a pinned track survives a save reload.

- Tested (v38, prod, round 6, Dec 9, 2026): (state only, audio muted) a `music-track-set` family persisted across a reload; `music-track-clear` removed the override and left the party track.

## Pitfalls

- **Replacing the catalog** deletes the stock families; keep any you reference.
- **Case matters** in family ids (`"calm"` failed where `"Calm"` passed).
- **A family needs one variant with a link**; an empty variant fails.
- **Leaving `characterCreationTrackId` pointing at a removed family** is an error.
- **Music links are not rehosted automatically.** Upload through the API and use the returned `musicUrl` within 24 hours.

## Branch notes

Same blank-world catalog and validator answers on prod, beta and alpha (2026-12-08, no differences). World music settings came with the Alpha Jul 29 and Beta Aug 3 notes; Studio upload Prod Sep 28, library Oct 12, Treblo generation Nov 19, API music generation Dec 2.

## Related

- [Music and audio](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/music-and-audio.html)
- [`music-track-set` effect](../effects/music-track-set.md), [`music-track-clear` effect](../effects/music-track-clear.md)
- [`death` setting](death.md)
- [Voices and voice tags](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/voices.html)

## Evidence

- Blank-world `gameplayMusicSettings` and `characterCreationMusic`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/gameplayMusicSettings.json`).
- `POST /validate` probes Dec 8, 2026: families, cues, links, guessed names, music effects (wiki music-and-audio).
- Official OpenAPI and agent guide, direct music upload flow and music generation.
- Field survey, 2 real worlds per branch (40 families, 125 variant URLs).
- Patch notes: Alpha Jul 29, Beta Aug 3, Prod Sep 28, Oct 12, Oct 27, Nov 19, Dec 2.
- Field notes, Music (v37).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 8.
