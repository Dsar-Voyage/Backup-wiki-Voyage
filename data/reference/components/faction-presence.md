---
id: component/FactionPresence
kind: component
title: "FactionPresence"
branches: [prod, beta, alpha]
status: recheck
tested: 2026-12-09 alpha v39 (rev 3), not isolated
updated: 2026-12-10
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html
---
# FactionPresence

## What it is

`FactionPresence` lists the factions active in an alpha place. It replaces the prod `factions` list on Region and Location (Area has none on prod).

## Where it lives

- `initialGameState.entities.<placeId>.components.FactionPresence`.
- Validated on a region, a location and an area. Survey: 385 records (prod shows 273 region lists + 316 location lists; the alpha count is lower, and why is not documented).
- Points at `Faction` entities by id.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `factionIds` | array of strings | yes inside the component | Faction entity ids. A bad id is an error: "Expected zzZZ9999 to reference an entity with Faction." |

Example (validated on alpha at draft and publish, 2026-12-08; on a region and a location inside a revision-2 upload converted to revision 3, 2026-12-09):

```json
"FactionPresence": { "factionIds": ["zqfac001"] }
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026. The faction was present on the start region and the start town through this component, was known from the start (`Discovery.initialKnown` true), and was also the `faction` of the town's mayor, an NPC in the scene. So the results below do not show which link the narrator used:

- Asked who runs the market and the town, a stallholder answered "Officially? The mayor wears the chain of office and the guild stamps the glass." and tied the guild to the town's trade. The narrator had already named the guild in a line it wrote for the player.
- Gossip in the town linked the guild to the town's own secret (the guild "has been buying up every scrap of green leather cord").
- The journal's Factions list showed exactly this faction, with "A faction in the world" and "Type: Local" (its `factionType` is `minor`).
- The faction's own `Secrets` did not come up in that question (see [`Secrets` record](secrets.md)).

Not tested yet: a faction linked only through `FactionPresence` (no NPC link), an undiscovered faction in `FactionPresence`, and `FactionPresence` on an area. Earlier prod v38 play (Dec 2026): an undiscovered faction named by the player was discovered with a "Faction Update" card.

## Pitfalls

- A `factions` list inside `Region` on alpha failed with "Expecting EmptyPlaceRole". Use this component.
- Bad faction ids are an error here (alpha, and beta since 2026-12-09) but only a warning on prod, so a prod-built list with a typo fails on alpha and beta.
- Use ids, not names.

## Branch notes

- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): component, as on alpha. A bad id is an error on beta too: `game-state.entity.invariant` "\"nope0001\" does not exist. Choose an existing Faction or remove this reference." at `FactionPresence.factionIds["0"]`. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: component (revisions 2 and 3). prod, and beta before 2026-12-09: `Region.factions` and `Location.factions` (bad id = `invalid-reference` warning).

## Related

[`Faction` record](faction.md), [`Region` record](region.md), [`Location` record](location.md), [`Place` record](place.md), [`Secrets` record](secrets.md), [Factions, NPC types, lore and relationships](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/factions-and-lore.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: stallholder named the guild as a power in town; journal Factions list ("Type: Local"); faction secret not mentioned. Not isolated from the mayor's `NPC.faction` link.
- Wiki factions-and-lore ("On alpha (v39)"): POST /validate on alpha starter world, Dec 8, 2026.
- Field survey via alpha: 385 records.
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- `POST /validate` place mistake probes on beta (revision 4) and alpha (revision 3), draft, Dec 10, 2026: identical answers; with any entry in `mods` the `spatial-edit` checks are skipped (`beta_v4_mods_1210.txt`, `alpha_v4_mods_1210.txt`).
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
