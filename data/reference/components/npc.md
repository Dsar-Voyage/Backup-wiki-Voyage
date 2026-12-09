---
id: component/NPC
kind: component
title: "NPC"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html
---
# NPC

## What it is

An NPC record is an authored character: name, text the narrator reads, where they start, who they belong to, and how strong they are. The authored text stays fixed in play; what changes is relationship, health, party membership, portrait, placement and name.

## Where it lives

- Entity with an `NPC` component (not a world definition, no `Template`). Same record shape on prod, beta and alpha. 1,034 surveyed.
- Links out (ids): `type` (NPCType), `faction` (Faction), `currentLocation`, `currentArea`, `worldVoiceId` (WorldVoice).
- Links in: `StoryStart.startingPartyNPCs`, `StoryStart.authoredOpening.sceneNPCs`, `Quest.questSource`, `PremadeCharacter.replacesNpc`, trigger effects `npc-relationship`, `npc-portrait`, `npc-placement`, `npc-in-party`, `npc-health` and the matching conditions.
- The scene strip is the save's `partyState.sceneNPCs`; see [The scene strip and NPC placement (v38)](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html).

## Shape

Surveyed fields (1,034 records; counts in brackets) and validator facts:

| Field | Type | Notes |
|---|---|---|
| `name` | string | [1,030]. Two records may share a name since v38 (validated, no warning). |
| `properName` | string | [1,030]. True name behind a title or alias. |
| `basicInfo`, `hiddenInfo` | string | [1,030 / 1,026]. Fixed in play. |
| `personality` | array of strings | [1,026]. A plain string is an error. |
| `abilities` | array | [1,026]. Fixed in play. |
| `gender` | string | [1,026] |
| `type` | NPCType id | [1,030]. All but 4. |
| `faction` | Faction id | [874]. Bad id = warning. |
| `currentLocation`, `currentArea` | ids | [1,030]. Bad id = `invalid-reference` warning with the allowed ids. |
| `tier` | string | `trivial`, `weak`, `average`, `strong`, `elite`, `boss`, `mythic` (other values are errors). Survey: strong 529, elite 296, boss 119, average 52, mythic 19, trivial 15. |
| `level` | number | [1,030]. Omit to let stats scale at first appearance. |
| `healthMultiplier`, `hpCurrent`, `hpMax` | number | Accepted; omit to let stats scale. |
| `initialRelationship` | number -100..100 | Out of range: `game-state.invariant.npc-relationship-range`; `null` fails. Omit to let the AI pick; an explicit `0` is neutral. |
| `successBonus`, `damageModifier`, `damageReductionModifier` | number | Overrides of the NPC type defaults [successBonus 830, damageReductionModifier 384]. |
| `resistances` | array | [759] |
| `portraitUrl` | string | [1,026]. The NPC's own picture. |
| `portraits` | object of strings | At most 8 named portraits; the keys are used by `npc-portrait`. |
| `voiceTag`, `worldVoiceId` | string | [1,026 / 410]. `worldVoiceId` overrides `voiceTag`. |
| `detailType` | string | Surveyed [1,030]; no source explains it. |

The old `relationship` field fails with `runtime-only-field`: remove it from records copied out of a played save.

