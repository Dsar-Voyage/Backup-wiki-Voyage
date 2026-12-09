---
id: component/PremadeCharacter
kind: component
title: "PremadeCharacter"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-09
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# PremadeCharacter

## What it is

A premade character is a ready-made hero a player can pick instead of building a custom one. It has a name, gender, description, a list of traits and optionally attributes, a portrait and a voice. It can stand in for an NPC with the same identity.

## Where it lives

- Entity with a `PremadeCharacter` component plus `Template` (world definition). 103 surveyed. Same on all branches. Converted older premades got generated ids (v38).
- Links: `traits` (trait ids), `worldVoiceId` (WorldVoice), `replacesNpc` (NPC id).
- World settings: `characterCreationSettings.customizationEnabled` and `premadeCustomizationEnabled`; `attributeSettings.maxStartingAttribute`.

## Shape

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `gender` | string | yes | |
| `description` | string | yes | No limit hit at 10,000 characters. |
| `traits` | array of trait ids | no (103) | A broken id draws no diagnostic at all. |
| `attributes` | `{ "<attribute>": number }` | no | Each value must be at or below `maxStartingAttribute` (error `game-state.invariant.premade-attribute-cap`). |
| `backstory` | string | no | |
| `portraitUrl` | string | no (103) | |
| `voiceTag`, `worldVoiceId` | string | no (98 / -) | |
| `replacesNpc` | NPC id | no | A missing id draws no diagnostic. |

`level`, `skills` and `portraits` on a premade are unknown-field warnings.

Example (validated at draft and publish on prod, beta and alpha, 0 errors, 0 warnings, 2026-12-08):

```json
"prem0001": {
  "id": "prem0001",
  "components": {
    "PremadeCharacter": {
      "name": "Tobin Reed",
      "gender": "male",
      "description": "A young deckhand looking for work.",
      "traits": ["trat0001"]
    },
    "Template": {}
  }
}
```

## How it works in play

Live play on a private production test world (v38, Dec 8-9, 2026): playing a premade with `replacesNpc` left no NPC record of that name in the game, so the player was the only one with that name. A premade added through a full-document save in Dec 2026 needed its traits saved first (see Pitfalls). Oct 2026 creator test: the Character step offers premades or Custom.

Patch notes (not tested): with `premadeCustomizationEnabled` false, a custom character cannot reuse a premade's name (Prod Oct 26); customizing a premade lost its traits until Prod Dec 2; changing a premade's traits blocked start until Prod Dec 5.

- Tested (v38, prod, round 6, Dec 9, 2026): with `premadeCustomizationEnabled` false, the premade's details offered only "Choose", with no Customize or Edit.
- Probe (POST /validate, prod, round 6, Dec 9, 2026): premade attributes are capped at `maxStartingAttribute` (16): 17, 20 and 21 fail with `premade-attribute-cap` at draft and publish (not `maxAttributeValue` 20). So no premade can start above the cap.

Not tested yet: voices on premades.

## Pitfalls

- Add the premade's traits first: a save with new traits and a premade listing them under temporary keys failed with 400 "Create the entity first". Save traits, read back ids, then add the premade. The official guide says keys that are already valid 8-character ids are kept; we have not tested whether that avoids this case.
- `traits` and `replacesNpc` links are unchecked; verify by hand.
- Premade attributes above `maxStartingAttribute` fail at draft and publish.
- Give a premade its skills through its traits.

## Branch notes

- Same on all branches.

## Related

[`Trait` record](trait.md), [`NPC` record](npc.md), [`WorldVoice` record](world-voice.md), [`StoryStart` record](story-start.md), [`Template` record](template.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html), [Working with the v38 entity format](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html)

## Evidence

- Validator: empty PremadeCharacter, `replacesNpc` and attribute-cap probes, Dec 8, 2026; survey 103 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026; Oct 2026 creator test; Dec 2026 full-document save of a premade.
- Patch notes: Prod Oct 26, Dec 2, Dec 5, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 0 and probe P22.
