---
title: "NPC records: what can change in play"
section: engine
branches: [prod, beta, alpha]
verified: 2026-12-24
evidence:
  - "Controlled spike: 29 runs with techniques present in no prompt, 0 leaks, Sep 2026"
  - "properName test: 3 of 3 live runs with no duplicate NPC, Nov 2026"
  - "NPC-update output schema read from game logs, Sep 2026"
  - "Validator effect probes on prod, beta and alpha, 2026-12-08: npc-tier and npc-level are not trigger effects"
  - "POST /validate of the starter world's NPC with initialRelationship -100, 0, 100 (valid), 101, -101 and null (errors), draft stage, and 40 at draft and publish, prod, beta and alpha, 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Aug 25, Sep 14, Oct 12, Oct 27, Nov 13, Nov 19, Dec 2), Beta (Oct 27, Nov 30), Alpha (Nov 18, Nov 20, Nov 30, 2026)"
  - "POST /validate of an NPC with the old relationship field, all three branches, 2026-12-08: error runtime-only-field, recorded in Factions, NPC types, lore and relationships"
  - "POST /validate of the starter world with two NPC records of the same name, draft and publish, prod, beta and alpha, 2026-12-08: valid, no warnings"
  - "Live play, Oct 2026: a mention matched to the wrong one of two records with nearly the same name, chosen by description"
  - "Live play on a private production test world (engine v38), Dec 8-9, 2026: two same-name NPC records: the one at the party's location was in the scene, bound by id; a player rename set name and properName, kept the old name as an alias, and id-based triggers still worked"
  - "POST /validate on alpha (v39, compatibility revision 30), draft and publish, 2026-12-22: the starter NPC in the component layout and in the old layout, each component missing, empty or wrong; official alpha agent guide, fetched the same day"
  - "GET of three test worlds (1,088 NPC records) through the prod and alpha hosts, 2026-12-22, old and new NPC fields matched by value"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Alpha (Dec 22, 2026)"
  - "POST /validate on prod (v39 compatibility revision 24), beta (revision 30) and alpha (revision 32), each document marked with its branch's own revision, 2026-12-24 UTC, nothing saved: NPCs in both layouts; official beta agent guide fetched the same day"
summary: "In Voyage, an NPC's authored text stays fixed during play."
---
In Voyage, an NPC's authored text stays fixed during play. Knowing what can change and what stays locked helps you plan character growth, secrets, and naming without working against the engine.

