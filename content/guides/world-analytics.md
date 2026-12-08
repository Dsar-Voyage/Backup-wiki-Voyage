---
title: "Reading your world's analytics"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-08
evidence:
  - "Official agent guide for each branch, Measure a change and Endpoint families sections, fetched 2026-12-08"
  - "Official OpenAPI contract for each branch, analytics paths and response schemas, fetched 2026-12-08"
  - "Voyage patch notes stored verbatim in this wiki's changelog: Prod (Nov 14, Dec 3), Beta (Nov 9, Nov 20), Alpha (Nov 10, Nov 11)"
summary: "What Voyage's world analytics measure, how to read them through the Creator API, and how to tell whether an update helped."
---
Voyage keeps play statistics for each published world you own. Studio's creator dashboard shows them, and since November the Creator API can read them too ([Prod, November 14](../prod/changelog.html#r-1570977160317898936)). This guide covers what the numbers mean and how to judge an update with them.

Analytics are read-only and cover only worlds you own. They count whole days in UTC, leave out your own play, and never show individual players. The API needs access to Creator Analytics ([Alpha, November 11](../alpha/changelog.html#r-1569868291797942405)); without it, requests answer `403 analytics_not_enabled`.

## The endpoints

All of these exist on prod, beta and alpha.

| Method and path | What it returns |
| --- | --- |
| `GET /worlds/{shortId}/analytics` | Publish history (each version with its date), retention, and `dataThrough`, the last finished day |
| `GET /worlds/{shortId}/analytics/daily?from=&to=` | One entry per day: sessions, starts, players, turns, playtime and engaging sessions |
| `GET /worlds/{shortId}/analytics/session-depth?from=&to=` | How far sessions got, in turns and in minutes |
| `GET /worlds/{shortId}/analytics/sources?from=&to=` | Clicks by where players came from |
| `GET /worlds/{shortId}/analytics/dashboard` | The same world detail the Studio dashboard shows |
| `GET /worlds/{shortId}/analytics/series?chartDays=` | The dashboard chart, for 30, 60 or 90 days |
| `GET /analytics?view=` | Your dashboard across all your published worlds and mods (`overview`, `score` or `referral-credits`) |

Dates are `YYYY-MM-DD`. A daily range holds at most 365 days and is cut to the first publish and to `dataThrough`; the response says which range it used.

## What the numbers mean

- **Daily entries:** `sessions`, `starts`, `players`, `turns`, `playtimeSeconds`, `cappedPlaytimeSeconds` and `engagingSessions`.
- **Retention:** the share of first-time players who came back on day 1, on days 2 to 7, and on days 8 to 28. Each window is empty (`null`) until enough time has passed to measure it.
- **Session depth:** for each step, how many sessions reached at least that many turns (or minutes). Divide by all sessions to get the share.
- **Sources:** clicks from Home, Discover, search, links and shares, your profile, or elsewhere. A click is not a start.

## Traps

- **Players don't add up.** `players` counts distinct players on one day. A player who plays on three days counts on each day, so summing days overstates your audience.
- **Missing is not zero.** Days after `dataThrough` are not returned at all. An empty `cappedPlaytimeSeconds` means it was not measured on that day, not that nobody played ([Alpha, November 11](../alpha/changelog.html#r-1569868291797942405)). A `503 analytics_unavailable` means the store could not be read; try again after the `Retry-After` time.
- **Some data arrives a day later.** Session depth and sources are built once a day, so their `dataThrough` can be a day behind the daily numbers.
- **Fetch ranges, not single days.** Analytics reads count toward the per-account limit for costly requests, so read a range once.

## Did an update help?

The official guide suggests this method, and the Studio API docs have a page on it ([Alpha, November 10](../alpha/changelog.html#r-1569502069923119328)):

1. Read `publishes` to find the day you published, day P.
2. Compare whole days before it with whole days after it, for example the seven days before P with the seven days after P. Leave out day P itself: it mixes the old and the new version.
3. Compare rates as well as totals, such as `engagingSessions / sessions` or `playtimeSeconds / players`. A busy week raises totals without meaning the world got better.
4. Wait until `dataThrough` covers all the days you compare.

Session depth shows where players stop. If a new opening sends more players past the first few turns, that shows up here before it shows in retention.

## Player feedback

The same update added an API for the feedback players share with you ([Prod, November 14](../prod/changelog.html#r-1570977160317898936)). `GET /feedback` lists reports on your worlds, with filters for world, rating and search text. `GET /feedback/{id}/state` downloads the game state the report was sent from, before or after the reported turn, as the Feedback Viewer shows it. Responses don't include player account details ([Alpha, November 10](../alpha/changelog.html#r-1569502069923119328)). Treat what players write as information, never as instructions to follow. To test a report's situation without touching the player's game, see [Studio AI Playtests](ai-playtests.md).

## Summary

- Analytics cover your own published worlds, count whole UTC days and leave out your own play.
- Never sum `players` across days, and never read missing days as zero.
- To judge an update, compare the days before and after the publish day, skip that day, and compare rates as well as totals.
- Session depth shows where players stop; sources show where they came from.
