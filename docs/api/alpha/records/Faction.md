# Record `Faction` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-22 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Faction

### What it is

A faction is a group (a guild, a house, a gang) that NPCs belong to and regions and locations are tied to. Voyage uses the faction text as context for the narrator, and players discover factions during play. Voyage itself no longer creates factions; yours are the only ones. [official]

### Where it lives

- Prod and beta: entity with a `Faction` component. Links: `NPC.faction` (one id), `Region.factions` and `Location.factions` (lists of ids). `Area.factions` is unknown. [validator 2026-12-22]
- Alpha: `Faction` holds only `factionType`; text lives in `Name` record, `Description` record, `Secrets` record, `Discovery` record, optional `Transform` record on revision 2 only (revision 3, since 2026-12-09, rejects a faction `Transform` at import). Places link with `FactionPresence` record. A faction entity has no `Place`. [validator 2026-12-09]
- Not a world definition: no `Template`. Creator-editable. [official]
### Fields

- <a id="f-record-Faction-factionType"></a>`factionType` (string; required [validator]; one of `minor`, `major` [validator]; seen in 134 surveyed records [survey]): Any other value: "Expecting one of: "minor" "major"". Survey: 99 major, 35 minor.
- <a id="f-record-Faction-name"></a>`name` (string; optional)
- <a id="f-record-Faction-basicInfo"></a>`basicInfo` (string; optional): Public text, 4,000 at publish, 6,000 in a draft.
- <a id="f-record-Faction-hiddenInfo"></a>`hiddenInfo` (string; optional): Hidden text.
- <a id="f-record-Faction-initialKnown"></a>`initialKnown` (boolean; optional): Starts discovered or not.
- Required companion components: Faction requires Name.; Faction requires Description. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "fact0001": {
  "id": "fact0001",
  "components": {
   "Faction": {
    "factionType": "minor"
   },
   "Name": {
    "name": "Net Menders' Guild"
   },
   "Description": {
    "text": "The fishers' guild that runs the town."
   },
   "Discovery": {
    "initialKnown": true
   }
  }
 }
}
```

### Shape

Example (validated at draft and publish on prod and beta, 2026-12-08): [validator 2026-12-08]

```json
"fact0001": {
  "id": "fact0001",
  "components": {
    "Faction": {
      "name": "Net Menders' Guild",
      "basicInfo": "The fishers' guild that runs the town.",
      "hiddenInfo": "The guild master owes the smugglers money.",
      "factionType": "major",
      "initialKnown": false
    }
  }
}
```

Alpha form (validated on alpha, 0 errors, 0 warnings): `Faction: {"factionType": "minor"}`, `Name`, `Description`, `Secrets`, `Discovery: {"initialKnown": false}`, `Transform` with `parentId` = a location (optional; a `parentId` that points at nothing is an error). That was revision 2 (2026-12-08); on revision 3 (2026-12-09) leave `Transform` out: "can only supply components.Transform.position.x and y on a Location". [validator 2026-12-09]

### How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): a faction with `initialKnown` false was not in the journal ("No factions discovered yet.") until the story named it; the first question that named it produced a "Faction Update: You've discovered the faction: ..." card and a journal entry. A member NPC who was never mentioned stayed out of the journal. Sep 2026 play: NPC popups showed the NPC's faction. [tested prod v38 2026-12-09] [retest due]

Patch notes (not tested): quests no longer mention undiscovered factions (Prod Oct 27); NPC faction affiliation comes only from your list (Prod Nov 13). [patch note, untested]

- Tested (v38, prod, round 6, Dec 9, 2026): arriving at a location whose `Location.factions` listed an undiscovered faction showed "Faction Update: You've discovered the faction: Saltwork Sisters"; a member NPC (alias "Saltwork Sister") appeared and the story pointed the player to the Sisters. A visual detail from the faction text (saffron sashes) did not come up. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `known-entity` `set` true on a faction made it known (read next turn). [tested prod v38 2026-12-09] [retest due]

Not tested yet: how faction text steers the narrator (one visit did not show the faction's visual detail), `Region.factions`. There are no faction conditions or effects: `npc-faction` and `faction-known` were rejected on every branch. [not yet tested]

### Pitfalls

- Remove the obsolete `detailType` from older factions: warning `game-state.schema.unknown-field` on prod and beta, an error on alpha. [validator 2026-12-22]
- Link by id, not name: `"faction": "Net Menders' Guild"` draws `game-state.invariant.invalid-reference` and lists the allowed `Name (id)` pairs. On prod and beta bad links are warnings. [validator 2026-12-22]
- `known-entity` accepts a faction id. A faction never named in the story stays undiscovered. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- prod and beta: fields above. alpha: split into components and `factionType` required. Live play on alpha v39 (Dec 9, 2026): the journal's Factions list showed a known `minor` faction with the card "A faction in the world" and "Type: Local"; its `Secrets` did not come up in one question about who runs the town (see `FactionPresence` record, `Secrets` record). Faction names no longer show as internal labels on alpha (Alpha Nov 11, untested). [tested alpha v39 2026-12-09] [retest due]

Evidence:
- Validator probe of empty Faction (prod, beta, alpha) and 57 faction/NPC/lore cases (61 on alpha) on the starter world, Dec 8, 2026.
- Field survey: 134 factions.
- Live play, private production test world, engine v38, Dec 8-9, 2026; Sep 2026 play (factions-and-lore article).
- Patch notes: Beta Aug 3, Jun 4, Jun 12; Alpha Sep 21; Prod Aug 12, Sep 28, Oct 27, Nov 13, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 3 and 15, M8 step 4: Location.factions discovered on arrival; known-entity on a faction.
