# Trigger effect `player-abilities` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-abilities

- <a id="f-effects-player-abilities-operator"></a>`operator`: `add` | `remove`, required [validator]
- <a id="f-effects-player-abilities-value"></a>`value`: string, required [validator]
- <a id="f-effects-player-abilities-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-abilities", "operator": "add", "value": "abil0001"}
```

### What it is

A trigger effect that gives the player an ability or takes one away. A creator uses it to unlock a power at a story beat or a level, or to remove one after a curse or a loss. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`. The validator gives a `QuestTrigger` the same effect list, and a quest's `onCompleteEffects` takes the same shapes (`Quest` record). `value` is the id of an `Ability` record. [validator 2026-12-23]

### Shape

No source says which players an effect reaches when `target` is left out. It only matters with more than one player. [validator 2026-12-23]

Validated alone at the draft stage on prod, beta and alpha (probe 2026-12-08). A starter-world trigger with `"target": "satisfyingPlayers"` and a `player-level` condition validated at draft and publish on all three branches (2026-12-08). [validator 2026-12-08]

### How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): `add` showed the ability unlocked with a Use button even with a `characterLevel` 10 requirement at level 1; no tier label. Use applied the ability's own bonus and showed its cooldown. `remove` took it off. [tested prod v38 2026-12-09] [retest due]

Not tested yet: `satisfyingPlayers` against `allPlayers` (multiplayer). [not yet tested]

### Pitfalls

- A `value` that is not an Ability id is not an error. The validator warns `game-state.invariant.invalid-reference`; check the id yourself. [validator 2026-12-23]
- `player-abilities` is not a condition type. The validator rejects it there (conditions for the player side are `player-level`, `skill-value`, `player-resource`, `player-traits`). [validator 2026-12-23]
- JSON has no function type, so the `<function1>` value the validator lists for other `player-*` effects does not apply here (`value` is a plain string). [validator 2026-12-23]

### Branch notes

Same shape on prod, beta and alpha. The patch notes say triggers can grant and remove abilities (prod 2026-10-27), for all players or only players who meet the trigger's conditions (alpha 2026-10-28). [patch note, untested]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026: shape, operators `add`/`remove`, optional `target`.
- Wiki article "Levels, XP, abilities and resources": starter-world records and triggers validated, draft and publish, all branches, Dec 8, 2026.
- Patch notes: prod Oct 27, 2026, alpha Oct 28, 2026 (see links above).
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M6 step 5.
