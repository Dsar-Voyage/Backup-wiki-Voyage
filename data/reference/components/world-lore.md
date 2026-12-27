---
id: component/WorldLore
kind: component
title: "WorldLore"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-27
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html
---
# WorldLore

## What it is

A world lore entry is one named fact about the world: history, customs, an event. The narrator draws on lore when it writes. Each entry is its own record with a name and a text.

## Where it lives

- Entity with an empty `WorldLore` component plus `Description`, and normally `Name` (same on all branches). Not a world definition (no `Template`). Creator-editable. Surveyed: 555 entries.
- No effect or condition reads or writes lore; a guessed `world-lore` effect was rejected on every branch.

## Shape

| Component | Field | Required | Notes |
|---|---|---|---|
| `WorldLore` | none; write `{}` | yes | Marks the entity as lore. Do not drop it. |
| `Description` | `text` | yes | The lore. 4,000 characters at publish, 6,000 in a draft (`game-state.limit.world-lore-text`). |
| `Name` | `name` | no | All 555 surveyed entries had a name. Duplicate names validate. |

`Secrets` on a lore entry validates; no test shows that anything reads it.

Example (validated at draft and publish on prod revision 24, beta revision 30 and alpha revision 33, 0 errors, 0 warnings, 2026-12-27):

```json
"lore0002": {
  "id": "lore0002",
  "components": {
    "WorldLore": {},
    "Name": {
      "name": "Salt Tithe"
    },
    "Description": {
      "text": "Every boat pays one barrel of salt a season to the guild."
    }
  }
}
```

## How it works in play

The tests below up to December 9 were played before prod took this layout; they have not been repeated on it.

Tested once as a record in round 6 (last bullet below). Earlier live tests touched lore only sideways:
- Oct 2026 (before v38): a `player-traits` add of a trait never reached the character while a lore entry had the same name; renaming the lore entry fixed it. A December 2026 prod v38 run of the same setup worked: the trait reached the character. On older worlds, keep trait names and lore names different (field notes note, v37).
- A lore entry named after an event, with its date written out, kept the narrator's dates from drifting (see [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html)).

Patch notes (not tested): World Lore can hold 1,000,000 characters (Beta Jul 22); during play lore can grow to 1.5 times the authored limit (Prod Sep 9); books and letters use the world's lore (Prod Oct 26).

Test next: a lore fact against a contradicting story note.

- Tested (v38, prod, round 6, Dec 9, 2026): asked about an object described only in a lore entry (The Glass Bell), the narrator gave both lore-only details (green glass, note D).

## Pitfalls

- **The old flat entry can vanish without an error.** `name` and `text` inside `WorldLore` fail on prod ("WorldLore requires Description."). On beta and alpha they are only unknown-field warnings, so the entry counts as valid with no text the engine knows.
- Keep `"WorldLore": {}`: a world builder reported that a beta save without it validated but stored no lore (wiki factions-and-lore article).
- An entry over 4,000 characters passes the draft check and fails at publish.
- Duplicate or blank names pass the validator but Studio shows an error.
- Do not give a trait the exact name of a lore entry on pre-v38 worlds.
- There is no trigger access to lore; use trigger story notes to steer the narrator mid-game.

## Branch notes

- Component layout: Alpha December 11, Beta December 14, prod since December 15, 2026. Rollout: record-names-in-components.
- Same shape on all branches; only prod reports a missing `Description`.

## Related

[`Faction` record](faction.md), [`Trait` record](trait.md), [Factions, NPC types, lore and relationships](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html), [Limits](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/limits.html), [Getting reliable behavior from the narrator](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/narrator-reliability.html)

## Evidence

- Validator probes on the starter world (prod, beta, alpha), Dec 8, 2026; field survey 555 entries.
- Live play: Oct 2026 and Dec 8-9, 2026 (prod v38) trait/lore name tests (factions-and-lore article); field notes.
- Patch notes Beta Jul 22, Prod Sep 9 and Oct 26, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 2: narrator used lore-only details.
- `POST /validate`, Dec 27, 2026 UTC, 163 cases on each branch at its own revision (prod v39.24, beta v39.30, alpha v39.33), nothing saved: `place_probes_1227.py` and its per-branch result files, kept with the wiki tools. Beta and alpha gave the same answers on every case.
- Agent guides and starter worlds of all three branches, fetched Dec 27, 2026.
