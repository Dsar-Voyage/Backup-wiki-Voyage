# Trigger effect `quest-accept` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## quest-accept

- <a id="f-effects-quest-accept-operator"></a>`operator`: `set`, required [validator]
- <a id="f-effects-quest-accept-value"></a>`value`: string, required [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "quest-accept", "operator": "set", "value": "ques0001"}
```

### What it is

A trigger effect that puts a quest straight into the `accepted` status, so the player is already on it. A creator uses it when the story hands the player a job without an offer card, or to start a follow-up quest when one ends. [official]

### Where it lives

An entry in the `effects` list of a `TriggerDefinition`, of a `QuestTrigger`, or in a `Quest`'s `onCompleteEffects` (the follow-up pattern). `value` is a Quest id. [official]

### Shape

Validated alone at the draft stage on prod, beta and alpha (2026-12-08). The same effect inside a quest's `onCompleteEffects` (wiki's arc/objective/follow-up chain) validated with no errors or warnings at draft and publish on all three. [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38 (Dec 8-9, 2026), on a hidden quest: the quest appeared under In Progress, set active, with its objective in the story. No offer card. [tested prod v38 2026-12-09] [retest due]

- On the same turn, another authored quest that was on offer also became accepted, and an offer the narrator had made expired. The player's action that turn was "I offer to help Oswin with his oar" and the other quest's offer card was on screen; this repeated in a second test. A later `quest-accept` on an action that only asked a question ("I ask Bram about the lost buoy") left another open offer alone. So the player's words can accept an open offer on their own. [tested prod v38 2026-12-09] [retest due]
- `quest-plan` on a quest that was already accepted changed nothing (see `quest-plan`). [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): on a `hidden` quest, the quest went straight to In Progress with no offer card; the authored `nextStep` showed above the action box. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- A Quest id that does not exist is only a warning: `game-state.invariant.invalid-reference`. Check the id yourself. [validator 2026-12-21]
- Keep the trigger's keywords away from phrases such as "I'll help" if other quests are on offer; the player's wording may accept them too. [tested prod v38 2026-12-09] [retest due]
- Use `quest-init` instead when the player should get a "New Quest" card and a choice. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same shape on prod, beta and alpha. The patch notes pair `quest-accept` with quests that start accepted (alpha 2026-09-10; prod 2026-09-21 gave creators control over when quests become available or accepted). [patch note, untested]

Evidence:
- Validator probe, prod/beta/alpha, Dec 8, 2026.
- Wiki "Quests and story arcs": chain with `quest-accept` in `onCompleteEffects` validated, draft and publish, all branches, Dec 8, 2026.
- Live play, private production test world, engine v38, Dec 8-9, 2026 (rounds 1-2): status result and same-turn offer acceptance.
- Patch notes alpha Sep 10, 2026, prod Sep 21, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 step 2.
