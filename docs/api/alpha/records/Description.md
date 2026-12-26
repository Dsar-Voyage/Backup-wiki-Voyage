# Companion component `Description` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-26 UTC.

## What it is

`Description` holds the public text of a place, a faction and most world definitions. All three branches use it. It replaced `basicInfo` (realm, region, location, faction) and `description` (area). [official]

## Where it lives

- `initialGameState.entities.<id>.components.Description`, one field, `text`. [official]
- Required on every place role (`Place` record); the starter faction carries it too. Hidden text goes in `Secrets` record, not here. [official]

## Shape

Limits (validator, 2026-12-08): the same as prod's `basicInfo` and `description`. Location and region and faction `Description` text, like area text, is capped at 4,000 characters at publish and 6,000 in a draft. Realm `Description` passed at 10,000 characters (no limit hit). [validator 2026-12-08]

Example (validated on alpha, draft and publish, 2026-12-08; unchanged on compatibility revision 3, 2026-12-09): [validator 2026-12-09]

```json
"Description": { "text": "A small fishing town on stilts." }
```

Limits rechecked on all branches, 2026-12-24, on a location, an area and a faction: 4,000 characters pass at publish and 4,001 fail; 6,000 pass in a draft and 6,001 fail (`game-state.limit.location-basic-info`, `area-description`, `faction-basic-info`: "exceeds the 4,000 character limit by 1 character"). [validator 2026-12-24]

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: [tested alpha v39 2026-12-09] [retest due]

- Location text reaches the narrator. Brightwater's text ("every roof is tiled with blue river glass that hums faintly in the wind") came back on the first look at the rooftops as "Every roof is tiled in blue river glass ... and a faint hum rises off them", and NPCs talked about the singing roofs. [tested alpha v39 2026-12-09] [retest due]
- Area text reaches the narrator. Millrace Walk's "copper wind-chimes hang from every post" was narrated almost word for word on arrival; the red and yellow buckets of two same-name wells were narrated in the right well. [tested alpha v39 2026-12-09] [retest due]
- The UI shows location text too: the loading screen before the first turn and a location card under the first turn showed Brightwater's text, and a location card under a Travel Update showed Heron Ferry's text. [tested alpha v39 2026-12-09] [retest due]
- The narrator does not always use it: on arrival at Heron Ferry the narration used none of its text ("rope ferry", "toll booth") beyond a tarred rope and "the booth"; "toll booth" came two turns later. [tested alpha v39 2026-12-09] [retest due]
- Region text: "lantern-boats at dusk" in the region's text did not come up in one question about the valley's legends. [tested alpha v39 2026-12-09] [retest due]
- Faction text fit the answer about who runs the town ("the guild stamps the glass"), but the faction was also linked to an NPC in the scene, so the source is not isolated. [tested alpha v39 2026-12-09] [retest due]

Not tested yet: realm text; a region text test that asks about the region's look; the 4,000-character text in play. [not yet tested]

## Pitfalls

- On prod a place or faction without it fails: "Region requires Description." (`game-state.entity.invariant`). Beta and alpha accept it (2026-12-24). [validator 2026-12-24]
- Do not put hidden facts here. Prod keeps them in `hiddenInfo` and alpha in `Secrets`. The location text is shown to the player on cards and the loading screen. [tested alpha v39 2026-12-09] [retest due]
- Going over 4,000 characters passes the draft and fails at publish. [validator 2026-12-26]
- Do not rely on the narrator repeating a location's text on arrival; put must-see details in the area text of the area the party arrives in, or in a story note. [tested alpha v39 2026-12-09] [retest due]

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; revision 24 on 2026-12-24): required on every realm, region, location, area and faction; same limits as beta and alpha. [patch note, untested]
- **Prod is stricter than beta and alpha here.** On prod a place or faction without `Description` fails (`game-state.entity.invariant`, "Location requires Description."). Beta (revision 30) and alpha (revision 32) accept it with no message, so a missing description can slip through there. [validator 2026-12-26]
- beta (revision 30, seen 2026-12-24) and alpha (since revision 30, December 22): also on NPCs. Rollout: npc-shared-components. [validator 2026-12-24]
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): `Description.text` on places and factions, as on alpha. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39. [tested beta v39 2026-12-10] [retest due]
- alpha: `Description.text` on places and factions (revisions 2 and 3). [validator 2026-12-26]
- prod before 2026-12-15, and beta before 2026-12-09: `basicInfo` on Realm, Region, Location and Faction; `description` on Area. [validator 2026-12-15]
- Still inside the record: on prod `NPC.basicInfo`, `ItemDefinition.description` and `PremadeCharacter.description`; on beta `PremadeCharacter.description`. Alpha moved premades too (revision 32, seen 2026-12-24). [validator 2026-12-24]

Evidence:
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: location and area text narrated; location text on the loading screen and location cards; Heron Ferry text unused on arrival; region "lantern-boats" not seen.
- Alpha starter world validated at draft and publish, Dec 8, 2026.
- Field survey, 2 worlds via alpha: 3,251 `Description` records.
- Wiki `content/reference/limits.md`: place and faction description limits on alpha, validator test Dec 8, 2026.
- Wiki glossary: "On alpha, every realm, region, location and area is one entity with ... Name, Description and Transform."
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
