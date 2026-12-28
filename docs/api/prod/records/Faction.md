# Record `Faction` (prod)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-28 UTC. Branch prod, host https://api.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## Faction

### What it is

A faction is a group (a guild, a house, a gang) that NPCs belong to and regions and locations are tied to. Voyage uses the faction text as context for the narrator, and players discover factions during play. Voyage itself no longer creates factions; yours are the only ones. [official]

### Where it lives

- Entity with `Faction`, `Name` and `Description` (same on all branches), optional `Secrets` record and `Discovery` record. No `Place` and no `Template`. Creator-editable. [official]
- NPCs point at it: `NPC.faction` on prod, `NPC.factionId` on beta and alpha. Regions and locations point at it with `FactionPresence` record (`factionIds`). [official]
### Fields

- <a id="f-record-Faction-factionType"></a>`factionType` (string; required [validator]; one of `minor`, `major` [validator]; seen in 134 surveyed records [survey])
- <a id="f-record-Faction-Faction"></a>`Faction` (type not recorded; optional): Field: `factionType`; `"major"` or `"minor"`; anything else: "Expecting one of: "minor" "major"". Survey of 134: 99 major, 35 minor.
- <a id="f-record-Faction-Name"></a>`Name` (type not recorded; optional): Field: `name`
- <a id="f-record-Faction-Description"></a>`Description` (type not recorded; optional): Field: `text`; Public text, the old `basicInfo`.
- <a id="f-record-Faction-Secrets"></a>`Secrets` (type not recorded; optional): Field: `text`; The old `hiddenInfo`.
- <a id="f-record-Faction-Discovery"></a>`Discovery` (type not recorded; optional): Field: `initialKnown`; Starts discovered or not. `hidden` fails on a faction.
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

Prod reports a missing `Name` or `Description` as an error ("Faction requires Name."). Beta and alpha say nothing, though their agent guides call both required. Description and secret text limits (4,000 characters at publish, 6,000 in a draft) were measured on the old fields on December 8. [validator 2026-12-27]

Example (validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27): [validator 2026-12-27]

```json
"fact0002": {
  "id": "fact0002",
  "components": {
    "Faction": {
      "factionType": "major"
    },
    "Name": {
      "name": "Salt Lords"
    },
    "Description": {
      "text": "Traders."
    },
    "Secrets": {
      "text": "They smuggle."
    },
    "Discovery": {
      "initialKnown": false
    }
  }
}
```

### How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it. [tested prod]

Live play on a private production test world (v38, Dec 8-9, 2026): a faction with `initialKnown` false was not in the journal ("No factions discovered yet.") until the story named it; the first question that named it produced a "Faction Update: You've discovered the faction: ..." card and a journal entry. A member NPC who was never mentioned stayed out of the journal. Sep 2026 play: NPC popups showed the NPC's faction. [tested prod v38 2026-12-09] [retest due]

Patch notes (not tested): quests no longer mention undiscovered factions (Prod Oct 27); NPC faction affiliation comes only from your list (Prod Nov 13). [patch note, untested]

- Tested (v38, prod, round 6, Dec 9, 2026): arriving at a location whose `Location.factions` listed an undiscovered faction showed "Faction Update: You've discovered the faction: Saltwork Sisters"; a member NPC (alias "Saltwork Sister") appeared and the story pointed the player to the Sisters. A visual detail from the faction text (saffron sashes) did not come up. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `known-entity` `set` true on a faction made it known (read next turn). [tested prod v38 2026-12-09] [retest due]

Not tested yet: how faction text steers the narrator (one visit did not show the faction's visual detail), `Region.factions`. There are no faction conditions or effects: `npc-faction` and `faction-known` were rejected on every branch. [not yet tested]

### Pitfalls

- The old flat record (`name`, `basicInfo` inside `Faction`) fails on all three branches: "Expecting FactionRole". A leftover `detailType` was already an error on alpha in the December 8 probes. [validator 2026-12-27]
- `Place` on a faction fails: `game-state.invariant.place-role`. [validator 2026-12-27]
- Leave `Transform` out. A position such as (10, 5) fails on all three branches with `game-state.invariant.spatial-edit` ("Only Region and Location X and Y coordinates can be edited."). Position (0, 0) validates, so a clean result there proves nothing. [validator 2026-12-27]
- Link by id, not name. A bad id in an NPC's faction or in `FactionPresence` is only a warning. [validator 2026-12-27]
- `FactionPresence` on an area fails: "FactionPresence.factionIds is managed by the game for this entity." Use the location. [validator 2026-12-27]
- `known-entity` accepts a faction id. A faction never named in the story stays undiscovered. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Component layout: alpha and beta since December 9, 2026, prod since December 15. Rollouts: place-parents-v39, faction-presence. [validator 2026-12-09]
- Same shape on all branches; only prod reports missing `Name` or `Description`. [validator 2026-12-27]
- Live play on alpha v39 (Dec 9, 2026): the journal's Factions list showed a known `minor` faction with the card "A faction in the world" and "Type: Local"; its `Secrets` did not come up in one question about who runs the town (see `FactionPresence` record, `Secrets` record). Faction names no longer show as internal labels on alpha (Alpha Nov 11, untested). [tested alpha v39 2026-12-09] [retest due]

Evidence:
- Validator probe of empty Faction (prod, beta, alpha) and 57 faction/NPC/lore cases (61 on alpha) on the starter world, Dec 8, 2026.
- Field survey: 134 factions.
- Live play, private production test world, engine v38, Dec 8-9, 2026; Sep 2026 play (factions-and-lore article).
- Patch notes: Beta Aug 3, Jun 4, Jun 12; Alpha Sep 21; Prod Aug 12, Sep 28, Oct 27, Nov 13, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M4 steps 3 and 15, M8 step 4: Location.factions discovered on arrival; known-entity on a faction.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
- `POST /validate`, Dec 27, 2026 UTC, all three branches: `Transform` at (0, 0) and (10, 5) and `Discovery` on each place type and a faction (`transform_probes_1227.py`, kept with the wiki tools).
