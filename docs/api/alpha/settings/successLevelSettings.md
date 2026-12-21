# World setting `successLevelSettings` (alpha)

From https://dsar-voyage.github.io/Backup-wiki-Voyage/ . Generated 2026-12-21 UTC. Branch alpha, host https://api-alpha.aidungeon.com/creator/v1. Tags name the evidence: [tested ...] live play, [validator ...] the official validator, [official] Voyage’s own documents, [patch note, untested], [survey], [not yet tested]. The whole branch: voyage-bible.md in this branch’s api folder.

## successLevelSettings

### What it is

`successLevelSettings` defines the result tiers of a skill check (for example Failure, Success, Critical Success) with score bands and a prompt per tier. The prompt is the note the narrator receives about how the action went. Creators can rename tiers, change their prompts and add art. [official]

### Where it lives

`initialGameState.successLevelSettings`, a top-level world setting. The `action-success-level` trigger condition reads these tiers by name (`action-success-level` condition). [official]

### Fields

- <a id="f-setting-successLevelSettings-firstSuccessfulTierId"></a>`firstSuccessfulTierId` (string): Default: `"mixed-results"`
- <a id="f-setting-successLevelSettings-tiers"></a>`tiers` (array): Default: seven tiers (below)

Official default [official]:

```json
{
 "firstSuccessfulTierId": "mixed-results",
 "tiers": [
  {
   "id": "critical-failure",
   "name": "Critical Failure",
   "minScore": null,
   "maxScore": -66,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}} tries to do the action, but it fails in a dramatic, catastrophic way - if enemies are present, consider framing the failure as partly the result of an enemy's cleverness, tactics, or intervention that thwarts the attempt, rather than the player merely being inept.]"
  },
  {
   "id": "failure",
   "name": "Failure",
   "minScore": -65,
   "maxScore": -51,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}} tries to do the action, but it fails - if enemies are present, consider framing the failure as partly the result of an enemy's cleverness, tactics, or intervention that thwarts the attempt, rather than the player merely being inept.]"
  },
  {
   "id": "mixed-results",
   "name": "Mixed Results",
   "minScore": -50,
   "maxScore": -26,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}} does the action, but it is only partially successful with mixed results.]"
  },
  {
   "id": "basic-success",
   "name": "Basic Success",
   "minScore": -25,
   "maxScore": -1,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}}'s action is successful.]"
  },
  {
   "id": "success",
   "name": "Success",
   "minScore": 0,
   "maxScore": 24,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}}'s action is quite successful.]"
  },
  {
   "id": "great-success",
   "name": "Great Success",
   "minScore": 25,
   "maxScore": 49,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}}'s action is very successful.]"
  },
  {
   "id": "critical-success",
   "name": "Critical Success",
   "minScore": 50,
   "maxScore": null,
   "imageUrl": "",
   "prompt": "[Note: {{characterName}}'s action is amazingly successful in an awesome way.]"
  }
 ]
}
```

### Shape

Blank-world tiers (same on all branches): `critical-failure` (null to -66), `failure` (-65 to -51), `mixed-results` (-50 to -26), `basic-success` (-25 to -1), `success` (0 to 24), `great-success` (25 to 49), `critical-success` (50 to null). [official]

Validator errors (code `success-level-settings`, prod/beta/alpha, draft and publish, 2026-12-08): 1 or 21 tiers "Use between 2 and 20 tiers."; unknown `firstSuccessfulTierId` "Choose an existing tier as the first successful tier."; gap or overlap "Start this band one point above the previous maximum, with no gaps or overlaps."; `maxScore` below `minScore`; a numeric `minScore` on the lowest or `maxScore` on the highest tier; fractional bounds ("Use a whole-number score or an unbounded endpoint."); duplicate ids; blank or case-duplicate names; foreign image host. A missing `prompt` or `firstSuccessfulTierId` gives `game-state.schema.invalid-value`. List order did not matter. An empty prompt, or a prompt without `{{characterName}}`, still validated. [validator 2026-12-08]

