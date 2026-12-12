# Companion component `VisualTags` (alpha)

Rides on another record rather than standing alone. From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-12 UTC.

## What it is

`VisualTags` is a list of short visual tags on an alpha location or area. The alpha agent guide lists it as an optional component on Location and Area. No source says what reads the tags; in one live test they did not reach the narration (see How it works in play). [tested alpha]

## Where it lives

- `initialGameState.entities.<placeId>.components.VisualTags`, on a Location or an Area (agent guide). [official]
- Survey (2 worlds via alpha): 244 records, all on locations that also carry `NPCLevelRange`, `Secrets`, `DetailGeneration` and `CircleCollider2D` (128 + 116). [survey]
- The same two worlds read through prod show no `visualTags` on `Location`, and the alpha starter world has none. [validator 2026-12-11]

## Shape

Validator messages (alpha, 2026-12-09): `{}` -> "Expecting Array<string> at ...VisualTags.tags"; `5` -> "Expecting { tags: Array<string> }". [validator 2026-12-09]

Example (on a location; validated on alpha at draft and publish, 0 errors, 0 warnings, inside a revision-2 upload converted to revision 3, 2026-12-09): [validator 2026-12-09]

```json
"VisualTags": { "tags": ["violet fog", "paper lanterns"] }
```

## How it works in play

Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026, one run: a location tagged "violet fog" and "paper lanterns" (words not in any of its text) was entered by road and looked around; the arrival narration described a muddy landing, a tarred rope, a barge and otters, with no fog, lanterns, light or weather. A later turn in the same location used neither tag. The tags were kept in the save. [tested alpha v39 2026-12-09] [retest due]

Not tested yet: whether the tags feed image generation (establishing shots), Studio's display of them, tags on an area, and more turns of play. [not yet tested]

## Pitfalls

- Do not use tags to put a look into the story. In the one test the narrator ignored them; put a must-see look in `Description`. [tested alpha v39 2026-12-09] [retest due]
- Do not send `{}` or a bare list; the shape is `{ "tags": [...] }`. [tested alpha v39 2026-12-09] [retest due]
- Do not create it on prod or beta: unknown there. [tested alpha v39 2026-12-09] [retest due]

## Branch notes

- alpha only (seen on revisions 2 and 3). Not seen on prod or beta. [validator 2026-12-11]

Evidence:
- Live play on a private alpha test world (engine v39, rev 3), Dec 9, 2026: tags "violet fog" and "paper lanterns" absent from the arrival narration and a later turn at the tagged location.
- `POST /validate` on alpha, Dec 9, 2026 (test-world build notes): shape `{tags: Array<string>}` from the `{}` and `5` probes; the example valid at draft and publish.
- Official alpha agent guide: `VisualTags` optional on Location and Area.
- Field survey via alpha: 244 `VisualTags` records (`data/fields/alpha.json`).
- Field notes, "Pushing and validation" (an empty `visualTags` disappears on read-back; record type not stated).
