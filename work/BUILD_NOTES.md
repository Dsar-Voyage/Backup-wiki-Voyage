# Static wiki build

The generated site is in `docs/`, ready for GitHub Pages from `main` under the repository subpath. No commit or push was made. All work used this repository; no other wiki, browser, desktop automation, web search, or network fetch was used. `local/` was not opened, read, or copied.

## Rebuild

Python 3.9, standard library only. From the repository root in Git Bash:

```sh
"/c/Program Files/Python39/python.exe" -X utf8 tools/diff_branches.py &&
"/c/Program Files/Python39/python.exe" -X utf8 tools/build_site.py &&
"/c/Program Files/Python39/python.exe" -X utf8 tools/check_links.py
"/c/Program Files/Python39/python.exe" -X utf8 tools/test_wiki.py
```

The equivalent commands used in PowerShell were:

```powershell
& 'C:/Program Files/Python39/python.exe' -X utf8 tools/diff_branches.py
& 'C:/Program Files/Python39/python.exe' -X utf8 tools/build_site.py
& 'C:/Program Files/Python39/python.exe' -X utf8 tools/check_links.py
& 'C:/Program Files/Python39/python.exe' -X utf8 tools/test_wiki.py
```

Run these in order and stop on errors. No installation, server, or GitHub build is needed. Directly opening `docs/index.html` works for navigation, articles, and JSON trees. Browsers may block the search-index fetch over `file:`; the search directory remains available. For optional local search preview, run Python's `http.server` with `--directory docs` and open its local URL yourself.

`build_site.py` checks source hashes against `data/diff.json`; rerun the diff generator after official inputs or the field survey change. New articles do not need a new branch diff. Rebuilding deletes and recreates `docs/`, preserving the bytes of `CNAME` and `.nojekyll` if present, and always creating `.nojekyll`. It checks the resolved output directory before deletion and refuses linked output paths. Do not edit generated pages by hand.

## Implementation

- `tools/wiki_common.py`: explicit public input readers, guide component catalog, version metadata, inherited API parameters, evidence interpretation, and the single `SITE_NAME` constant.
- `tools/diff_branches.py`: all three comparison pairs; version metadata; added/removed paths and operations; summary, parameter, request, response, schema, and other contract changes; short guide-section hunks; probe errors/warnings; component catalog; settings, starter entities, world metadata, and blank-world verdicts. Missing and null values are distinct. Source SHA-256 hashes make stale diffs detectable.
- `tools/build_site.py`: landing, branch overviews, all editable components, every non-entity top-level `initialGameState` setting, complete API reference, blank-world downloads and trees, official guide directories, global comparisons, articles, agent documentation, machine files, and a static search directory.
- `tools/wiki_markdown.py`: front matter with quoted/unquoted scalars, inline or block lists, and comments; escaped Markdown headings, paragraphs, nested unordered/ordered lists, fences, inline code, emphasis, links, pipe tables, and note/warning blockquotes. Duplicate headings get unique anchors. Article-to-article `.md` links resolve to generated HTML. Raw HTML is escaped; images become links to avoid external runtime requests. This is a deliberately limited subset, not full YAML or CommonMark.
- `tools/site_assets/site.css` and `site.js`: one shared stylesheet and script, responsive three-column reference layout, warm light and dark palettes, IBM Plex fonts, branch accents, accessible tables and focus styles, native disclosures, per-node JSON copy controls, code copy controls, search with keyboard navigation, branch persistence, and an auto/light/dark theme cycle. Explicit branch URLs override stored preferences. Branch switching preserves the corresponding page where it exists and falls back to that branch's overview otherwise. Global pages use the stored branch for navigation without redirecting the reader.
- `tools/check_links.py`: HTML targets and fragments, duplicate IDs, relative project-subpath URLs, local assets, machine-file links, search result URLs, runtime-resource hosts, JSON validity, `.nojekyll`, and forbidden API-key prefixes.
- `tools/test_wiki.py`: regression coverage for typed/missing-value comparisons, inherited OpenAPI parameters, capped guide diffs, baseline-vs-component validator findings, Markdown safety and formatting, article rendering/link conversion, branch fallback, missing probes, JSON escaping, link-checker failures, and text contrast.

Machine outputs include `llms.txt`, `api/<branch>/index.json`, record and setting JSON, branch OpenAPI JSON, `api/diff.json`, source article Markdown, `search-index.json`, and `api/build.json`. Links inside branch machine indexes are relative to those files; search result URLs are relative to the site root. JSON trees are fully rendered HTML, so expanding them does not need JavaScript. Copy controls and live search do need JavaScript. The only external runtime resources are Google Fonts; all API/guide/GitHub links are ordinary user-followed links, not automatic requests. API-key-format examples are redacted from public output, including machine-readable copies.

## Source gaps and interpretation

- The provided snapshots do not record their last-checked date. Pages explicitly say **Last checked: not recorded**; the UTC build date is separate. Article verification dates are taken from their front matter. No verification dates were invented from file timestamps.
- Alpha's guide lists **Transform** as creator-editable, but `sources/alpha/probes/Transform.json` is absent. Its page and JSON identify the missing probe and unknown required fields. The component is still indexed, with a branch-switch fallback when it does not exist on production or beta.
- Production and beta have 23 editable component types; alpha has 24. Each has 28 non-entity top-level settings, 60 API operations, and 37 named schemas. The guide heading's older revision is not used to override the blank-world version metadata.
- Required fields are inferred only from missing-field errors in the supplied empty-component probes, with baseline errors removed. Ownership/companion-component/invariant issues are kept separately. An empty error list is not presented as a complete schema.
- The survey is production-only. Top-level counts measure records; nested arrays/maps can count multiple occurrences per record. The UI makes this distinction and does not extrapolate production fields onto beta or alpha.
- The site includes the nine supplied articles, preserving their evidence, verified dates, and branch scopes. It does not turn files under `work/` into additional factual articles.
- “Recent changes” is represented as current snapshot differences because there is no historical release timeline in the allowed inputs.

## Verification

The full Python 3.9 build produced **179 HTML pages** and **470 search entries**, including **9 articles**. The link checker reported **0 broken internal links or validation errors** across **18,287 internal links**. All **16 regression tests** passed. Node's built-in `--check` was also used to parse `site.js`; Node is not a build or runtime dependency.

The public-input manifest contains only `sources/`, `skeleton/`, and `data/`; article sources come only from `content/`. Output scans found zero files containing the forbidden API-key prefix and no `local/` output directory. The build uses an explicit input allowlist rather than copying repository directories.

Browser/visual testing was intentionally not performed because the task prohibited browser and desktop use. Responsive breakpoints and overflow handling were inspected in code, and the normal-text role palettes passed mathematical WCAG contrast checks at 4.5:1 or better in both themes. Actual rendering at 380 px and clipboard/search interaction in a browser remain for the maintainer's visual review.
