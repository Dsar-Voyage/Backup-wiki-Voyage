---
id: effect/player-skill
kind: effect
title: "player-skill"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html
---
# player-skill

## What it is

A trigger effect that raises, lowers or sets one of the player's skills, and adds the skill if the player lacks it. A creator uses it for training montages and fixed skill levels.

## Where it lives

An entry in the `effects` list of a [`TriggerDefinition`](../components/trigger-definition.md); the validator gives [`QuestTrigger`](../components/quest-trigger.md) the same list, and a quest's `onCompleteEffects` takes the same shapes. `skill` names a [`Skill`](../components/skill.md) of the world.

## Shape

| Field | Type | Required | Values |
|---|---|---|---|
| `type` | string | yes | `"player-skill"` |
| `operator` | enum | yes | `add`, `subtract`, `set` |
| `value` | number | yes | a number |
| `skill` | string | yes | skill name, for example `athletics` |
| `target` | enum | no | `allPlayers`, `satisfyingPlayers` |

The validator's type also lists a function (`<function1>`) as `value`; a world file can only send a number. No source says which players an effect reaches when `target` is left out.

```json
{ "type": "player-skill", "operator": "add", "value": 1, "skill": "athletics" }
```

Validated alone at the draft stage on prod, beta and alpha; a starter-world trigger with `"skill": "survival"` and `satisfyingPlayers` validated at draft and publish on all three (2026-12-08).

## How it works in play

Tested:

- `add` raises the skill level and adds the skill if the player lacks it (v37, 2026-11-17; Prod 2026-11-17 note: a trigger can grant a skill the character did not have).
- On prod v38 (Dec 2026) a skill raised by `player-skill` gave no character XP and showed no "New skill unlocked" card. A level-up earned in play does give character XP (`charXPPerSkillLevel` x new level + 125 in four tests); the trigger path does not.
- the field notes' patterns file uses `player-skill +1` every third counted day on the same skill (v37 worlds).

- Tested (v38, prod, round 6, Dec 9, 2026): `add` 1 on an untrained skill made it trained (Trained Skills); `set` 40 gave 25 (`maxSkillLevel`); `subtract` 3 gave 22. Level-ups after a trigger raise gave character XP (500 x new level + `baseXPFromSkillUpgrade`).

Not tested yet: `target`.

## Pitfalls

- `player-skill` is not a condition type. Read skill levels with the `skill-value` condition.
- A skill raised by trigger does not trigger the learning card, so the skill may not show as "learned" in the Trained Skills tab the way a play-earned one does. Check this in a new game before relying on it (not tested).
- A string or object `value` fails with `game-state.schema.invalid-value`.

## Branch notes

Same shape on prod, beta and alpha. Notes: progression triggers can change existing skills ([prod 2026-09-14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)); a trigger can grant a skill the character didn't have ([prod 2026-11-17](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1572338754666889256)).

## Related

- [`player-attribute`](player-attribute.md), [`player-level`](player-level.md), [`player-experience`](player-experience.md)
- [``skill-value` condition`](../conditions/skill-value.md)
- [``Skill` record`](../components/skill.md)
- [`Levels, XP, abilities and resources`](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/progression.html)

## Evidence

- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (rounds 1-4): skill XP rule; trigger-raised skills gave no XP and no card.
- Field notes: "Trigger effects confirmed" (v37, Nov 17, 2026); field notes skill-day pattern.
- Patch notes prod Sep 14, 2026 and Nov 17, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M5 steps 4-5, 9.
