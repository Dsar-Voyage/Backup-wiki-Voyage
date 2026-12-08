---
name: Voyage Community Wiki
description: Community reference for building Voyage worlds, styled to sit beside voyage.io.
colors:
  ground: "#000000"
  raised: "#101315"
  surface: "#1b1f22"
  surface-2: "#272c30"
  line: "rgb(255 255 255 / .09)"
  line-2: "rgb(199 231 255 / .16)"
  hover: "rgb(199 231 255 / .07)"
  active: "rgb(199 231 255 / .13)"
  text: "#ffffff"
  text-2: "rgb(224 240 255 / .68)"
  text-3: "rgb(224 240 255 / .5)"
  accent: "#59c5ff"
  on-accent: "#131313"
  danger: "#ff7a7a"
  warn: "#ffc35a"
  ok: "#5fd39a"
  diff: "#c9a7ff"
  light-ground: "#ffffff"
  light-raised: "#f6f8fa"
  light-surface: "#eef2f5"
  light-text: "#0c1014"
  light-text-2: "#46525e"
  light-text-3: "#5b6670"
  light-accent: "#08629f"
  light-danger: "#b42424"
  light-warn: "#7d4f00"
  light-ok: "#146c42"
  light-diff: "#6a3fcf"
typography:
  h1:
    fontFamily: "IBM Plex Serif, Georgia, serif"
    fontSize: "clamp(2.15rem, 4.2vw, 3.25rem)"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.015em"
  h2:
    fontFamily: "IBM Plex Serif, Georgia, serif"
    fontSize: "1.75rem"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  h3:
    fontFamily: "IBM Plex Sans, system-ui, sans-serif"
    fontSize: "1.3rem"
    fontWeight: 600
    lineHeight: 1.3
  body:
    fontFamily: "IBM Plex Sans, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: "0.1px"
  label:
    fontFamily: "IBM Plex Sans, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    letterSpacing: "0.06em"
  code:
    fontFamily: "IBM Plex Mono, ui-monospace, monospace"
    fontSize: "0.87em"
    fontWeight: 400
rounded:
  xs: "6px"
  sm: "8px"
  button: "10px"
  md: "12px"
  lg: "16px"
  pill: "999px"
spacing:
  gutter-phone: "16px"
  gutter: "20px"
  column-gap: "56px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.button}"
    padding: "9px 18px"
    height: "44px"
  button-secondary:
    textColor: "{colors.accent}"
    rounded: "{rounded.button}"
    padding: "9px 18px"
    height: "44px"
  icon-button:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    rounded: "{rounded.pill}"
    size: "44px"
  search-field:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.pill}"
    height: "44px"
  branch-tab-current:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.pill}"
  panel:
    backgroundColor: "{colors.raised}"
    rounded: "{rounded.md}"
  branch-card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "18px"
---

# Design System: Voyage Community Wiki

## Overview

The wiki should look like it belongs next to voyage.io. A creator moving between the game and the reference should feel at home in both. It is still a reading reference, so the look stays quiet behind the text. The palette and type come from Voyage's site as observed on 2026-12-08 (computed styles only; no Voyage assets, logo or wordmark are used): a black ground, IBM Plex Serif headings over IBM Plex Sans, a sky-blue accent, rounded raised surfaces, and a floating dock on phones. It is community-run: our own name, "by Dsar", and a not-affiliated line on every page.

Dark is the default. Light is a reader choice, stored per browser, and is designed with the same structure. The earlier "Drawing Sheet" direction was built and rejected by Dsar on 2026-12-08. It is gone and must not come back.

## Colors

