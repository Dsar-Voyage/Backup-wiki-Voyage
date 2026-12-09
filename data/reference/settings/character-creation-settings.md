---
id: setting/characterCreationSettings
kind: setting
title: "characterCreationSettings"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# characterCreationSettings

## What it is

`characterCreationSettings` has two switches for the character creator: whether players may build a custom character, and whether they may edit your premade characters.

## Where it lives

`initialGameState.characterCreationSettings`, a top-level world setting. It works with `PremadeCharacter` entities, which are the premades players can pick.

## Shape

| Field | Type | Required | Blank-world default |
| --- | --- | --- | --- |
| `customizationEnabled` | boolean | yes | `true` |
| `premadeCustomizationEnabled` | boolean | yes | `true` |

- `premadeCustomizationEnabled` appeared in the Oct 26, 2026 production release; older worlds were migrated with `true` (field notes).
- Survey: both worlds per branch carry both fields.

```json
"characterCreationSettings": { "customizationEnabled": true, "premadeCustomizationEnabled": true }
```

Blank-world value; validated at draft and publish on prod, beta and alpha (2026-12-08).

## How it works in play

Tested in round 6 for `premadeCustomizationEnabled` only (see the end of this section). Patch notes:
- `customizationEnabled: false` turns off custom characters, so players can only pick your premades (Beta Jul 22).
- `premadeCustomizationEnabled: false` stops players from changing premades. In those worlds a custom character cannot reuse a premade's name (Prod Oct 26).

Test: set each to `false` on a test world and open the creator; check that custom creation is hidden, that premade fields are locked, and that a custom character cannot take a premade's name. With `customizationEnabled: false`, confirm at least one premade exists or players cannot start.

- Tested (v38, prod, round 6, Dec 9, 2026): with `premadeCustomizationEnabled` false, the premade's details offered only "Choose", with no Customize or Edit.

## Pitfalls

- **`customizationEnabled: false` with no premades** leaves players nothing to pick (inferred, not tested). Add a premade first.
- **Premade attributes** must stay at or below `attributeSettings.maxStartingAttribute`.
- A premade has no `skills` field; give skills through its traits.

## Branch notes

Same default and shape on prod, beta and alpha (2026-12-08, no differences). Patch notes: Beta Jul 22, Prod Oct 26. `characterCreationMusic` (a separate top-level setting) is not part of this doc.

## Related

- [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html)
- [`PremadeCharacter` record](../components/premade-character.md)
- [`attributeSettings` setting](attribute-settings.md), [`progressionSettings` setting](progression-settings.md), [`characterArchetypes` setting](character-archetypes.md)

## Evidence

- Blank-world `characterCreationSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/characterCreationSettings.json`).
- Field survey, 2 real worlds per branch (boolean types).
- Patch notes: Beta Jul 22, Prod Oct 26 (wiki character-creation).
- Field notes, Production release 2.52.1: `premadeCustomizationEnabled` appeared with value `true`.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 0.
