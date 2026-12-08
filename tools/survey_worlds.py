"""Field survey for every branch: read the same test-account worlds through each branch's host (GET only; a read
converts to that branch's current format and saves nothing), then run field_inventory on the reads.

The world ids live in local/survey_worlds.json ({"worlds": [...]}), which is git-ignored, and the reads stay in
local/survey/. Only field names, types, counts and enum-like values reach data/fields/<branch>.json.

Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/survey_worlds.py
"""
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_sources import BRANCHES, ROOT, call  # noqa: E402


def main():
    key = Path(os.environ["VOYAGE_KEY_FILE"]).read_text().strip()
    ids = json.loads((ROOT / "local" / "survey_worlds.json").read_text(encoding="utf-8"))["worlds"]
    out = ROOT / "local" / "survey"
    out.mkdir(parents=True, exist_ok=True)
    for branch, base in BRANCHES.items():
        files = []
        for n, sid in enumerate(ids):
            res = json.loads(call(base + "/worlds/" + sid, key))
            f = out / ("%s_%d.json" % (branch, n))
            f.write_text(json.dumps(res), encoding="utf-8")
            files.append(str(f))
        note = ("Field paths shared by all %d real worlds read through the %s host, which converts a world to the "
                "branch's current format on read. Setting paths limited to those in the blank world. Names, types and "
                "counts; values only for an allowlist of engine vocabulary fields. {id} = a map key (never published)."
                % (len(ids), branch))
        subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools" / "field_inventory.py"), branch,
                        "--note=" + note] + files, check=True)
        print(branch, "surveyed", len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