> **Warning** Alpha moved most NPC fields into shared components on December 22, 2026 (compatibility revision 30), and beta had the same layout when we checked on December 24. Field names and JSON on this page show the layout prod uses. For alpha and beta, read [On alpha: NPC fields are components](#on-alpha-npc-fields-are-components) first.

## What stays fixed and what can change

No trigger effect or script changes `basicInfo`, `hiddenInfo`, `personality`, or `abilities`. Custom instructions cannot make the engine's NPC-update pass write text either. That pass may only report death, relationship changes, renames, damage, healing, and party joins/leaves.

Triggers cannot change an NPC's tier, level or max HP: the validator knows no `npc-tier` or `npc-level` effect on any branch. Only party NPCs level with the party.

The in-game tools can change tier, though. On alpha, in-game Studio and the narrator and assistant tools honor requests to create or change NPCs to Boss or Mythic, and changing an NPC's tier adjusts its maximum health without reviving it ([Alpha, November 18](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1572762184855986176)). Prod fixed in-game Studio ignoring requests for an NPC of a specific tier, like Boss or Mythic ([Prod, November 19](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1573098564966547577)). We have not tested either.

| Category | What it covers |
| --- | --- |
| Fixed authored text | `basicInfo`, `hiddenInfo`, `personality`, `abilities` |
| Not changeable by triggers | Tier, level (only party NPCs level with the party), max HP. In-game Studio and AI tools can change tier (see above). |
| Can change in play | Relationship, health, party membership, portrait, placement, name |
| NPC-update pass may report | Death (see [Endings, death and permadeath](endings-and-death.md#death-defeat-and-npcs)), relationship changes, renames, damage, healing, party joins/leaves |

Fixed record text beats a contradicting per-turn note.

## Starting values you set in the record

**Starting relationship.** Use `initialRelationship` for an NPC's starting relationship ([Prod, October 12](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1559238294921945218)). Values run from -100 to 100. Leave the field out and the AI picks a value using your Relationship Initialization guidance; an explicit `0` stays neutral ([Prod, September 14](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1549167909933293568)). On the starter world's NPC, `-100`, `0` and `100` validated on prod, beta and alpha. `101` and `-101` failed with `game-state.invariant.npc-relationship-range`, and `null` also failed (`game-state.schema.invalid-value`), so "blank" means leaving the field out. The old `relationship` field fails as `runtime-only-field`; relationship stages and the triggers that read scores are in [Factions, NPC types, lore and relationships](factions-and-lore.md#relationships).

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": {
      "name": "Mara Venn",
      "basicInfo": "The innkeeper of the Lantern Inn.",
      "currentLocation": "loc00001",
      "currentArea": "area0002",
      "faction": "fact0001",
      "worldVoiceId": "voic0001",
      "type": "ntyp0001",
      "initialRelationship": 40
    }
  }
}
```

This is the starter world's NPC with `initialRelationship` added. It validated at the draft and publish stages on prod, beta and alpha with no errors or warnings. Alpha and beta have since moved these fields; the same NPC [in alpha's layout](#on-alpha-npc-fields-are-components) is below.

**Stats that scale.** Leave out `level`, `healthMultiplier`, `hpCurrent` and `hpMax` when you want an NPC's stats to scale when it first appears. Values you write stay as written ([Prod, August 25](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1541961897086160986)). Bosses damaged before they appeared used to show the wrong maximum HP; [Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964) fixed that. On alpha, NPCs that take damage before appearing use the correct maximum health for their level unless the creator sets it directly ([Alpha, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1577004416328933538)).

## On alpha: NPC fields are components

Since compatibility revision 30 (December 22, 2026), alpha keeps only a few fields on `NPC`, such as `type`, `properName`, `gender`, `personality` and `aliases`. The rest sit in components on the same entity ([Alpha, December 22](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-manual-5182bfa56874); alpha's agent guide lists the same components). Beta matches it: on December 24, 2026 its validator was at revision 30 and gave the same NPC answers, and its agent guide lists the same components. Everything in this section holds for beta too. Prod (revision 24) still uses the layout in the rest of this page and rejects the new one ("Unknown component: Placement").

| Prod field on `NPC` | Alpha and beta component and field |
| --- | --- |
| `name` | `Name.name` |
| `faction` | `NPC.factionId` (renamed, still on `NPC`) |
| `basicInfo` | `Description.text` |
| `hiddenInfo` | `Secrets.text` |
| `visualDescription` | `Appearance.text` |
| `currentLocation`, `currentArea` | `Placement.currentLocation`, `Placement.currentArea` |
| `level` | `Level.level` |
| `tier`, `healthMultiplier` | `NPCScaling.tier`, `NPCScaling.healthMultiplier` |
| `hpMax`, `hpCurrent` | `Health.hpMax`, `Health.hpCurrent` |
| `detailType` | `DetailGeneration.detailType` |
| `abilities` | `SimpleAbilities.abilities` |
| `initialRelationship` | `RelationshipDefaults.initialRelationship` |
| `voiceTag`, `worldVoiceId` | `Voice.voiceTag`, `Voice.worldVoiceId` |
| `initialKnown` | `Discovery.initialKnown` |
| `portraitUrl` | `Image.url` |
| `portraits`, `portraitFocusX`, `portraitFocusY`, `portraitZoom` | The same names on `Portrait` |
| `successBonus`, `damageModifier`, `damageReductionModifier` | The same names on `CombatModifiers` |
| `vulnerabilities`, `resistances`, `immunities` | The same names on `DamageAffinities` |

We matched these by reading the same three test worlds (1,088 NPCs) through prod and through alpha and comparing the values. Alpha converted those worlds by itself when we read them. Empty text and empty lists can be left out.

This NPC validated on alpha at draft and publish with no errors or warnings:

```json
"npc00001": {
  "id": "npc00001",
  "components": {
    "NPC": { "type": "ntyp0001", "factionId": "fact0001" },
    "Name": { "name": "Mara Venn" },
    "Description": { "text": "The innkeeper of the Lantern Inn." },
    "Placement": { "currentLocation": "loc00001", "currentArea": "area0002" },
    "Voice": { "worldVoiceId": "voic0001" },
    "RelationshipDefaults": { "initialRelationship": 40 }
  }
}
```

What alpha's validator said on December 22, 2026:

- An NPC with the old `name` failed with `game-state.schema.invalid-value`: "Move the NPC display name from components.NPC.name to components.Name.name."
- **The other old fields only warn.** With `Name` in place, `basicInfo`, `currentLocation`, `faction` and the rest drew `game-state.schema.unknown-field` ("may have no effect") and the NPC still validated. Check for these warnings, or an NPC can lose its description, place or faction without an error.
- The agent guide calls `Name`, `Level`, `Placement`, `Health`, `NPCScaling` and `DetailGeneration` required, and says Voyage fills in the ones you leave out when you create a record. An NPC without `Name` or `Placement` validated.
- An empty `RelationshipDefaults`, `Image` or `SimpleAbilities` component failed. Leave the component out instead.
- `Appearance.tags` and `Discovery.hidden` failed with `game-state.invariant.spatial-edit` ("is managed by the game for this entity").
- The relationship range, the tier list and the bad-id warnings are the same as before, at the new paths.

**Validate with the right revision.** A document marked with an older `compatibilityRevision` is converted before it is checked. On December 24 an NPC in the old layout marked revision 24 passed on alpha and beta with no message, and the same NPC marked revision 30 failed on beta. Send the revision your branch uses, or the check can hide mistakes.

We have not tested in live play how NPCs in this layout behave.

To rename an NPC on alpha or beta, change `Name.name`. Change `NPC.properName` only when the true name changes too.

## Showing growth and gating facts

Since you cannot rewrite an NPC's authored text in play, show growth by authoring separate stage records and swapping them with triggers. Include a story note at the swap so the change is shown once. After that, the change carries forward.

If you want to keep a fact or technique out of play, leave it out of every prompt. Gating by absence works: a fact or technique that appears in no prompt was never used (0 leaks in 29 runs).

## Secrets and private chat

Private chat with an NPC reads the record, including `hiddenInfo`, plus some recent story. It does not read storage or trigger story notes.

> **Warning**: Private chat tends to hint at `hiddenInfo` secrets. Keep true secrets in narrator-only trigger notes instead.

## Names, aliases, and story notes

How you handle names in records and story notes helps prevent duplicate NPCs and stand-in NPC cards:

- **Set `properName` for an NPC's true name.** `properName` is the NPC's true name behind a public name (title or alias). Setting it stops the engine from creating a duplicate NPC when the story uses the real name (3 of 3 runs). Side effect: once the story says the real name, the displayed name and speaker label become the `properName`.
- **Give names only in story notes.** Describing an NPC's looks in a story note ("a huge grinning man") makes the narrator describe them unnamed, and Voyage creates a stand-in NPC card. Give names only.
- **Two records can share a name.** Since engine v38, every record has its own stable id, so two records can share the same name ([Prod, December 2](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1577843894308306964); [Beta, November 30](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1577047371785703614)). Prod fixed several mix-ups between NPCs and other records that share a name ([Prod, November 13](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1570977160317898936)), and alpha notes that NPCs with the same name stay distinct ([Alpha, November 20](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1573447846185795615)). The validator agrees: the starter world with a second NPC record (`npc00002`) named "Mara Venn" like `npc00001` validated at draft and publish on prod, beta and alpha with no errors or warnings. In a December 2026 v38 test on prod, two NPC records shared a name and lived in different places. The one in the party's location was the one in the scene, and dialogue was bound to its id. Asking it about the other one did not bring the other one into the scene. Before v38, a test world saw the narrator match a mention to the wrong one of two records with nearly the same name, picked by which description fit (October 2026), so keep same-name records clearly different in their text.
- **Players can rename NPCs.** Players can rename NPCs during play, including animal companions, by giving a new name in their action or dialogue ([Prod, October 27](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-1564707022249795635)). In a December 2026 prod test, the player told an NPC "from now on I will call you Marigold". The record's name and `properName` both became Marigold, the old name moved to its aliases, and the strip and speaker labels changed. Quest text written earlier kept the old name. A trigger that targeted the NPC by id still worked after the rename (`npc-relationship` +5 applied).

If a named NPC goes missing from the scene or the party, see [When a party member or companion is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html).

## Summary

- Authored text (`basicInfo`, `hiddenInfo`, `personality`, and `abilities`) is fixed in play, and fixed record text beats a contradicting per-turn note.
- Triggers cannot change tier, level or max HP (only party NPCs level with the party). The notes say in-game Studio and the AI tools can change an NPC to Boss or Mythic.
- `initialRelationship` takes -100 to 100; leave it out to let the AI pick. Leave out `level`, `healthMultiplier`, `hpCurrent` and `hpMax` to let stats scale.
- To show growth, author separate stage records and swap them with triggers, adding a story note at the swap so the change is shown once and carries forward.
- Gating by absence works (0 leaks in 29 runs). Keep true secrets in narrator-only trigger notes, because private chat reads `hiddenInfo` plus some recent story and tends to hint at those secrets.
- Set `properName` for a true name behind a title or alias to avoid duplicate NPCs (3 of 3 runs), and give names only in story notes. Players can rename NPCs, and since v38 two records can share a name.
- On alpha (revision 30), most NPC fields sit in shared components such as `Name`, `Description`, `Secrets`, `Placement` and `NPCScaling`, and `faction` is `factionId`.

**Read more:** [Factions, NPC types, lore and relationships](factions-and-lore.md), [Endings, death and permadeath](endings-and-death.md), [Combat damage](combat-damage.md), [Portrait swaps](portrait-swaps.md), [The scene strip and NPC placement](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/scene-strip.html), [When a party member or companion is missing](https://dsar-voyage.github.io/Backup-wiki-Voyage/articles/party-member-missing.html).