### Primary
- **Voyage sky (`accent`, #59c5ff)**: everything you can press or follow (links, primary buttons, the current branch, focus rings, the dock's build button). Text on it is near-black (`on-accent`). In light theme it deepens to #08629f so it holds 4.5:1 on white, on the raised and surface grounds, and on its own 14% wash.

### Neutral
- **Ground** #000, **raised** #101315 (panels, tables, code), **surface** #1b1f22 (inputs, icon buttons, cards), **surface-2** #272c30 (hover on surfaces). Hairlines and hover washes are pale-blue alphas, never grey.
- Text: white, then pale blue at 68% and 50%.

### Named Rules
- **Status is a tinted pill.** Red: required or error. Amber: warning or pending upgrade. Green: verified. Violet: branch difference. Tint = the color at 14% over the ground, and the text is the color itself. Never use accent blue for a status.
- **Every small text color reaches 4.5:1** on the ground, raised and surface colors, and every status color also reaches 4.5:1 on its own 14% tint, in both themes. The light theme's status colors are deepened for this (#b42424, #7d4f00, #146c42, #6a3fcf); the dark values are unchanged. `test_theme_tokens_meet_contrast` reads the tokens from site.css and checks every pair.
- **Branch tags are not statuses.** The small Prod/Beta/Alpha tags on changelog lines are all sky, the same as any branch link; branches are never told apart by red, amber or green.
- **Violet means "differs between branches", and only that.** Numbered violet markers in the content match the numbered rows of the rail's Branch differences list, and the two light together.

## Typography

IBM Plex Serif 700/600 for h1 and h2. IBM Plex Sans for everything else (h3 and h4 at 600, body 16px/1.65, letter-spacing 0.1px as on voyage.io). IBM Plex Mono for code and ids. All load from Google Fonts through a `<link>` in each page's head, after `preconnect` hints to fonts.googleapis.com and fonts.gstatic.com (no CSS `@import`, which delays the first paint), with system fallbacks. Self-hosting needs font files from a trusted source checked into the repo; until then the `<link>` stays.

### Hierarchy
h1 clamp(2.15rem → 3.25rem) serif → h2 1.75rem serif → h3 1.3rem sans → h4 1.04rem sans, muted → body 16px. Small labels: 12px, uppercase, letter-spacing 0.06em, used only for the rail and sidebar section names and "Sources".

### Named Rules
- **No eyebrows.** Nothing sits above a page title. The page kind is the first item in the facts row under the lead.
- **Inline code breaks only after `.` `/` `_` `-`.** The builder inserts `<wbr>` at those points, so field paths and issue codes never split mid-word.

## Layout

- **Desktop:** sticky blurred top bar (wordmark, pill search with a `/` hint, branch segmented pill, theme button). Below it, three columns: sidebar 260px, reading column up to 52rem, rail 15rem (On this page, Branch differences, For agents). The top bar and the shell share one width (`--shell`: sidebar + column + rail), so the whole block is centered on wide screens instead of the rail drifting to the far edge.
- **Home hub:** no breadcrumb, title block or rail, and no sidebar above 980px (it stays in the phone drawer). A centered hero (serif h1, lead, a 58px pill search trigger with the `/` hint, Start building plus one secondary action, a one-line facts row), then twelve quick-jump tiles in four columns (icon in a sky-wash square, title, one line; World checker and Validator messages first, and a Trigger builder tile where "Community articles" used to be), then shelves with a serif h2 and a right-aligned "more" link with an arrow: Branches, Latest releases, Community articles, What differs, Read the evidence.
- **Community articles shelf:** nine cards in a 3-column grid: the five saving and publishing guides first (save-a-world, safe-saves, v38-entities, publish-checklist, troubleshooting), then the newest by verified date. Phones show the first four only. A "Browse all N articles" button and the shelf's "more" link go to `articles/index.html`, which lists every article by section (Guides, Engine notes, Reference notes).
- **Article order:** within a section, articles follow an optional `order:` whole number in their front matter, then the default order in `build_site.py` (`ARTICLE_ORDER`), then the title. The sidebar, the article index and the home shelf all use it.
- **Below 1240px:** the rail drops under the content.
- **Below 980px:**
  - the sidebar becomes a slide-in drawer with a scrim and a header row ("Browse the wiki" and a round close button). While it is open, the page behind it is `inert`; closing it (the close button, the scrim or Escape) returns focus to the button that opened it;
  - the header search and branch tabs move into a floating glass dock at the bottom (Home, Browse, Search, Branch menu), with a round accent Start-building button beside it;
  - the page keeps 120px of bottom clearance for the dock.
- **Below 560px:** tables become stacked cards. Each cell shows its column name as a label (from `data-label`).
- Below 560px, the first row of a stacked table card draws a hairline between its cells, the same as the rows below it.
- Page gutters are 16px on phones and 20px from 980px up.
- Without JavaScript, the sidebar is an inline disclosure, the search field shows in the top bar, and there is no dock.

## Elevation & Depth

Depth comes from surface steps (ground → raised → surface → surface-2) and hairlines, not shadows. The only shadow (`0 18px 48px rgb(0 0 0 / .6)`) is on floating things: the search results, the drawer, the dock and its branch menu, and the toast. The top bar and dock use backdrop blur.

## Shapes

- Small inline things (inline code, keyboard hints, HTTP method tags, focus rings) are 6px (`--r-xs`).
- Buttons are 10px.
- Panels, tables and code blocks are 12px.
- Cards, notes and the search results are 16px.
- Search, branch tabs, icon buttons, status pills and the dock are fully round.

## Components

### Buttons
- Primary is filled sky with dark text.
- Secondary is a sky outline, like voyage.io's "Join a Game".
- Ghost is a hairline outline with muted text.
- All are 44px tall; small ones are 38px.
- They scale to 0.97 when pressed.

### Chips
Status pills (see Named Rules). The "Key rule" note label is a filled sky pill.

### Cards / Containers
- Article cards on the home page: raised panel, 1px hairline, title (whole card clickable), a summary clamped to three lines, and the section name with a Verified pill pinned to the bottom.
- Branch cards on the home page: surface, 16px radius, a fact list, and actions pinned to the bottom. On phones they become a horizontal snap row, like voyage.io's shelves.
- Tables, code, JSON trees and disclosure boxes sit on the raised panel.
- Key-rule notes: a sky-tinted panel. Warnings: an amber-tinted panel.
- Checker findings: one raised card per finding with a severity pill (Error red, Warning amber, Note muted) in a left column, then the title, the reason with a "Read:" link to the evidence, and a collapsible item list. The summary above them has a 4px left rule in the worst severity's color and a stat row.
- Validator message entries: the code as a mono h2, a severity badge with where it was seen, Meaning and Fix lines, then the verbatim messages as code. A sticky raised filter box sits above them.

### Inputs / Fields
The search field is a 44px pill on surface, with a sky border on focus. Results drop down in a raised 16px panel, and the selected row is washed.
Tool inputs (the checker's paste box and branch select, the message filter) are raised 12px boxes in mono with a sky focus ring. The checker's file picker is a dashed drop zone that turns sky on hover or drag.

### Head and theme
- Each page's `<title>` is the page, its branch when the title does not already name it, then the site name; the home page is the site name alone.
- Each page has a canonical link and Open Graph tags (title, description, address), a sky "page" favicon (`assets/favicon.svg`), and a `theme-color` meta that site.js keeps in step with the theme.
- The theme button shows a sun in dark theme (switch to light) and a moon in light theme.
- `404.html` uses the same shell, with a `<base>` at the site root so its links work at any missing address, and `noindex`. `robots.txt` and `sitemap.xml` list every page except the 404 page.

### Navigation
- The sidebar is a stack of collapsible groups (Branch, World records, World settings, Guides, Engine notes, Reference notes, Tools, All branches). Each summary shows the group name, a count pill and a chevron. The group holding the current page starts open with a sky count pill; the Branch group is open by default; other groups remember what the reader opened (localStorage `voyage-wiki-nav`). Links sit on an indented hairline; they are muted, hovering washes them, and the current page is a filled pale-blue wash.
- Branch-neutral nav labels follow the reader's branch: the Branch group shows "Prod changelog" (or Beta, Alpha), and the All branches group has "All changelogs" and "All articles".
- Branch tabs are a segmented pill; the current branch is filled sky. The dock's branch menu is a plain disclosure of links (no ARIA menu roles); its button says "Branch: prod", and Escape closes it.
- On phones the dock replaces both.

### Reference pages
- The Creator API page has a "Studio actions in the API" table per branch (Studio action, group, the Creator API operation linked to its endpoint, or why it is not in the API), and an "Analytics views" table.
- The official guide index gives each section its own anchor (`guide.html#<section-title>`), and the section title links to itself.
- Code blocks can be focused (`tabindex="0"`) and are labeled with their language, so keyboard readers can scroll them.
- Tool results (checker, compare, script check) have one live status line each; the result lists themselves are not live regions.

### Changelog tools
Each changelog page has a "Show creator changes only" toggle (pressed state is sky-washed, remembered in localStorage `voyage-wiki-creators`) and an Atom feed button. Creator lines are matched by keyword at build time; each release shows its creator-line count in sky.

### Signature: the phone dock
A floating glass pill with four icon buttons (Home, Browse, Search, Branch) and a round sky Start-building button. Each branch-aware page links into the same page on the chosen branch.

## Do's and Don'ts

### Do:
- Match voyage.io's materials: black ground, Plex Serif over Plex Sans, sky accent, rounded surfaces.
- Keep "by Dsar" and the not-affiliated footer on every page.
- Design every new component for the phone first: stacked, thumb-reachable, no sideways page scroll.

### Don't:
- Don't use Voyage's or Latitude's logo, wordmark or images.
- Don't put eyebrows or kickers over titles, and don't use stat tiles.
- Don't use red, amber, green or violet for anything but their status.
- Don't bring back the Drawing Sheet look (zone grids, title blocks, sheet numbers).
