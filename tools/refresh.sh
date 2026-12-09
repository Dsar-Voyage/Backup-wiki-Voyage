#!/usr/bin/env bash
# Daily refresh of the Voyage Community Wiki: fetch the official sources, re-run the validator probes and the starter
# worlds, re-survey, rebuild, check, and push only when an input changed.
#
# Voyage calls: GET (public docs, blank worlds, survey worlds) and POST /validate only. This script makes no explicit
# write requests to Voyage. Note that reading a world through the alpha host returns it converted to the alpha layout
# without saving it, and that production updates older worlds when they are opened.
#
# It runs ONLY in a dedicated clone that holds the marker file local/REFRESH_CLONE (never in a working checkout),
# because when nothing changed it resets that clone with `git reset --hard` and `git clean`. Setup, once:
#   git clone https://github.com/Dsar-Voyage/Backup-wiki-Voyage.git <dir>
#   copy the private skeleton and survey lists from the local folder into <dir>/local/ and create <dir>/local/REFRESH_CLONE
# Key files stay outside the repo (VOYAGE_KEY_FILE, WIKI_SECRET_FILES). Log: work/logs/refresh.log (git-ignored).
cd "$(dirname "$0")/.." || exit 1
mkdir -p work/logs
PY="${WIKI_PY:-C:/Users/Dsar/Documents/Voyage Projects/Astravael/Astravael - Nexara/.venv/Scripts/python.exe}"
export VOYAGE_KEY_FILE="${VOYAGE_KEY_FILE:-E:/MHA_Dev_Build/mha/.key_test}"
export WIKI_SECRET_FILES="${WIKI_SECRET_FILES:-E:/MHA_Dev_Build/mha/.key}"
PUBLISHED=(sources skeleton data docs)
PRIVATE_DIR=local  # git-ignored; holds the private world lists the survey reads
step() { echo "-- $*"; "$PY" -X utf8 "$@" || { echo "FAILED: $*"; exit 1; }; }
{
  echo "=== $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  [ -f local/REFRESH_CLONE ] || { echo "REFUSED: not the dedicated refresh clone (local/REFRESH_CLONE missing)"; exit 1; }
  [ -z "$(git status --porcelain)" ] || { echo "REFUSED: the refresh clone has uncommitted changes"; git status --short; exit 1; }
  git checkout -q main && git pull --ff-only -q || { echo "FAILED: git pull"; exit 1; }
  step tools/fetch_sources.py
  step tools/fetch_changelog.py
  step tools/probe_components.py
  step tools/build_examples.py
  # these two start from sources/<branch>/examples/starter.json, so they run after build_examples rewrites it
  step tools/probe_template.py
  step tools/probe_field_types.py
  step tools/build_feature_examples.py
  step tools/probe_triggers.py
  # Weekly only: the limits probe makes a few thousand POST /validate calls (about an hour per branch, branches in
  # parallel), so it runs when data/limits/<branch>.json is missing or its "probed" date is 7 or more days old.
  if [ -n "$("$PY" -X utf8 tools/probe_limits.py --due 7)" ]; then step tools/probe_limits.py; fi
  if [ -f "$PRIVATE_DIR/survey_worlds.json" ]; then step tools/survey_worlds.py; fi
  step tools/diff_branches.py
  step tools/schema_history.py
  # the private Voyage library (path in a git-ignored file or VOYAGE_LIBRARY): scrubbed notes go to data/reference
  if [ -n "$VOYAGE_LIBRARY" ] || [ -f "$PRIVATE_DIR/voyage_library_path.txt" ]; then step tools/export_library.py; fi
  step tools/build_site.py
  step tools/check_links.py
  step tools/test_wiki.py
  git add -A -- "${PUBLISHED[@]}"
  # The build stamps fetch and check dates; those alone are not a change. data/diff.json is derived from the inputs.
  if git diff --cached --quiet -- sources skeleton data ':(exclude)sources/*/fetched.json' ':(exclude)data/diff.json'; then
    git reset -q --hard HEAD && git clean -fdq -- "${PUBLISHED[@]}"
    echo "no input changes; clone reset"
  else
    git diff --cached --stat -- sources skeleton data | tail -1
    step tools/scan_staged.py
    git commit -q -m "Daily refresh $(date -u +%Y-%m-%d): official sources, validator results or release posts changed" \
      -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git push -q origin HEAD:main && echo "pushed"
  fi
} >> work/logs/refresh.log 2>&1
