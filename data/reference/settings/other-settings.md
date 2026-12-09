---
id: setting/otherSettings
kind: setting
title: "otherSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38; 2026-11-13 v37 (field notes; branch not recorded)
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html
---
# otherSettings

## What it is

`otherSettings` holds a few world-wide switches and numbers that fit nowhere else: NPC health scaling, whether the game opens in Visual Novel Mode, and whether the NPC intents pass always runs.

## Where it lives

`initialGameState.otherSettings`, a top-level world setting. NPC health feeds every NPC (a per-NPC `healthMultiplier` beside it, see field notes). `alwaysRunNPCIntents` relates to the `generateNPCIntents` task.

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `npcHealthPerLevel` | number | yes | `12` |
| `npcMinHealth` | number | yes | `66` |
| `visualNovelModeByDefault` | boolean | no | `true` |
| `alwaysRunNPCIntents` | boolean | no | `false` |

- Any number passed: 0, -5, 1.5 for `npcHealthPerLevel`; 0 and 1,000,000 for `npcMinHealth`.
- An unknown field in `otherSettings` is a `game-state.schema.unknown-field` warning. `maxPlayers`, `newGamePlus` and `defaultDifficulty` were tried and drew that warning: no such settings exist.
- Survey: both worlds carry the two numbers; one stores `visualNovelModeByDefault`; neither stores `alwaysRunNPCIntents`.
- The `catalog.py` stub lists only the first three fields; `alwaysRunNPCIntents` is in the blank world and the wiki.

```json
"otherSettings": {
  "npcHealthPerLevel": 12,
  "npcMinHealth": 66,
  "visualNovelModeByDefault": true,
  "alwaysRunNPCIntents": false
}
```

Blank-world value; validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

- **NPC health** (field notes, v37, 2026-11-13): `(npcHealthPerLevel x level + npcMinHealth) x tier multiplier`, filled in at the start of the game for every record. Tier multipliers seen: weak 0.5, trivial 0.15, elite 1.5, boss 1.7, mythic 1.85. With 8 per level + 66, a level-1/2 player ended most fights in one or two hits; with 20 + 180 a level-3 thug took five hits and fights ended by capture, a referee or surrender rather than at zero. Per-NPC `healthMultiplier` (0.1 to 100) sits beside these settings (v37, 2026-11-23).
- **`visualNovelModeByDefault`**: patch notes only. New worlds open in Visual Novel Mode (Prod Sep 28); since Dec 5 a player's own choice carries over to every game they start, so the world default applies only until they choose.
- **`alwaysRunNPCIntents`**: patch notes only. Off in new worlds and remixes, on in existing worlds (Alpha Nov 16); cannot be changed during a live game (Prod Nov 19). Since late 2026 intents handle combat, so empty intents after a fight are expected.

- Tested (v38, prod, round 6, Dec 9, 2026): the health formula holds: weak level 3 = (12 x 3 + 66) x 0.5 = 51; trivial level 3 = 102 x 0.15 = 15.3, shown 15; weak level 40 = 546 x 0.5 = 273; average level 1 = 78; other average NPCs 90.
- Tested (v38, prod, round 6, Dec 9, 2026): with `alwaysRunNPCIntents` true, the NPC intent model result held `Intents []` on every non-fight turn read.

Not tested yet: `visualNovelModeByDefault` false in a new game (an account setting), `alwaysRunNPCIntents` true vs false on the same world.

## Pitfalls

- **Raising NPC health for one boss** by editing the world-wide numbers makes every NPC tankier; use the per-NPC multiplier.
- **Old worlds** may have `alwaysRunNPCIntents` on; check before blaming the narrator.
- **Looking for difficulty or player-count switches here.** They do not exist.

## Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). `alwaysRunNPCIntents` announced Prod Nov 17, Alpha Nov 16; Beta first named it in a fix on Nov 18. NPC health tuning was announced on Beta May 21 without field names.

## Related

- [AI task instructions and generation settings](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/ai-instructions.html)
- [Narrator instructions and NPC intents](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-and-intents.html)
- [What players control](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/player-settings.html)
- [Game modes and difficulty](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/game-modes.html)
- [`NPC` record](../components/npc.md)
- [`aiInstructions` setting](ai-instructions.md)

## Evidence

- Blank-world `otherSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/otherSettings.json`).
- `POST /validate` probes Dec 8, 2026: number values, unknown fields (wiki ai-instructions, game-modes).
- Field survey, 2 real worlds per branch.
- Patch notes: Beta May 21, Alpha Nov 16, Prod Nov 17, Beta Nov 18, Prod Nov 19, Prod Sep 28, Prod Dec 5.
- Field notes: NPC health formula (v37, Nov 13, 2026), `healthMultiplier` (Nov 23, 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 step 1, M4 step 5, M8 step 10.
