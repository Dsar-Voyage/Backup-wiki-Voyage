# Trigger effect `npc-in-party` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-23 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## npc-in-party

- <a id="f-effects-npc-in-party-npc"></a>`npc`: string, required [validator]
- <a id="f-effects-npc-in-party-operator"></a>`operator`: `set` | `toggle`, required [validator]
- <a id="f-effects-npc-in-party-value"></a>`value`: boolean, optional [validator]

Example (valid when validated on its own) [validator]:

```json
{"type": "npc-in-party", "npc": "npc00001", "operator": "set", "value": true}
```

### What it is

Adds an NPC to the party or removes it. Use it to recruit or dismiss companions from a trigger. [official]

### Where it lives

A trigger effect in `TriggerDefinition.effects` and `QuestTrigger` effects. `npc` is an NPC record id. The `npc-in-party` condition reads membership. Party membership is separate from location and from the scene strip. [official]

### Shape

Same shape, same example and same result on prod, beta and alpha in the 2026-12-08 probe. One trigger applies at most 10 effects in a turn, scripts' pushed effects included; extras are dropped (the “Trigger scripts: how they run and how they fail” article, the “When a party member or companion is missing from the scene” article: a script pushed 11 moves and a story note, 10 moves applied). [validator 2026-12-08]

### How it works in play

- Live prod v38 test, Dec 8-9, 2026: `set` true added three NPCs to the party's member list even though the story had them refuse. They followed to the next area and showed on the strip, but two turns later they were gone from it. After the party boarded a ship, one had no location or area at all while still listed as a member. So membership alone did not keep them in the scene; pair it with `npc-placement` `moveHere`. [tested prod v38 2026-12-09] [retest due]
- Party NPCs level with the party, and a party NPC below elite is promoted to elite when it levels (v37 note). [tested v37] [retest due]
- A clear party-only removal leaves the NPC nearby (Prod Sep 28 note); that does not put them on the strip. [tested prod]
- v37 note: party members cannot damage each other; a sparring partner must leave the party (`set` false) for their hits to land. [tested v37] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `toggle` took a party member from true to false; a same-turn reader still saw true; next turn false. The NPC was then left out of an `allPartyNPCs` `moveHere`. [tested prod v38 2026-12-09] [retest due]
- Not tested yet: a story-driven removal. [not yet tested]

### Pitfalls

- **Not enough on its own** to keep an NPC in the scene (see above). [tested prod v38 2026-12-09] [retest due]
- **Large casts:** party NPCs level with the party, which may not suit them. [tested prod v38 2026-12-09] [retest due]
- **Removal leaves the NPC nearby** (prod note Sep 28), so `set` false does not send them away; use `npc-placement` `moveAway` for that. [tested prod]

### Branch notes

Same on prod, beta and alpha. Announced alpha Sep 14, 2026; the prod note of Sep 21 says it adds the NPCs to the party. [patch note, untested]

Evidence:
- Validator probe: this example sent alone to `POST /validate` on the starter world's trigger, prod, beta and alpha, Dec 8, 2026 (wiki `docs/api/effects.json`, `sources/<branch>/examples/effects.json`).
- Patch notes: alpha Sep 14, prod Sep 21 and Sep 28, 2026 (the “When a party member or companion is missing from the scene” article).
- Live test: private production test world, engine v38, Dec 8-9, 2026.
- Field notes note: field notes.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 10, 12.
