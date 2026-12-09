---
id: setting/tipSettings
kind: setting
title: "tipSettings"
branches: [prod, beta, alpha]
status: documented
tested: none
updated: 2026-12-09
published_because: [official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# tipSettings

## What it is

`tipSettings` controls the short tips shown while a turn loads: the list of tips, whether they show at all, and how often. Tips are off by default.

## Where it lives

`initialGameState.tipSettings`, a top-level world setting. Players can also hide tips with their own Show New Player Tips setting.

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `tips` | array of strings | yes | 59 tips (longest 140 characters), for example about typing freely, "Ask the Narrator", and `@` mentions |
| `tipDisplayEnabled` | boolean | yes | `false` |
| `tipTurnInterval` | number | yes | `5` |
| `tipMinimumTurns` | number | yes | `1` |
| `tipMaximumTurns` | number | yes | `50` |

- The validator checks types only. An empty list, 500 tips, a single 60,000-character tip, an interval of 0 or -1, and a minimum above the maximum all validated.
- An unknown field is a `game-state.schema.unknown-field` warning.
- Survey: both worlds per branch carry every field.

```json
"tipSettings": {
  "tips": ["Use the Ask the Narrator command when you are stuck."],
  "tipDisplayEnabled": true,
  "tipTurnInterval": 5,
  "tipMinimumTurns": 1,
  "tipMaximumTurns": 50
}
```

Not validated as written (shortened tip list, display switched on). The blank-world value validated at draft and publish on all three branches (2026-12-08).

## How it works in play

Not tested yet. Patch notes only: tips stay off unless enabled (Prod Oct 19); turn tips follow these settings for whether they show, when they appear and how often they repeat, and skipped turns do not use up a tip (Alpha Oct 14); players who turn off Show New Player Tips also hide tips during turn loading (Prod Sep 28). No source defines what `tipMinimumTurns` and `tipMaximumTurns` bound exactly. Test: enable tips with a unique tip, interval 2, and watch loading screens across 10 turns in a new game; then vary the minimum and maximum.

- Round 6 (Dec 9, 2026) did not settle it: tips never showed, though the game state's Remaining Tips rotated (ONE,TWO,THREE to TWO,THREE,ONE). The a test account had New Player Tips off in Settings > User Interface, which may hide them.

## Pitfalls

- **Tips never show**: `tipDisplayEnabled` is `false` by default, and a player may also have tips off.
- **Impossible values** (minimum above maximum, interval 0) validate; the engine's reaction is unknown.
- **Removing a field** is an error; send all five.

## Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). Prod has the default-off and player-setting notes; Alpha has the interval and repeat description.

## Related

- [What players control](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/player-settings.html)
- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [`otherSettings` setting](other-settings.md)

## Evidence

- Blank-world `tipSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/tipSettings.json`).
- `POST /validate` probes Dec 8, 2026: empty list, 500 tips, long tip, interval 0 and -1, minimum above maximum (wiki ai-instructions).
- Field survey, 2 real worlds per branch.
- Patch notes: Prod Oct 19, Alpha Oct 14, Prod Sep 28.
