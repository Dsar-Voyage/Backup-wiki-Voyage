---
version: 1
slug: "docs-index-html"
primary_target: "docs/index.html"
related_targets: ["tools/build_site.py","tools/site_assets"]
---

# Surface brief: Voyage Community Wiki (whole site)

Scope: every page built by tools/build_site.py (home, branch overview, Start building, Creator API, blank world, guide index, record pages, settings, diff, articles, agents page). Mode: Read.

Audience and job: Voyage creators and people building agents against the Creator API, equal weight. They come with a question (what does this record hold, what links where, what does the validator say, how do I save safely) and need the answer fast, then keep reading during long build sessions.

Constraints: machine files under docs/api/ and every page URL stay as they are. Community-run, not Latitude's: stated on every page. Dsar-Voyage branding. Dark by default to match Voyage; light is a reader choice and must be designed too. No webfont host beyond Google Fonts; static, fast.

## Direction contract

History: the "Drawing Sheet" direction (seed:8c0094aa838a7fca) was built and rejected by Dsar on 2026-12-08 ("I don't like that style at all"). He asked for something "much more modern", that works on mobile, and "in theme with Voyage's current site". This contract replaces it.

THESIS: The wiki looks like it belongs next to voyage.io, so creators feel at home, while staying a fast reading reference. It refuses both the generic teal docs template and costume themes.

OWN-WORLD: Taken from voyage.io as observed on 2026-12-08 (computed styles, no assets copied): black ground (#000), raised surfaces #1b1f22 and #272c30, hairlines in pale-blue alpha, white text with pale-blue muted text, sky-blue accent #59c5ff with near-black text on it, IBM Plex Serif for headings over IBM Plex Sans body (IBM Plex Mono for code), 10px button radius, 12-16px surface radius, pill icon buttons, and on phones a floating glass pill dock with a round accent action. No Voyage logo or wordmark: our own name set in Plex Serif, "by Dsar-Voyage", and the not-affiliated line on every page. Status colors as tinted pills: red required/error, amber warning, green verified, violet for branch differences (numbered markers cross-lit with the rail list).

STORY: The reader lands, sees which branch they are on (accent pill), reads the page head (kind pill, title, lead, facts: branch, document version, sources fetched), finds the answer in the column, moves on through the sidebar, on-this-page rail or search. On a phone the dock gives home, browse drawer, search and branch switching with one thumb; the round accent button starts building.

FIRST VIEWPORT: Sticky blurred top bar (wordmark, pill search with / hint, branch segmented pill, theme button). Desktop: sidebar, column, rail. Phone: one-row top bar (wordmark, search, theme), page head, content, floating dock.

FORM: Voyage-aligned app docs. seed: none (direction given by the user: match voyage.io; no concept roll). Signature interaction: the phone dock (drawer, search, branch menu, build button), and difference markers that light with their rail row.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, and DESIGN.md.
