"""Fetch the primary sources for every Voyage branch (prod, beta, alpha).

Public (no key):  sources/<branch>/openapi.json, sources/<branch>/agent-guide.md
With a key:       skeleton/<branch>/world.json  (a blank world created on each branch, account ids removed)
                  sources/<branch>/validate_*.json (what the official validator says about the blank world)

The key and the skeleton world ids stay on the maintainer's machine:
  VOYAGE_KEY_FILE=<path to a Creator API key file>
  local/skeletons.json = {"prod": "<shortId>", "beta": "<shortId>", "alpha": "<shortId>"}   (git-ignored)
Without them only the public files are refreshed (this is what the GitHub Action does).

Usage: python -X utf8 tools/fetch_sources.py
"""
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRANCHES = {
    "prod": "https://api.aidungeon.com/creator/v1",
    "beta": "https://api-beta.aidungeon.com/creator/v1",
    "alpha": "https://api-alpha.aidungeon.com/creator/v1",
}
UA = "Mozilla/5.0 (compatible; voyage-community-wiki/1.0)"  # generic, no personal identifiers


def call(url, key=None, body=None):
    headers = {"User-Agent": UA}
    if key:
        headers["Authorization"] = "Bearer " + key
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    last = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500:
                return e.read()
            last = e
        except Exception as e:  # transient
            last = e
        time.sleep(4 * (attempt + 1))
    raise RuntimeError("%s: %s" % (url, last))


def write(rel, data):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, (dict, list)):
        data = (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()
    p.write_bytes(data)


def scrub(world):
    """Remove everything tied to the account that created the blank world."""
    w = dict(world)
    w["shortId"] = "BLANK-SKELETON"
    w["title"] = "Blank world"
    return w


def main():
    key = None
    kf = os.environ.get("VOYAGE_KEY_FILE")
    if kf and Path(kf).exists():
        key = Path(kf).read_text().strip()
    ids = {}
    local = ROOT / "local" / "skeletons.json"
    if local.exists():
        ids = json.loads(local.read_text())

    for branch, base in BRANCHES.items():
        write("sources/%s/openapi.json" % branch, json.loads(call(base + "/openapi.json")))
        write("sources/%s/agent-guide.md" % branch, call(base + "/agent-guide.md"))
        stamp = {"fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "host": base}
        write("sources/%s/fetched.json" % branch, stamp)
        print(branch, "public docs ok")
        if not (key and ids.get(branch)):
            continue
        got = json.loads(call(base + "/worlds/" + ids[branch], key))["data"]
        world = scrub(got["world"])
        meta = {k: v for k, v in got.items() if k in ("savedVersion", "pendingVersionUpgrade")}
        write("skeleton/%s/world.json" % branch, world)
        write("skeleton/%s/version.json" % branch, meta)
        igs = world["initialGameState"]
        for stage in ("draft", "publish"):
            res = json.loads(call(base + "/validate", key, {"stage": stage, "world": {"initialGameState": igs}}))
            res.pop("requestId", None)  # differs on every call; not evidence
            write("sources/%s/validate_blank_%s.json" % (branch, stage), res)
        print(branch, "skeleton + validator ok", meta.get("savedVersion"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
