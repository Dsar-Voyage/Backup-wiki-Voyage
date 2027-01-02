---
title: "Music and audio"
section: reference
branches: [prod, beta, alpha]
verified: 2027-01-02
evidence:
  - "Blank-world characterCreationMusic and gameplayMusicSettings on each branch, fetched 2026-12-08"
  - "Validator probes of music settings and the music effects (POST /validate, draft and publish) on prod, beta and alpha, 2026-12-08"
  - "Official Creator API description and agent guide, music upload and music generation sections (including the vocals request field and the note that data.lyrics can be saved with the track), fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha July 29 and Beta August 3, 2026 (world music settings); Production September 28 to December 2, 2026 (Studio and API music, muting)"
  - "Observed on a production draft, November 2026: music links kept in full when the server shortened image links"
  - "POST /validate, 2026-12-08: a music family and a variant sent as numbers on prod (the validator prints their types), and a second set of 39 guessed field names on a variant and on gameplayMusicSettings on prod and alpha"
  - "Live play on a private production test world (engine v38), round 6, Dec 9, 2026: music-track-set Calm set the track and an override that survived a reload; music-track-clear removed the override and left the track; audio not heard"
  - "POST /validate on the starter world, prod and beta (v39 compatibility revision 24) and alpha (revision 30), 2026-12-23, nothing saved: the two triggers below with their names in Name, sent without this page's music settings: the name shape was accepted and the only error was gameplay-music.trigger-track-missing, because the tracks were not in that test world; Voyage patch notes of December 22, 2026 (Production, 2.69.3)"
  - "POST /validate on the starter world, prod (v39 compatibility revision 24) and alpha (revision 34), 2027-01-02, nothing saved: both music effects with missing, empty, space-only, unknown, wrong-case and wrong-type trackId, and two music effects in one trigger"
summary: "Where a world's music lives, what a music family holds, how the music-track-set and music-track-clear effects work, and a tested setup that makes music-track-set validate."
---
A world's music is two settings in `initialGameState`: `characterCreationMusic` and `gameplayMusicSettings`. Studio shows the same data as the file `settings/audio.json`, and the validator names that file in its messages. Triggers change the music with two effects, `music-track-set` and `music-track-clear`. Creator-provided sound effects and ambience are not supported ([Alpha, July 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1532172901753815161)).

Voices are a separate system. See [Voices and voice tags](voices.md).

## The music settings

| Field | Type | Notes |
| --- | --- | --- |
| [`characterCreationMusic`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/characterCreationMusic.html) | `"fantasy"` or `"nonfantasy"` | The blank world has `"fantasy"`. Any other value is an error. Leaving the field out validated on every branch. |
| [`gameplayMusicSettings`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/settings/gameplayMusicSettings.html) | object | Required. Without it the validator returns `game-state.schema.invalid-value`. |
| `gameplayMusicSettings.characterCreationTrackId` | string | Required. It must name a family in `tracks`, or you get `gameplay-music.character-creation-track-missing`. The blank world uses `CharacterCreationFantasy`. |
| `gameplayMusicSettings.tracks` | object of music families | Keys are family ids. It needs at least one family (`gameplay-music.empty-catalog`). |

The July 29 alpha notes and the August 3 beta notes describe the system ([Beta, August 3](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1533961676813242461)). `characterCreationTrackId` picks the family for character creation. Each family is a set of interchangeable playback variants.

## What a music family holds

