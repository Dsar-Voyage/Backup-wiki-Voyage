---
id: component/Description
kind: component
title: "Description"
branches: [prod, beta, alpha]
status: recheck
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-10
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Description

## What it is

`Description` holds the public text of an alpha place or faction. It replaces the prod fields `basicInfo` (realm, region, location, faction) and `description` (area).

## Where it lives

- `initialGameState.entities.<id>.components.Description`, one field, `text`.
- Required on every place role ([`Place` record](place.md)); the starter faction carries it too. Hidden text goes in [`Secrets` record](secrets.md), not here.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `text` | string | yes (set on all 3,251 surveyed records) | Public description. |

Limits (validator, 2026-12-08): the same as prod's `basicInfo` and `description`. Location and region and faction `Description` text, like area text, is capped at 4,000 characters at publish and 6,000 in a draft. Realm `Description` passed at 10,000 characters (no limit hit).

Example (validated on alpha, draft and publish, 2026-12-08; unchanged on compatibility revision 3, 2026-12-09):

```json
"Description": { "text": "A small fishing town on stilts." }
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026:

- Location text reaches the narrator. Brightwater's text ("every roof is tiled with blue river glass that hums faintly in the wind") came back on the first look at the rooftops as "Every roof is tiled in blue river glass ... and a faint hum rises off them", and NPCs talked about the singing roofs.
- Area text reaches the narrator. Millrace Walk's "copper wind-chimes hang from every post" was narrated almost word for word on arrival; the red and yellow buckets of two same-name wells were narrated in the right well.
- The UI shows location text too: the loading screen before the first turn and a location card under the first turn showed Brightwater's text, and a location card under a Travel Update showed Heron Ferry's text.
- The narrator does not always use it: on arrival at Heron Ferry the narration used none of its text ("rope ferry", "toll booth") beyond a tarred rope and "the booth"; "toll booth" came two turns later.
- Region text: "lantern-boats at dusk" in the region's text did not come up in one question about the valley's legends.
- Faction text fit the answer about who runs the town ("the guild stamps the glass"), but the faction was also linked to an NPC in the scene, so the source is not isolated.

Not tested yet: realm text; a region text test that asks about the region's look; the 4,000-character text in play.

## Pitfalls

- An empty place role fails: "Region requires Description." (`game-state.entity.invariant`).
- Do not put hidden facts here. Prod keeps them in `hiddenInfo` and alpha in `Secrets`. The location text is shown to the player on cards and the loading screen.
- Going over 4,000 characters passes the draft and fails at publish.
- Do not rely on the narrator repeating a location's text on arrival; put must-see details in the area text of the area the party arrives in, or in a story note.

## Branch notes

- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): `Description.text` on places and factions, as on alpha. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: `Description.text` on places and factions (revisions 2 and 3).
- prod, and beta before 2026-12-09: `basicInfo` on Realm, Region, Location and Faction; `description` on Area.
- NPC, quest, trait and other records keep their own `basicInfo` or `description` fields on alpha.

## Related

[`Name` record](name.md), [`Secrets` record](secrets.md), [`Place` record](place.md), [`Faction` record](faction.md), [`VisualTags` record](visual-tags.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [Limits](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/limits.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: location and area text narrated; location text on the loading screen and location cards; Heron Ferry text unused on arrival; region "lantern-boats" not seen.
- Alpha starter world validated at draft and publish, Dec 8, 2026.
- Field survey, 2 worlds via alpha: 3,251 `Description` records.
- Wiki `content/reference/limits.md`: place and faction description limits on alpha, validator test Dec 8, 2026.
- Wiki glossary: "On alpha, every realm, region, location and area is one entity with ... Name, Description and Transform."
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
