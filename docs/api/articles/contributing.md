---
title: "Contributing a guide or correction"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "This wiki's page template and article builder as of 2026-12-09: the Report a mistake links in the side rail and footer, the View article source link, the front matter fields and the content folders"
  - "This wiki's issue forms in .github/ISSUE_TEMPLATE as of 2026-12-09: correction, feedback and test request, with the fields listed on this page"
  - "This wiki's product principles and evidence rules (evidence over assertion; honest about limits; never copy the Unofficial Voyage Wiki; no keys or private ids)"
summary: "How anyone can report a mistake, send feedback, ask for a test or send a whole article, and the evidence a claim needs before this wiki publishes it."
---
This wiki is written for Voyage creators and the agents they build with, and it gets better when creators send what they find. You can report a mistake on any page, send feedback, ask for a test, or write a whole guide. This page explains how, and what evidence a claim needs before it goes up.

## Three ways to reach us

Each route is a short form on the wiki's public GitHub repository:

| Route | Use it for | The form asks for |
| --- | --- | --- |
| [Report a mistake](https://github.com/Dsar-Voyage/Backup-wiki-Voyage/issues/new?template=correction.yml) | A page that is wrong, missing something or out of date | The page, what's wrong, the evidence you have, and the branch |
| [Send feedback](https://github.com/Dsar-Voyage/Backup-wiki-Voyage/issues/new?template=feedback.yml) | Anything else about the wiki: what helped, what didn't, what you'd like to see | Your feedback, what you were trying to do, and what was confusing |
| [Ask for a test](https://github.com/Dsar-Voyage/Backup-wiki-Voyage/issues/new?template=test-request.yml) | A Voyage behavior you want checked in play or against the validator | The behavior, the branch, and why it matters to you |

You need a GitHub account to open an issue. The repository is public, so everything in an issue is public too (see [Keep it public-safe](#keep-it-public-safe)).

*Placeholder: a Discord or form link will be added here for readers without a GitHub account.*

## Report a mistake

Every page has a **Report a mistake** link: under "Something wrong?" in the side rail and again in the footer ("Report a mistake on this page"). It opens the correction form with the page's title and address already filled in, and nothing else about you. The form asks:

- **What's wrong:** quote or describe the line, and say what it should say;
- **Evidence you have:** a patch note, a validator message or a test;
- **Branch:** prod, beta, alpha, all branches, or not sure.

The evidence matters most: a correction with evidence can go up the same day, and one without evidence has to be tested first.

If a page is out of date because Voyage changed something, link the patch note or paste the validator message. The changelog pages keep Voyage's posts word for word, so we don't edit their text; tell us if a post is missing.

## Suggest a topic or ask for a test

Use [Send feedback](https://github.com/Dsar-Voyage/Backup-wiki-Voyage/issues/new?template=feedback.yml) to suggest a topic, and [Ask for a test](https://github.com/Dsar-Voyage/Backup-wiki-Voyage/issues/new?template=test-request.yml) when you want a behavior checked. Either way, say:

- what a creator is trying to do, and where they got stuck;
- what you already know, with your evidence;
- which branch you build on: prod, beta or alpha.

Topics with evidence behind them get written first. A topic we can't back yet goes on our test list. A claim marked **Retest due** is already on that list: it was tested on an older engine or document version, and we still believe it holds ([How we verify](https://dsar-voyage.github.io/Backup-wiki-Voyage/evidence.html#retest-due)).

## Write a guide

Articles are Markdown files in the repository's `content/` folder, one folder per section: `guides`, `engine` and `reference`. Every article page has a **View article source** link to its file, which is the best template. The front matter looks like this:

```yaml
---
title: "Your title"
section: guides
branches: [prod, beta, alpha]
verified: 2026-12-09
evidence:
  - "One line per source: what it was, which branch, which date"
summary: "One sentence that says what the reader gets."
---
```

- `branches` lists only the branches your evidence covers.
- `verified` is the date you last checked the claims.
- Each `evidence` line names a source a reader could check or repeat. Live play is described by date, branch and engine version, never by world id.
- Links to other articles use their Markdown path (`../guides/save-a-world.md`). Links to patch notes use the changelog anchor (`../prod/changelog.html#r-<id>`).

Send it as a pull request, or paste it into an issue if you don't use Git. Every article is also published as Markdown for agents at `api/articles/<slug>.md`, so write for both: plain sentences, exact field names in backticks, and JSON examples that validate.

## What counts as evidence

Every factual sentence needs a source. These are the kinds we accept, strongest first:

| Evidence | What it shows | What to include |
| --- | --- | --- |
| Live play | What the engine and narrator actually did | Date, branch, engine version, a new game or not, the exact action, what you saw, and how often (for example 2 of 6 turns) |
| `POST /validate` | What the official validator accepts or rejects | The JSON you sent, the stage (draft or publish), the branch, and the codes and messages verbatim |
| The official OpenAPI contract and agent guide | What Voyage documents for the Creator API | The section or path |
| Voyage's patch notes | What Voyage announced | A link to the post in our changelog |
| A field survey of real worlds | What real worlds use | Counts and field names, never world names |

How we write each kind:

- **Validation is not play.** A world that validates is well formed. It does not show how anything behaves in a game, and the article must not suggest it does.
- **Notes are announcements.** When only a patch note backs a claim, the article says "the notes say" and links it.
- **Untested is labeled.** Anything we have not seen in play is marked "not yet tested", and articles list those items so they can become tests.
- **Counts beat anecdotes.** "Followed on 2 of 6 turns" tells a reader more than "it worked".
- **Conflicts are shown.** When two sources disagree, the article gives both and says which one play supports.
- **Schema-only finds wait.** A field we only spotted in the schema, with no official mention and no test, is not listed until it has been tested.

## What we can't publish

- **Text copied from another site** without permission, including other Voyage wikis. Use them to find topics, then write from your own evidence.
- **Secrets and private details:** API keys, private or test world ids, emails, private repository names, Discord ids, and screenshots or logs that show any of these.
- **Guesses presented as facts.** A good guess can go in as an open question or a test idea.
- **Claims about unreleased plans** that no official source states.

## Keep it public-safe

Issues and pull requests are public. Before you post:

- Remove keys from any request you paste. A Creator API key starts with `[redacted API key]`.
- Replace a private world's id with "a test world".
- Trim logs to the lines that matter.

## What happens next

The wiki is community-run and not affiliated with Latitude. Each report is checked against its evidence, and the outcome is a fixed page, a new item on the test list, or a note on what evidence is missing. We can't promise a response time. Official sources refresh daily, so a page that changed upstream may already be fixed by the time you look again.

## Summary

- Use **Report a mistake** on any page; say what's wrong and, above all, how you know.
- Send feedback or suggest topics with the feedback form, and ask for a test with the test-request form.
- Write guides as Markdown in `content/` with the front matter above, and send them as a pull request or in an issue.
- Every fact needs a source; validation is not play; untested is labeled; counts beat anecdotes.
- Never post keys, private world ids or copied text.

**Read more:** [Building a world with an AI agent](building-with-an-ai-agent.md), [Building and saving a world](save-a-world.md), [Troubleshooting](troubleshooting.md), [Glossary](glossary.md).
