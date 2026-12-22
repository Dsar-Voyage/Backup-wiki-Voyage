# World setting `otherSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## otherSettings

### What it is

`otherSettings` holds a few world-wide switches and numbers that fit nowhere else: NPC health scaling, whether the game opens in Visual Novel Mode, and whether the NPC intents pass always runs. [official]

### Where it lives

`initialGameState.otherSettings`, a top-level world setting. NPC health feeds every NPC (a per-NPC `healthMultiplier` beside it, see field notes). `alwaysRunNPCIntents` relates to the `generateNPCIntents` task. [tested prod v38 2026-12-09] [retest due]

### Fields

- <a id="f-setting-otherSettings-npcHealthPerLevel"></a>`npcHealthPerLevel` (number): Blank-World Default: `12`
- <a id="f-setting-otherSettings-npcMinHealth"></a>`npcMinHealth` (number): Blank-World Default: `66`
- <a id="f-setting-otherSettings-visualNovelModeByDefault"></a>`visualNovelModeByDefault` (boolean): Blank-World Default: `true`
- <a id="f-setting-otherSettings-alwaysRunNPCIntents"></a>`alwaysRunNPCIntents` (boolean): Blank-World Default: `false`

Official default [official]:

```json
{
 "npcHealthPerLevel": 12,
 "npcMinHealth": 66,
 "visualNovelModeByDefault": true,
 "alwaysRunNPCIntents": false
}
```

### Shape

- Any number passed: 0, -5, 1.5 for `npcHealthPerLevel`; 0 and 1,000,000 for `npcMinHealth`. [validator 2026-12-21]
- An unknown field in `otherSettings` is a `game-state.schema.unknown-field` warning. `maxPlayers`, `newGamePlus` and `defaultDifficulty` were tried and drew that warning: no such settings exist. [validator 2026-12-21]
- Survey: both worlds carry the two numbers; one stores `visualNovelModeByDefault`; neither stores `alwaysRunNPCIntents`. [survey]
- The `catalog.py` stub lists only the first three fields; `alwaysRunNPCIntents` is in the blank world and the wiki. [official]

```json
"otherSettings": {
  "npcHealthPerLevel": 12,
  "npcMinHealth": 66,
  "visualNovelModeByDefault": true,
  "alwaysRunNPCIntents": false
}
```

Blank-world value; validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

- **NPC health** (field notes, v37, 2026-11-13): `(npcHealthPerLevel x level + npcMinHealth) x tier multiplier`, filled in at the start of the game for every record. Tier multipliers seen: weak 0.5, trivial 0.15, elite 1.5, boss 1.7, mythic 1.85. With 8 per level + 66, a level-1/2 player ended most fights in one or two hits; with 20 + 180 a level-3 thug took five hits and fights ended by capture, a referee or surrender rather than at zero. Per-NPC `healthMultiplier` (0.1 to 100) sits beside these settings (v37, 2026-11-23). [tested v37 2026-11-23] [retest due]
- **`visualNovelModeByDefault`**: patch notes only. New worlds open in Visual Novel Mode (Prod Sep 28); since Dec 5 a player's own choice carries over to every game they start, so the world default applies only until they choose. [patch note, untested]
- **`alwaysRunNPCIntents`**: patch notes only. Off in new worlds and remixes, on in existing worlds (Alpha Nov 16); cannot be changed during a live game (Prod Nov 19). Since late 2026 intents handle combat, so empty intents after a fight are expected. [patch note, untested]
- Tested (v38, prod, round 6, Dec 9, 2026): the health formula holds: weak level 3 = (12 x 3 + 66) x 0.5 = 51; trivial level 3 = 102 x 0.15 = 15.3, shown 15; weak level 40 = 546 x 0.5 = 273; average level 1 = 78; other average NPCs 90. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): with `alwaysRunNPCIntents` true, the NPC intent model result held `Intents []` on every non-fight turn read. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `visualNovelModeByDefault` false in a new game (an account setting), `alwaysRunNPCIntents` true vs false on the same world. [not yet tested]

### Pitfalls

- **Raising NPC health for one boss** by editing the world-wide numbers makes every NPC tankier; use the per-NPC multiplier. [tested prod v38 2026-12-09] [retest due]
- **Old worlds** may have `alwaysRunNPCIntents` on; check before blaming the narrator. [tested prod v38 2026-12-09] [retest due]
- **Looking for difficulty or player-count switches here.** They do not exist. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same defaults and validator answers on prod, beta and alpha (2026-12-08, no differences). `alwaysRunNPCIntents` announced Prod Nov 17, Alpha Nov 16; Beta first named it in a fix on Nov 18. NPC health tuning was announced on Beta May 21 without field names. [patch note, untested]

Evidence:
- Blank-world `otherSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/otherSettings.json`).
- `POST /validate` probes Dec 8, 2026: number values, unknown fields (wiki ai-instructions, game-modes).
- Field survey, 2 real worlds per branch.
- Patch notes: Beta May 21, Alpha Nov 16, Prod Nov 17, Beta Nov 18, Prod Nov 19, Prod Sep 28, Prod Dec 5.
- Field notes: NPC health formula (v37, Nov 13, 2026), `healthMultiplier` (Nov 23, 2026).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M7 step 1, M4 step 5, M8 step 10.
