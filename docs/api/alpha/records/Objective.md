# Companion component `Objective` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-17 UTC.

## What it is

An objective is one step of a quest. It is its own entity, owned by the quest that lists it, and it has a text and a status (hidden, active or completed). [official]

## Where it lives

- Entity with an `Objective` component, no `Template`. 67 surveyed. A quest lists it as `Quest.objectives: { "<objectiveId>": true }`. [survey]
- Effects `quest-objective-reveal` and `quest-objective-complete` take `questId` and `objectiveId`. [official]
- The agent guide has no create operation for objectives: in a full-document upload put a new objective under any unused key and list that key in the quest; the server returns the mapping in `data.entityIds`. [official]

## Shape

The field survey recorded the component but no field paths (67 records), so the shape above comes from the wiki's validator probes, not from the survey. [validator 2026-12-17]

Example (part of a chain validated on prod, beta and alpha at draft and publish, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

```json
"obj00001": {
  "id": "obj00001",
  "components": { "Objective": { "text": "Buy new nets at the market.", "status": "active" } }
}
```

and in the quest: `"objectives": { "obj00001": true }`. [validator 2026-12-17]

## How it works in play

- Tested (v38, prod, round 6, Dec 9, 2026): `quest-objective-reveal` on a hidden objective showed a card "Quest Update: New objective ..."; the journal then listed only the revealed objective (hidden ones were not listed before), and the Next Step line switched to it. [tested prod v38 2026-12-09] [retest due]
- Tested (v38, prod, round 6, Dec 9, 2026): `quest-objective-complete` on an already-completed quest showed a card listing both objectives as completed, including one never revealed. [tested prod v38 2026-12-09] [retest due]

Not tested yet: whether completing every objective completes an open quest by itself (the test quest was already complete). [not yet tested]

## Pitfalls

- `["obj00001"]` (array) fails validation. [validator 2026-12-17]
- An objective that no quest lists fails as "not a world record or listed by any owner". [validator 2026-12-17]
- The validator has no `objective-status` condition. [validator 2026-12-17]

## Branch notes

- Same on prod, beta, alpha (the guide's component table lists no `Objective` row; it appears in the wiki's probes and the survey). [validator 2026-12-17]

Evidence:
- Wiki quests-and-arcs ("Objectives", validator probes, Dec 8, 2026); field survey: 67 `Objective` records, no field paths.
- Official agent guide, objectives and `data.entityIds`.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M1 steps 3 and 9: reveal card, journal and Next Step; complete card.
