# Trigger effect `player-skill` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## player-skill

- <a id="f-effects-player-skill-operator"></a>`operator`: `add` | `subtract` | `set`, required [validator]
- <a id="f-effects-player-skill-value"></a>`value`: number, required [validator]
- <a id="f-effects-player-skill-skill"></a>`skill`: string, required [validator]
- <a id="f-effects-player-skill-target"></a>`target`: `allPlayers` | `satisfyingPlayers`, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "player-skill", "operator": "add", "value": 1, "skill": "athletics"}
```

### What it is

A trigger effect that raises, lowers or sets one of the player's skills, and adds the skill if the player lacks it. A creator uses it for training montages and fixed skill levels. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`; the validator gives `QuestTrigger` the same list, and a quest's `onCompleteEffects` takes the same shapes. `skill` names a `Skill` of the world. [validator 2026-12-23]

### Shape

The validator's type also lists a function (`<function1>`) as `value`; a world file can only send a number. No source says which players an effect reaches when `target` is left out. [validator 2026-12-23]

Validated alone at the draft stage on prod, beta and alpha; a starter-world trigger with `"skill": "survival"` and `satisfyingPlayers` validated at draft and publish on all three (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested: [tested prod v38 2026-12-09] [retest due]

- `add` raises the skill level and adds the skill if the player lacks it (v37, 2026-11-17; Prod 2026-11-17 note: a trigger can grant a skill the character did not have). [tested prod v37 2026-11-17] [retest due]
- On prod v38 (Dec 2026) a skill raised by `player-skill` gave no character XP and showed no "New skill unlocked" card. A level-up earned in play does give character XP (`charXPPerSkillLevel` x new level + 125 in four tests); the trigger path does not. [tested prod v38 2026-12] [retest due]
- the field notes' patterns file uses `player-skill +1` every third counted day on the same skill (v37 worlds). [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `add` 1 on an untrained skill made it trained (Trained Skills); `set` 40 gave 25 (`maxSkillLevel`); `subtract` 3 gave 22. Level-ups after a trigger raise gave character XP (500 x new level + `baseXPFromSkillUpgrade`). [tested prod v38 2026-12-09] [retest due]

Not tested yet: `target`. [not yet tested]

### Pitfalls

- `player-skill` is not a condition type. Read skill levels with the `skill-value` condition. [tested prod v38 2026-12-09] [retest due]
- A skill raised by trigger does not trigger the learning card, so the skill may not show as "learned" in the Trained Skills tab the way a play-earned one does. Check this in a new game before relying on it (not tested). [tested prod v38 2026-12-09] [retest due]
- A string or object `value` fails with `game-state.schema.invalid-value`. [validator 2026-12-23]

### Branch notes

Same shape on prod, beta and alpha. Notes: progression triggers can change existing skills (prod 2026-09-14); a trigger can grant a skill the character didn't have (prod 2026-11-17). [validator 2026-11-17]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (rounds 1-4): skill XP rule; trigger-raised skills gave no XP and no card.
- Field notes: "Trigger effects confirmed" (v37, Nov 17, 2026); field notes skill-day pattern.
- Patch notes prod Sep 14, 2026 and Nov 17, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 4-5, 9.
