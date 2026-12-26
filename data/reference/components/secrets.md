---
id: component/Secrets
kind: component
title: "Secrets"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 alpha v39 (rev 3)
updated: 2026-12-24
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html
---
# Secrets

## What it is

`Secrets` holds the hidden information about a place or faction: facts that shape the story but are not shown to the player up front. All three branches use it. It replaced the field `hiddenInfo` (location, region, faction). It is not visibility; for that see [`Discovery` record](discovery.md).

## Where it lives

- `initialGameState.entities.<id>.components.Secrets`, one field, `text`.
- Surveyed on locations (all 340), most regions (282 of the set listing) and factions (all 134): 761 records in total, which equals prod's `hiddenInfo` counts (287 regions + 340 locations + 134 factions).
- Optional. A region and a location validated without it.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `text` | string | yes inside the component | Hidden description. At most 4,000 characters at publish, 6,000 in a draft (same limit as `hiddenInfo`). |

Example (validated on alpha, draft and publish, 2026-12-08; on a location, a region and a faction inside a revision-2 upload converted to revision 3, 2026-12-09):

```json
"Secrets": { "text": "The innkeeper smuggles salt." }
```
Rechecked 2026-12-24, all branches: valid on a realm, region, location, area and faction. Realms and areas had no hidden text before v39. An empty `Secrets` (`{}`) also validates. 4,001 characters fail at publish and 6,001 in a draft (`game-state.limit.location-hidden-info`).

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026. The world's NPCs had no `hiddenInfo`, so hidden facts in the story came from place and faction `Secrets`:

- Location secret (a ledger of forged river tolls hidden beneath the mill wheel, bound in green eel-skin, locked with a heron-shaped key): asking the mayor straight out got a denial ("Brightwater hides nothing."). Searching the mill (an Investigation check, mixed result) turned up a strip of green eel-skin leather caught at the mill wheel and a patched seam of old bricks under its arch, and a mill worker called it "Mayor's color". An hour of gossip added a missing toll book. The words "forged" and the heron-shaped key never came up in 12 turns. The narrator dealt the secret out as clues found by searching and listening, never as a statement.
- Region secret (a drowned chapel under the vale whose bell still rings at low water): came up unasked in gossip ("a bell heard ringing under the water at low tide"), then almost in full when the player asked about old legends ("a chapel stood by the river once, before the great flood took it under ... on low water ... you can hear the bell still ringing").
- Faction secret (the guild melts stolen temple bells): not mentioned in one question about who runs the town.

Not tested yet: a faction secret over several questions; realm and area `Secrets` (prod has no `hiddenInfo` on them); whether `Secrets` shape quests, new locations or encounters (patch notes say they do on prod).

## Pitfalls

- `hiddenInfo` left inside `Location` fails on every branch ("Expecting LocationRole", plus an unknown-field warning). Move it to `Secrets`.
- Region secrets surface fast: one came up in gossip before the player asked. Do not put a twist in region `Secrets` that must stay hidden for long.
- Location secrets surface as clues: details from the text (a color, a material) appear early, the core fact later or never. Write the secret so its parts make good clues.
- Do not store secrets you must keep gated in a record the narrator reads. The NPC tests found hidden text leaks into private chat; keep must-hide facts in narrator-only trigger notes.

## Branch notes

- prod, document v39 (since the December 15, 2026 patch notes, 2.67.3; revision 24 on 2026-12-24): the same answers as beta and alpha to every probe. Survey through prod: 761 records.
- beta (revision 30, seen 2026-12-24) and alpha (since revision 30, December 22): also on NPCs. Rollout: npc-shared-components.
- beta, document v39 compatibility revision 4 (since the Beta December 9, 2026 patch notes, 2.65.0; revision 4 seen 2026-12-10, alpha stays at revision 3): `Secrets.text` on places and factions, as on alpha; the beta starter world's location carries one. beta's agent guide and OpenAPI contract are identical to alpha's, and the field survey of 2 real worlds read through beta gives the same field names and counts as alpha's (refresh 2026-12-10). Live play on beta: not tested yet (no beta test world). Rollout: place-parents-v39.
- alpha: `Secrets.text` on places and factions (revisions 2 and 3).
- prod before 2026-12-15, and beta before 2026-12-09: `hiddenInfo` string on Region, Location and Faction (Realm and Area have none). Patch notes say hidden region information shapes the story, quests, new locations, encounters and NPCs, and is revealed gradually as players explore (Prod Oct 26, Alpha Oct 19, 2026).

## Related

[`Description` record](description.md), [`Discovery` record](discovery.md), [`Place` record](place.md), [`Faction` record](faction.md), [`FactionPresence` record](faction-presence.md), [`NPC` record](npc.md), [Region maps and world maps](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/region-maps.html), [Limits](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/limits.html)

## Evidence

- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: location secret surfaced as clues after a search and gossip (no "forged", no key); region secret in gossip and in a legends question; faction secret not seen in one question.
- Alpha starter world validated, Dec 8, 2026; field survey 761 records via alpha.
- Wiki `limits.md`: place text limits apply to `Description` and `Secrets` on alpha (validator test Dec 8, 2026).
- Wiki region-maps and places ("Don't confuse these"); patch notes Alpha Oct 19 and Prod Oct 26, 2026.
- Daily wiki refresh, Dec 10, 2026: beta blank world v39 compatibility revision 4; beta agent guide and OpenAPI identical to alpha's; beta v39 starter world valid at draft and publish, 0 errors, 0 warnings (`sources/beta/examples/starter.json`); field survey `data/fields/beta.json` equals `data/fields/alpha.json` for this component.
- Patch note: [Beta] December 9th, 2026 (2.65.0), wiki changelog `beta/changelog.html#r-1580385377896636456`: v39 downloads, new place layout under `components`.
- `POST /validate`, Dec 24, 2026 UTC, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`recheck_probes_1224.py`, `native_probes_1224.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 24, 2026. Patch note: [Prod] December 15th, 2026 (2.67.3), wiki changelog `prod/changelog.html#r-manual-515875344388`.