Example (starter NPC with a starting relationship, validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": {
      "name": "Mara Venn",
      "basicInfo": "The innkeeper of the Lantern Inn.",
      "currentLocation": "loc00001",
      "currentArea": "area0002",
      "faction": "fact0001",
      "worldVoiceId": "voic0001",
      "type": "ntyp0001",
      "initialRelationship": 40
    }
  }
}
```

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026):
- Two same-name records in different places: the one at the party's location was in the scene, dialogue was bound to its id, and asking about the other did not bring it in.
- A player renamed an NPC ("from now on I will call you Marigold"): `name` and `properName` both became Marigold, the old name became an alias, the strip and labels changed, and an id-targeted `npc-relationship` +5 still worked.
- `npc-placement moveTo` moved an NPC from another location to the party's location and area that turn and it appeared on the strip. `npc-region`, `npc-realm`, `npc-type` conditions matched ids only.
- `damageModifier` 2 showed as `npcDamageMultiplier` 1.02 and `damageReductionModifier` 0.5 as `npcDamageReductionFactor` 0.99 in the logs; hostile NPCs did not attack on arrival; a flee attempt wrote a hidden move check.

Earlier live play: `properName` stopped duplicate NPCs when the story used the real name (3 of 3 runs, Nov 2026); a controlled spike of 29 runs showed no leaks of facts present in no prompt; private chat reads the record including `hiddenInfo` and tends to hint at it. Field notes (v37): the engine invents a stand-in NPC when a needed NPC is not placed; only party members travel with the player; a party NPC below elite is promoted to elite when it levels with the party; a retired stage record kept appearing after `moveAway` alone.

No trigger changes `basicInfo`, `hiddenInfo`, `personality` or `abilities`, nor tier, level or max HP (no `npc-tier` or `npc-level` effect). Show growth with separate stage records swapped by triggers, with a story note at the swap.

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: two strangers the story introduced were created as NPC records with `properName`, `aliases` ("Ferryman Dorn"), `level` from the place's [`NPCLevelRange` record](npc-level-range.md) (7 in a region ranged 7-9; 40 at a location ranged 40-42), `tier` `average`, `hpMax` 150 at level 7 and 546 at level 40, `detailType` `basic`, `currentLocation`/`currentArea` set to where they met the party, and a type the world did not define. `needsDetailGeneration` was false for the first and true for the second.

Not tested yet: in-game Studio changing tier (patch notes Alpha Nov 18, Prod Nov 19), `healthMultiplier` and `hpMax` authoring, `voiceTag` vs `worldVoiceId` precedence on alpha.

## Pitfalls

- Placement alone does not put an NPC on the scene strip; use `npc-placement` `moveHere` or have the story name them.
- A trigger note that describes looks without a name creates a stand-in NPC card; give names only.
- Records sharing a near-identical name were once matched wrong by description (Oct 2026, pre-v38); keep same-name records clearly different.
- Link fields take ids; names draw `invalid-reference` warnings.
- Private chat leaks `hiddenInfo`; keep must-stay-secret facts in narrator-only trigger notes.

## Branch notes

- Record shape identical on prod, beta and alpha. Alpha-only notes (untested): NPCs that take damage before appearing use the correct max health (Nov 30); same-name NPCs stay distinct (Nov 20).

## Related

[`NPCType` record](npc-type.md), [`Faction` record](faction.md), [`WorldVoice` record](world-voice.md), [`PremadeCharacter` record](premade-character.md), [`StoryStart` record](story-start.md), [`Location` record](location.md), [`Area` record](area.md), [`npc-relationship` effect](../effects/npc-relationship.md), [`npc-portrait` effect](../effects/npc-portrait.md), [`npc-placement` effect](../effects/npc-placement.md), [NPC records: what can change in play](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/npc-records.html), [Portrait swaps: changing an NPC's picture during play](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/portrait-swaps.html), [The scene strip and NPC placement (v38)](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html), [When a party member or companion is missing from the scene](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: two story-introduced NPCs read in the State Editor (level from place range, HP, tier, `needsDetailGeneration`).
- Validator: empty NPC, `initialRelationship` cases, `relationship` field, same-name NPC records, `portraits` field, all branches, Dec 8, 2026.
- Field survey: 1,034 NPCs.
- Live play: private production test world, engine v38, Dec 8-9, 2026 (npc-records, scene-strip, combat-damage, trigger-phases articles); Oct-Nov 2026 tests; 29-run spike Sep 2026.
- Field notes.
- Patch notes: Prod Aug 25, Sep 14, Oct 12, Oct 27, Nov 13, Nov 19, Dec 2; Alpha Nov 18, 20, 30, 2026.
