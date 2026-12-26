---
id: component/PremadeCharacter
kind: component
title: "PremadeCharacter"
branches: [prod, beta, alpha]
status: tested
tested: 2026-12-09 prod v38
updated: 2026-12-25
published_because: [tested, official, patch-note]
wiki: https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html
---
# PremadeCharacter

## What it is

A premade character is a ready-made hero a player can pick instead of building a custom one. It has a name, gender, description, a list of traits and optionally attributes, a portrait and a voice. It can stand in for an NPC with the same identity.

## Where it lives

- Entity with a `PremadeCharacter` component plus `Template` (world definition). 103 surveyed. **Two layouts:** prod and beta keep every field inside `PremadeCharacter`; alpha moved six of them to shared components (revision 32). Converted older premades got generated ids (v38).
- Links: `traits` (trait ids), `worldVoiceId` (WorldVoice), `replacesNpc` (NPC id).
- World settings: `characterCreationSettings.customizationEnabled` and `premadeCustomizationEnabled`; `attributeSettings.maxStartingAttribute`.

## Shape

### Prod (revision 24) and beta (revision 30)

| Field | Type | Required | Notes |
|---|---|---|---|
| `name` | string | yes | |
| `gender` | string | yes | Alpha no longer requires it. |
| `description` | string | yes | No limit hit at 10,000 characters. |
| `traits` | array of trait ids | no (103) | A broken id draws no diagnostic at all. |
| `attributes` | `{ "<attribute>": number }` | no | Each value must be at or below `maxStartingAttribute` (error `game-state.invariant.premade-attribute-cap`). |
| `backstory` | string | no | |
| `portraitUrl` | string | no (103) | |
| `voiceTag`, `worldVoiceId` | string | no (98 / -) | |
| `replacesNpc` | NPC id | no | A missing id draws no diagnostic on prod and beta. Alpha warns. |

`level`, `skills` and `portraits` on a premade are unknown-field warnings.

Example (validated at draft and publish on prod and beta, 0 errors, 0 warnings, again on 2026-12-25):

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

### Alpha (revision 32)

| Prod and beta field | Alpha |
|---|---|
| `gender`, `traits`, `attributes`, `backstory`, `replacesNpc` | not moved; still in `PremadeCharacter` |
| `name` | [Name](name.md)`.name` |
| `description` | [Description](description.md)`.text` |
| `portraitUrl` | [Image](image.md)`.url` |
| `voiceTag`, `worldVoiceId` | `Voice.voiceTag`, `Voice.worldVoiceId` |
| (none) | `Appearance.text`, for the character's look |
| (none) | `Portrait.portraitFocusX`, `.portraitFocusY`, `.portraitZoom`, for the picture's framing |

Example (validated on alpha at draft and publish with an `Image.url` as well, 0 errors, 0 warnings, 2026-12-25):

```json
"prem0001": {
  "id": "prem0001",
  "components": {
    "PremadeCharacter": {
      "gender": "male",
      "traits": ["trat0001"],
      "backstory": "Grew up on the docks.",
      "attributes": { "strength": 12 },
      "replacesNpc": "npc00001"
    },
    "Name": { "name": "Tobin Reed" },
    "Description": { "text": "A young deckhand looking for work." },
    "Appearance": { "text": "Lean, salt-stained coat." },
    "Voice": { "worldVoiceId": "voic0001" },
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
- `traits` links are unchecked on every branch, and `replacesNpc` on prod and beta; verify by hand. Alpha warns about a bad `replacesNpc`: ""nope" does not exist. Choose an existing NPC or remove this reference."
- An unknown name in `attributes` draws no diagnostic on any branch.
- **On alpha the old layout validates with only unknown-field warnings**, and a missing `Name` or `Description` draws no message. Read the warnings, or a premade can lose its name, picture and voice.
- On alpha `Portrait.portraits` fails with `spatial-edit` ("Portrait.portraits is managed by the game for this entity."); only the framing fields are yours to set. `Voice`, `Appearance`, `Level` and `Secrets` on a prod or beta premade draw no message, but the agent guides there do not list them: use the fields inside `PremadeCharacter`.
- Premade attributes above `maxStartingAttribute` fail at draft and publish.
- Give a premade its skills through its traits.

## Branch notes

- prod (revision 24) and beta (revision 30): every field inside `PremadeCharacter`.
- alpha (revision 32, seen 2026-12-24): shared components. No patch note imported. Rollout: premade-character-components.

## Related

[`Trait` record](trait.md), [`NPC` record](npc.md), [`WorldVoice` record](world-voice.md), [`StoryStart` record](story-start.md), [`Template` record](template.md), [Character creation](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/character-creation.html), [Working with the v38 entity format](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/v38-entities.html)

## Evidence

- Validator: empty PremadeCharacter, `replacesNpc` and attribute-cap probes, Dec 8, 2026; survey 103 records.
- Live play: private production test world, engine v38, Dec 8-9, 2026; Oct 2026 creator test; Dec 2026 full-document save of a premade.
- Patch notes: Prod Oct 26, Dec 2, Dec 5, 2026.
- Live play, private production test world (engine v38), round 6, Dec 9, 2026: M8 step 0 and probe P22.
- `POST /validate`, Dec 25, 2026 UTC, nothing saved, each branch at its own revision: prod v39.24, beta v39.30, alpha v39.32 (`record_probes_1225.py`, `record_probes2_1225.py` and their per-branch result files, kept with the wiki tools).
- Agent guides of all three branches, fetched Dec 25, 2026 UTC. Only alpha's lists components for `PremadeCharacter`.
