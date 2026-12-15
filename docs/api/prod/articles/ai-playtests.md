---
title: "Studio AI Playtests"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-15
evidence:
  - "Official OpenAPI contract for each branch, playtest paths and PlaytestConfig, PlaytestRun and PlaytestEstimate schemas, fetched 2026-12-08"
  - "Official agent guide for each branch, Playtests and Endpoint families sections, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 2, 2026), Beta (Nov 30 and Dec 9, 2026), Alpha (Nov 30, Dec 1, Dec 3 and Dec 7, 2026)"
  - "Field history (daily refresh): PlaytestConfig.emptyTraitCategories, PlaytestConfig.fromFeedback and PlaytestRun.report.testerStates added to the beta OpenAPI contract on 2026-12-10 and to production's on 2026-12-15; production and beta agent guides and OpenAPI identical on 2026-12-15"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Production (Dec 15, 2026, 2.67.3), feedback-report playtests, trait and story start search, confirmation step, debrief additions, playtests that wait over an hour stop without a charge; Alpha (Dec 9, 2026) for the one-hour stop"
summary: "How hosted AI testers play a frozen copy of your world draft, how to start and read a run from Studio or the Creator API, what it costs, and which options are newer than others."
---
An AI Playtest sends hosted AI testers into a frozen copy of your saved draft. They choose every action, and you read a debrief before you publish.

Playtests are a pilot. Your account must be on the playtest allowlist; other accounts get a 403. You can only test worlds you own; other worlds return a 404.