| Field | Type | Notes |
| --- | --- | --- |
| `variants` | array of variants | Required, with at least one entry (`gameplay-music.empty-variants`). |
| `matchTags` | array of strings | Optional. The notes say these enable contextual selection. |
| `cues` | array | Optional. Allowed values: `character-creation`, `combat`, `travel`, `near-death`, `dying`, `dead`, `recovery`. Anything else is an error. The health states behind the last four are in [Endings, death and permadeath](endings-and-death.md#the-death-setting). |

Each variant needs at least one HTTPS link (`gameplay-music.variant-without-url`):

| Field | Notes |
| --- | --- |
| `url` | One track for every situation. |
| `narrationUrl` | The version played during narration. |
| `gameplayUrl` | The version played during play. |
| `title` | Optional string. |
| `recordingNames` | Optional object with `main`, `narration` and `gameplay` strings. |

When a family is the wrong type, the validator prints its type in two parts. The optional part holds only `matchTags` and `cues`. The required part starts with `variants` and is cut off inside it, but a family with only `variants` validates, so no other field is required. The validator's type of a variant is cut short after `gameplayUrl`, so a variant may accept more fields. `recordingNames` is an object whose `main`, `narration` and `gameplay` strings are all optional.

We tried about 30 likely names, including `lyrics`, `name`, `loop` and `volume`, at the family and variant level. On 2026-12-08 we tried a second set of 39 names, some of them repeats, on a variant and on `gameplayMusicSettings` itself, on prod and alpha, such as `lyric`, `lyricsText`, `songLyrics`, `vocals`, `generator`, `prompt` and `duration`. Every one got the warning `game-state.schema.unknown-field`. The official agent guide says a generated track's lyrics can be saved with the track (see below), but we have not found a field for them. A variant with only `narrationUrl` or only `gameplayUrl` validated.

The `title` and `recordingNames` fields seem to match the song names and the Main, Gameplay and Narration recording slots in Studio's music editor ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964); [Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)). We have not checked that in Studio.

## The stock catalog

The blank world on every branch ships 21 families: `CharacterCreationFantasy`, `CharacterCreationFuturistic`, `Investigatory`, `Apprehensive`, `Awestruck`, `Calm`, `Dead`, `Distraught`, `Eulogizing`, `Exuberant`, `Fighting`, `Happy`, `Morose`, `Pursued`, `Spooked`, `Triumphant`, `Unconscious`, `Travelling`, `Near_Dead`, `Dying` and `Recover`.

Each stock cue belongs to one stock family:

| Cue | Stock family |
| --- | --- |
| `character-creation` | `CharacterCreationFantasy`, `CharacterCreationFuturistic` |
| `combat` | `Fighting` |
| `travel` | `Travelling` |
| `near-death` | `Near_Dead` |
| `dying` | `Dying` |
| `dead` | `Dead` |
| `recovery` | `Recover` |

The other gameplay families have `matchTags` only.

## The music effects

| Effect | Shape | Notes |
| --- | --- | --- |
| [`music-track-set`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-music-track-set) | `{ "type": "music-track-set", "trackId": string }` | Selects a family and keeps it ([Alpha, July 29](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1532172901753815161)). `trackId` must be a key in `tracks`, matching case: `"calm"` failed where `"Calm"` passed. |
| [`music-track-clear`](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-music-track-clear) | `{ "type": "music-track-clear" }` | Returns to contextual music. Adding `trackId` only gets an unknown-field warning. |

A `trackId` that names no family fails with this error:

```text
gameplay-music.trigger-track-missing: Trigger container "trig0001" references music family "trck0001", which is not present in settings/audio.json.
```

The example on the [effects page](https://dsar-voyage.github.io/Backup-wiki-Voyage/effects.html#e-music-track-set) therefore uses the stock family `Calm`. An empty or space-only `trackId` passed validation, the publish stage included, and so did two `music-track-set` effects in one trigger. We have not tested what either does in play. The [World checker](https://dsar-voyage.github.io/Backup-wiki-Voyage/checker.html) lists the empty ones.

What the game state showed in a round 6 prod test (December 2026; audio was muted, so this is state only): `music-track-set` `Calm` set the party's music track and a Music Track Override, both kept after reloading the game. `music-track-clear` removed the override; the track itself still read `Calm` the next turn.

## Making music-track-set validate

Every world already has the stock catalog, so `"trackId": "Calm"` or `"Fighting"` validates with no other change. To use your own music, add a family to `tracks` and name it in the effect.

Add this family to `initialGameState.gameplayMusicSettings.tracks`, next to the stock ones:

```json
"HarborTheme": {
  "matchTags": ["harbor", "docks", "fishing"],
  "variants": [
    {
      "narrationUrl": "https://example.com/music/harbor-narration.mp3",
      "gameplayUrl": "https://example.com/music/harbor-gameplay.mp3"
    }
  ]
}
```

Then add these two triggers to `entities`:

```json
"trig0101": {
  "id": "trig0101",
  "components": {
    "TriggerDefinition": {
      "conditions": [{ "type": "story", "query": "The player walks out onto the docks" }],
      "effects": [{ "type": "music-track-set", "trackId": "HarborTheme" }]
    },
    "Name": { "name": "Harbor music on" },
    "Template": {}
  }
},
"trig0102": {
  "id": "trig0102",
  "components": {
    "TriggerDefinition": {
      "conditions": [{ "type": "story", "query": "The player leaves the docks" }],
      "effects": [{ "type": "music-track-clear" }]
    },
    "Name": { "name": "Harbor music off" },
    "Template": {}
  }
}
```

With our starter world, this validated at the draft and publish stages on prod, beta and alpha with no errors or warnings.

You can also replace the whole catalog with your own families. This smallest catalog validated with the same two triggers on all three branches, at both stages:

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

Replacing the catalog removes the stock families. After that, a trigger that sets `"Fighting"` fails with `gameplay-music.trigger-track-missing`. With the stock catalog in place, a trigger with an [`npc-in-combat`](https://dsar-voyage.github.io/Backup-wiki-Voyage/conditions.html#c-npc-in-combat) condition and `{ "type": "music-track-set", "trackId": "Fighting" }` validated on all three branches. The alpha notes give boss music as a use for combat triggers ([Alpha, September 17](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1550271635330695208)).

## What the validator checks on links

- `http://` links and bare file names fail with `gameplay-music.non-https-url`.
- Any HTTPS link passed, including one on another host and one ending in `.flac`. The patch notes name HTTPS MP3, OGG or WAV files. Whether the game plays a file hosted elsewhere or in another format is untested. The validator does not decide that.
- On a production draft in November 2026, the server shortened image links to `uploads/...` but kept music links in full.

## Getting a music link

Music uploads and generation return a link. They do not edit the world, so you put the link in a variant yourself and save with the conditional replace flow.

- **Upload:** [`POST /uploads/music`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-uploads-music), then PUT the file, then [finalize](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-uploads-music-uploadid-finalize) to get `data.musicUrl`. The API converts the audio to MP3. The official guide says to put the link in a variant's `url` or `narrationUrl`. Unsaved uploads expire after 24 hours. For size and daily caps, see [Limits](limits.md). World trailers use their own upload flow; see [Trailers and gameplay videos](trailers-and-videos.md).
- **Generate:** [`POST /worlds/{shortId}/music`](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/api.html#endpoint-post-worlds-shortid-music) with a `prompt` (1 to 1,200 characters) and a `length` (`loop`, `minute` or `song`). The optional `vocals` is a boolean, `false` by default. The optional `generator` is `lyria` (the default), `elevenlabs`, `stable-audio` or `treblo`, and Lyria makes loops only. It needs a paid plan and uses Usage. It came to the production API on [December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964). The response can include `data.lyrics`, and the official agent guide says it "can be saved with the track". Our validator probes disagree so far: `lyrics` on a family or a variant drew `game-state.schema.unknown-field` on all three branches, and so did every other lyrics-like name we tried (see [What a music family holds](#what-a-music-family-holds)). We have not found where lyrics are stored.

In Studio you can upload music ([September 28](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1554225141062307870)), pick from Latitude's music library ([October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)), and generate with Treblo ([November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). Character creation cycles through all of its music tracks instead of repeating one ([October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)).

## Not tested

- How `matchTags` and `cues` pick music during play, and how a set family interacts with them.
- How `characterCreationMusic` relates to `characterCreationTrackId`.
- What players hear: our round 6 test read the game state with audio muted. The set track survived a reload there.

Players can mute Voyage: the notes say music in other apps keeps playing when Voyage is muted ([Prod, November 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1566920885154349246)). We found no note of a music-only control; the narration mute is separate ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). See [What players control](player-settings.md).
