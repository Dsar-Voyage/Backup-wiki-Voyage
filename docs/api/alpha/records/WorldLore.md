# Record `WorldLore` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-18 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## WorldLore

### What it is

A world lore entry is one named fact about the world: history, customs, an event. The narrator draws on lore when it writes. Each entry is its own record with a `name` and a `text`. [official]

### Where it lives

- Entity with a `WorldLore` component, same on all branches. Not a world definition (no `Template`). Creator-editable. Surveyed: 555 entries. [survey]
- No effect or condition reads or writes lore; a guessed `world-lore` effect was rejected on every branch. [official]
### Fields

- <a id="f-record-WorldLore-name"></a>`name` (string; optional): An entry with no name validated; so did two entries with the same name (Studio is stricter).
- <a id="f-record-WorldLore-text"></a>`text` (string; optional): 4,000 characters per entry (limits article).
- Required companion components: WorldLore requires Description. [validator]

Starter example (validated with the starter world) [validator]:

```json
{
 "lore0001": {
  "id": "lore0001",
  "components": {
   "WorldLore": {},
   "Name": {
    "name": "The Grey Tide"
   },
   "Description": {
    "text": "Once a year the sea turns grey and the fish vanish for a week."
   }
  }
 }
}
```

### Shape

Any other field, such as `hiddenInfo`, draws `game-state.schema.unknown-field`. An empty `WorldLore` validated. [validator 2026-12-18]

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08): [validator 2026-12-08]

```json
"lore0002": {
  "id": "lore0002",
  "components": {
    "WorldLore": {
      "name": "Salt Tithe",
      "text": "Every boat pays one barrel of salt a season to the guild."
    }
  }
}
```

### How it works in play

Tested once as a record in round 6 (last bullet below). Earlier live tests touched lore only sideways: [tested prod v38 2026-12-09] [retest due]

- Oct 2026 (before v38): a `player-traits` add of a trait never reached the character while a lore entry had the same name; renaming the lore entry fixed it. A December 2026 prod v38 run of the same setup worked: the trait reached the character. On older worlds, keep trait names and lore names different (field notes note, v37). [tested prod v38 2026-12] [retest due]
- A lore entry named after an event, with its date written out, kept the narrator's dates from drifting (see Getting reliable behavior from the narrator). [tested prod v38 2026-12-09] [retest due]

Patch notes (not tested): World Lore can hold 1,000,000 characters (Beta Jul 22); during play lore can grow to 1.5 times the authored limit (Prod Sep 9); books and letters use the world's lore (Prod Oct 26). [patch note, untested]

Test next: a lore fact against a contradicting story note. [not yet tested]

- Tested (v38, prod, round 6, Dec 9, 2026): asked about an object described only in a lore entry (The Glass Bell), the narrator gave both lore-only details (green glass, note D). [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- Duplicate or blank names pass the validator but Studio shows an error. [validator 2026-12-18]
- Do not give a trait the exact name of a lore entry on pre-v38 worlds. [tested prod v38 2026-12-09] [retest due]
- There is no trigger access to lore; use trigger story notes to steer the narrator mid-game. [tested prod v38 2026-12-09] [retest due]

### Branch notes

- Same shape on prod, beta and alpha (alpha starter world validated the same record). [validator 2026-12-18]

Evidence:
- Validator probes on the starter world (prod, beta, alpha), Dec 8, 2026; field survey 555 entries.
- Live play: Oct 2026 and Dec 8-9, 2026 (prod v38) trait/lore name tests (factions-and-lore article); field notes.
- Patch notes Beta Jul 22, Prod Sep 9 and Oct 26, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 2: narrator used lore-only details.