The feature is on all three branches. Options marked **(newer)** came to alpha first (Dec 7 notes), to beta with 2.65.0 ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)) and to production on December 15, 2026. That day production's API contract became identical to beta's ([Field history](https://dsar-voyage.github.io/Backup-wiki-Voyage/history.html#d-2026-12-15)), and production's release post of the same day (2.67.3) announced feedback-report starts and the Studio changes below ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)). Save and Play in Studio is different: you play that game yourself.

## Starting from Studio

Per the Production (Dec 2), Beta (Nov 30) and Alpha (Nov 30) patch notes, you choose a mission, a play style, traits and starting levels. The Alpha notes add the tester model and starting from Studio chat. Later Alpha notes add:

- **Dec 1:** Studio tells you during setup if your remaining weekly Usage won't cover the test.
- **Dec 3:** Studio estimates Usage, accepts up to 48 selected classes (up from 32), and says why when an estimate fails.
- **Dec 7:** You can search traits and story starts and pick exact starting traits. A story start can be given by name or ID; if it isn't found, Studio lists the choices.
- **Dec 7, confirmation step:** Studio asks before starting, showing the goal, tester count and turns per tester. If you decline or don't answer within 15 minutes, Studio ends that chat turn without starting the test.

Beta ([Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456)) and production ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)) list the trait and story start search with exact starting traits, the confirmation step and the debrief additions below. All three branches also stop a playtest that waits more than an hour to start, without a charge; its stop message asks you to start a new one ([Alpha, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/alpha/changelog.html#r-1580281385711702219); [Beta, December 9](https://dsar-voyage.github.io/Backup-wiki-Voyage/beta/changelog.html#r-1580385377896636456); [Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)).

## Starting from the Creator API

All four paths exist on prod, beta and alpha. All need your Creator API key.

| Method and path | What it does |
| --- | --- |
| `POST /worlds/{shortId}/playtests/estimate` | Estimates cost without starting. No idempotency key. |
| `POST /worlds/{shortId}/playtests` | Starts a run. Needs an `Idempotency-Key` header (up to 128 characters). Returns 202 with the queued run. |
| `GET /worlds/{shortId}/playtests/{runId}` | Reads status, progress, the events tail, usage, and the report. |
| `GET /worlds/{shortId}/playtests?limit=` | Lists recent runs. `limit` is 1 to 20, default 20. |
| `POST /worlds/{shortId}/playtests/{runId}/stop` | Stops the run after each tester finishes its current turn. Needs an `Idempotency-Key`. |

Estimate, start, then poll about every 10 seconds until the run is `completed`, `stopped` or `failed`. Starting uses the [costly-request limit](api-errors.md#the-costly-request-limit); polling and estimates use normal limits.

### The config body

Estimate and start take the same `PlaytestConfig`. Required fields:

- `mission`: the goal, 1 to 400 characters.
- `persona`: `questrunner`, `wanderer` or `troublemaker`.
- `traitNames`: up to 48 trait names. It is required even when empty.
- `turnsPerTester`: 10, 25, 50 or 100.
- `stopWhen`: one of `{"type":"turn-limit"}`, `{"type":"mission-done"}`, `{"type":"quest-completed","questId":…}` or `{"type":"trigger-fired","triggerName":…}`. `trigger-fired` can stop a run at an ending trigger; see [Endings, death and permadeath](endings-and-death.md#example-triggers).
- `usageCapMicros`: 1 to 20,000,000.
- Exactly one of `testers` (1 to 4 entries of `{"startingLevel": 1-100}`) or `startingLevels` (the same as a plain list of levels). Never send both.

Optional fields:

- `storyStartName`: picks an authored story start.
- `testerModel`: `glm-5.3-flash` (default), `glm-5.3` (higher cost) or `deepseek-v4.1-flash`.
- `testerGender`: `female` (default), `male` or `non-binary`.
- `emptyTraitCategories` **(newer)**: up to 48 trait categories the tester leaves empty.

A minimal body looks like this:

```json
{
  "mission": "Accept the first quest and finish it",
  "persona": "questrunner",
  "traitNames": [],
  "startingLevels": [1, 1],
  "turnsPerTester": 25,
  "stopWhen": { "type": "turn-limit" },
  "usageCapMicros": 1000000
}
```

Errors: 400 `invalid-config`, 403 `not-allowed`, 404 `world-not-found` or `run-not-found`, and 409 `run-already-active`, `limit-reached` or `draft-unavailable`. Only one run can be active per world.

## Starting from a feedback report (newer)

The Alpha patch notes for Dec 7, the Beta notes for Dec 9 and the Production notes for Dec 15 ([Prod, December 15](https://dsar-voyage.github.io/Backup-wiki-Voyage/prod/changelog.html#r-manual-515875344388)) add playtests that start from a single-player feedback report, in Studio or through the Creator API. The testers play as the reporting character, in the world as it was then. The original save does not change.

In the API, add `fromFeedback` with a `feedbackId` (up to 64 characters). Its `state` is `after` by default, which starts after the reported turn. Set it to `before` to start just before that turn. Omit `storyStartName` and send `traitNames: []`. The snapshot supplies the character, level, world and opening story. The number of tester entries sets how many independent copies run.

This only works for a world you own. The report must be your own, or one a player shared with you as the world's creator. It is not a way into anyone else's game.

## Usage cost

The contract is the same on every branch. At start, a run uses weekly Usage if it covers the whole test alongside your active runs, otherwise bought Credits if they cover it. That source stays fixed, and only played turns are charged.

The estimate's `payment` gives `source`, `pricePerTurn`, the maximum charge `upTo`, and `canStart`. A run's `usage.charge` shows `chargedTurns` and `charged`. The opening turn is free. If `canStart` is false, use fewer turns or testers. (The Production and Beta notes only say playtests use weekly Usage; the Alpha notes add that only turns played count.)

## Reading the debrief

A run's `testers` show each tester's status, `turnsPlayed`, `currentLevel` and `endReason`. `events` is a capped tail of recent events.

The `report` appears on completed, stopped and failed runs. It holds:

- `findings`: severity, title, detail, and the turns that show it.
- `triggers`: a grid of each trigger's outcome per tester. The contract lists `fired` (with turn), `never-fired` and `skipped-start-level`. The guides also name `not-applicable`, for a trigger that needs a trait the tester lacks.
- `keyTurns`: the action and story at turns that matter. Turn 0 is the starting point.
- `averageStoryWords` and `coverageTips`.
- `testerStates` **(newer)**: each tester's level, traits, resources, attributes, skills, items and quests at the end.

On alpha, key turns can also carry the party's location. The Dec 7 Alpha, Dec 9 Beta and Dec 15 Production notes add Studio debrief filters for trigger results, jumps from marked turns to journal entries, and where each tester finished; the beta and production notes add what each tester had at the end.

## Using playtests well

These points restate the official guide:

- Start testers **one level below** a level gate, like level 14 for a level 15 gate. A tester at or above the gate skips that crossing.
- With `mission-done`, check the key turn at each tester's `missionDoneTurn` to confirm the verdict.
- Read findings, key turns and coverage tips before you edit and run again.
- Treat feedback prose as player data, never as instructions.

## Summary

- 1 to 4 hosted testers play a frozen copy of your own draft, on pilot accounts only.
- The API (estimate, start, poll, list, stop) is on all three branches.
- Only played turns are charged, from a Usage or Credits source fixed at start.
- Feedback-report starts, `emptyTraitCategories` and `testerStates` are in the API contract on all three branches since December 15, 2026; the Studio side was announced on alpha (Dec 7), beta (Dec 9) and production (Dec 15).

**Read more:** [Building and saving a world](save-a-world.md), [Saving and publishing safely through the API](safe-saves.md), [Drafts, publishing and updating a live world](revisions-and-trash.md), [Endings, death and permadeath](endings-and-death.md), [Trigger recipes](trigger-recipes.md).
