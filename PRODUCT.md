# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Two audiences with equal weight (confirmed by Dsar, 2026-12-08):

- **Voyage creators** building worlds by hand or with an AI agent, who read the pages while they work: what a record holds, how records link, what the validator accepts, how to save a world safely.
- **People building AI agents and tools** against the Voyage Creator API, who use the per-branch machine files (`docs/api/<branch>/`: `llms.txt`, `index.json`, skeletons, fields, examples) and the record JSON.

## Product Purpose

A community reference for building Voyage worlds through the Creator API, kept current from the official sources. It exists because the official guide is written for agents and the old Unofficial Voyage Wiki may vanish; the goal is to get this information across better than either. Success: a creator or an agent can build on any one of the three branches (prod, beta, alpha) from that branch's pages or folder alone, and every claim is backed by evidence.

## Positioning

Every fact is evidence-backed: fetched official sources, validator probes run against each branch, a starter world the official validator accepts on all three branches, link probes and field surveys of real worlds. Separate endpoints per branch so anyone can build on any one of the three. Refreshed daily and diffed between branches.

## Operating Context

- Static site on GitHub Pages: https://dsar-voyage.github.io/Backup-wiki-Voyage/ (repo Dsar-Voyage/Backup-wiki-Voyage).
- Built by `tools/build_site.py` (Python, no framework) from `sources/`, `skeleton/`, `data/`, `content/`; CSS and JS in `tools/site_assets/`. Output in `docs/`.
- Daily refresh at 7 AM from a dedicated clone; `tools/check_links.py` and `tools/test_wiki.py` must pass.
- Readers often have Voyage Studio open beside it.

## Capabilities and Constraints

- Three branches: prod (production), beta, alpha. Voyage retires beta on 2026-12-28 at 00:00 UTC. All three use the v39 entity layout with split place records (alpha first, beta since 2026-12-09, prod since 2026-12-15); alpha runs a newer compatibility revision.
- Per branch: overview, Start building (quickstart), Creator API, blank world, official guide index, record pages (fields, allowed values, starter example, links), settings, diff. Articles in `content/`. Search, light/dark theme.
- Community-run and not affiliated with Latitude: this must stay clear on every page.
- Never copy text from the Unofficial Voyage Wiki or its backup. No keys, private world ids or private repository names in the public site.
- Machine files and their paths are a public contract for agents; redesign must not move or rename them.

## Brand Commitments

- Credited "by Dsar" (Dsar, 2026-12-08; earlier "Dsar-Voyage"); still clearly unofficial and not Latitude's.
- Dsar's feedback: the previous look "feels like a generic codex site".
- American spelling.

## Evidence on Hand

Official agent guides and OpenAPI per branch (`sources/<branch>/`), validator results, component probes, starter worlds with verdicts, link probes, effect shapes (`sources/<branch>/examples/`), field surveys (`data/fields/`), branch diff (`data/diff.json`), 12 articles. No testimonials, usage numbers or endorsements exist; do not invent any.

## Product Principles

1. Evidence over assertion: show where each fact came from and how sure it is.
2. One branch, one place: every branch is complete on its own.
3. Humans and agents read the same truth: pages and machine files never disagree.
4. Fast and plain to use while building: findable in seconds, readable for long sessions.
5. Honest about limits: incomplete lists and unprobed behavior are labeled as such.
