# World setting `characterCreationSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## characterCreationSettings

### What it is

`characterCreationSettings` has two switches for the character creator: whether players may build a custom character, and whether they may edit your premade characters. [official]

### Where it lives

`initialGameState.characterCreationSettings`, a top-level world setting. It works with `PremadeCharacter` entities, which are the premades players can pick. [official]

### Fields

- <a id="f-setting-characterCreationSettings-customizationEnabled"></a>`customizationEnabled` (boolean): Blank-World Default: `true`
- <a id="f-setting-characterCreationSettings-premadeCustomizationEnabled"></a>`premadeCustomizationEnabled` (boolean): Blank-World Default: `true`

Official default [official]:

```json
{
 "customizationEnabled": true,
 "premadeCustomizationEnabled": true
}
```

### Shape

- `premadeCustomizationEnabled` appeared in the Oct 26, 2026 production release; older worlds were migrated with `true` (field notes). [tested prod v37 2026-10-26] [retest due]
- Survey: both worlds per branch carry both fields. [survey]

```json
"characterCreationSettings": { "customizationEnabled": true, "premadeCustomizationEnabled": true }
```

Blank-world value; validated at draft and publish on prod, beta and alpha (2026-12-08). [validator 2026-12-08]

### How it works in play

Tested in round 6 for `premadeCustomizationEnabled` only (see the end of this section). Patch notes: [tested prod v38 2026-12-09] [retest due]

- `customizationEnabled: false` turns off custom characters, so players can only pick your premades (Beta Jul 22). [tested beta]
- `premadeCustomizationEnabled: false` stops players from changing premades. In those worlds a custom character cannot reuse a premade's name (Prod Oct 26). [tested prod]

Test: set each to `false` on a test world and open the creator; check that custom creation is hidden, that premade fields are locked, and that a custom character cannot take a premade's name. With `customizationEnabled: false`, confirm at least one premade exists or players cannot start. [tested prod v38 2026-12-09] [retest due]

- Tested (v38, prod, round 6, Dec 9, 2026): with `premadeCustomizationEnabled` false, the premade's details offered only "Choose", with no Customize or Edit. [tested prod v38 2026-12-09] [retest due]

### Pitfalls

- **`customizationEnabled: false` with no premades** leaves players nothing to pick (inferred, not tested). Add a premade first. [tested prod v38 2026-12-09] [retest due]
- **Premade attributes** must stay at or below `attributeSettings.maxStartingAttribute`. [tested prod v38 2026-12-09] [retest due]
- A premade has no `skills` field; give skills through its traits. [tested prod v38 2026-12-09] [retest due]

### Branch notes

Same default and shape on prod, beta and alpha (2026-12-08, no differences). Patch notes: Beta Jul 22, Prod Oct 26. `characterCreationMusic` (a separate top-level setting) is not part of this doc. [patch note, untested]

Evidence:
- Blank-world `characterCreationSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/characterCreationSettings.json`).
- Field survey, 2 real worlds per branch (boolean types).
- Patch notes: Beta Jul 22, Prod Oct 26 (wiki character-creation).
- Field notes, Production release 2.52.1: `premadeCustomizationEnabled` appeared with value `true`.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 0.