```json
"successLevelSettings": {
  "firstSuccessfulTierId": "partial",
  "tiers": [
    { "id": "miss", "name": "Miss", "minScore": null, "maxScore": -26, "imageUrl": "", "prompt": "[Note: {{characterName}} fails.]" },
    { "id": "partial", "name": "Partial", "minScore": -25, "maxScore": 24, "imageUrl": "", "prompt": "[Note: {{characterName}} gets part of what they wanted.]" },
    { "id": "hit", "name": "Hit", "minScore": 25, "maxScore": null, "imageUrl": "", "prompt": "[Note: {{characterName}} succeeds cleanly.]" }
  ]
}
```

Validated at draft and publish on prod, beta and alpha (wiki skill-checks, 2026-12-08). Two tiers and twenty tiers also validated. [validator 2026-12-08]

### How it works in play

Tested on a private production test world, engine v38, 2026-12-08/09. [tested prod v38 2026-12-08] [retest due]

- A check record (State Editor, Turn Data, Skill Checks) listed the skill, difficulty, tier (name, id, rank such as 2 of 7, magnitude, `isSuccess`), tick and modifiers. No roll or score was visible anywhere, so the score bands are documented but their use is not observable. [tested prod v38 2026-12-09] [retest due]
- `firstSuccessfulTierId` decides what counts as a success: set to `success`, only Success had `isSuccess` true and Basic Success and Mixed Results had it false. With the default `mixed-results`, Mixed Results counted as a success. [tested prod v38 2026-12-09] [retest due]
- The `action-success-level` condition follows rank: `lessThan "success"` matched Failure, Mixed Results and Basic Success. It matches the tier name, not the id (Nov 2026 test world: with a custom tier whose id differed from its name, only the name matched). [tested 2026-11] [retest due]
- Field notes (v37): tiers keep their ids and score bands, but names and prompts can be rewritten. [tested v37] [retest due]
- An NPC `successBonus` of 50 gave four critical-success attacks and -50 gave critical failure and mixed results; no damage line named it (prod v38, 2026-12-09). [tested prod v38 2026-12-09] [retest due]

Not tested yet: a custom tier count in play (2 or 20 tiers), custom prompts and per-tier `imageUrl` in the result card, and the actual score computation. [not yet tested]

- Round 6 (Dec 9, 2026) did not settle it: no Success-tier result came up, so the tier's `imageUrl` and prompt were not seen; Basic Success (`isSuccess` false) showed no image, which fits. [tested prod v38 2026-12-09] [retest due]
- Probe (POST /validate, prod, round 6, Dec 9, 2026): 2 and 20 tiers are valid; 1 and 21 fail `success-level-settings` "Use between 2 and 20 tiers." [validator 2026-12-09]

### Pitfalls

- **Renaming a tier** leaves `action-success-level` conditions pointing at the old name; the validator only warns `inactive-success-level-condition`. [validator 2026-12-21]
- **Using the id in a condition** also warns (`"great-success"` instead of `"Great Success"`). [tested prod v38 2026-12-09] [retest due]
- **Gaps and overlaps** in score bands are errors; each band starts one above the previous maximum. [tested prod v38 2026-12-09] [retest due]
- **Story checks on the same trigger** as `action-success-level` are an error (`game-state.invariant.trigger-action-success-level-story`): use a separate trigger. [validator 2026-12-21]
- **Image host.** Only official Latitude image-hosting HTTPS URLs pass. [official]

### Branch notes

Same blank-world tiers and validator answers on prod, beta and alpha (2026-12-08, no differences). Tiers became editable on Prod Oct 12; Alpha Sep 29 notes give the 2 to 20 range. Alpha only: a failed action evaluation retries once, then uses a medium-difficulty check (Alpha Nov 13). [validator 2026-12-08]

Evidence:
- Blank-world `successLevelSettings`, three branches, fetched Dec 8, 2026 (wiki `docs/api/prod/settings/successLevelSettings.json`).
- `POST /validate`, 107 cases on the starter world, Dec 8, 2026 (custom tier sets, errors above).
- Field survey, 2 real worlds per branch (14 tiers).
- Patch notes: Prod Oct 12, Alpha Sep 29, Alpha Nov 13.
- Live play, prod v38, Dec 8, 2026/09: check records, `firstSuccessfulTierId` `success`, `lessThan` by rank, `successBonus`.
- Field notes: tier names and prompts are rewritable.
