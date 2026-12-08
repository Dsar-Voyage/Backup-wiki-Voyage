"""Refuse a commit that would publish a secret or a private id.

Checks every staged file (the index copy, not the working tree):
  - only paths under sources/, skeleton/, data/ and docs/ may be staged;
  - no API key value from the key files named in VOYAGE_KEY_FILE / WIKI_SECRET_FILES (';'-separated);
  - no world id listed in the skeletons.json or survey_worlds.json files under local/;
  - no term listed in local/private_terms.txt (private repository names and the like);
  - no bearer token, email address or local/ data path.
WIKI_SCAN_ALL=1 scans every staged path instead (for manual commits of tools and content).
Prints only the file name and the kind of match, never the matched text. Exit 1 on any finding.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = ("sources/", "skeleton/", "data/", "docs/")
PATTERNS = {
    "bearer token": re.compile(rb"Bearer\s+[A-Za-z0-9._-]{12,}"),
    "email address": re.compile(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.(?:com|net|org|io|dev)\b"),
    "local/ path": re.compile(rb"(?<![A-Za-z0-9_])local/(?:skeletons|survey|explore)"),
    "Discord bot token": re.compile(rb"[MNO][A-Za-z\d_-]{23,27}\.[A-Za-z\d_-]{6}\.[A-Za-z\d_-]{27,40}"),
}
# Emails that are part of the official documents (placeholders in examples) are allowed, and so is
# Voyage's public support address, which the official patch notes (stored verbatim) print.
EMAIL_OK = re.compile(rb"@(?:example\.(?:com|org|net)|anthropic\.com)\b|^support@voyage\.io$")


def secrets():
    out = []
    files = [os.environ.get("VOYAGE_KEY_FILE", "")] + os.environ.get("WIKI_SECRET_FILES", "").split(";")
    for f in files:
        if f and Path(f).exists():
            v = Path(f).read_text(encoding="utf-8").strip()
            if len(v) >= 8:
                out.append(("API key", v.encode()))
    token = ROOT / "local" / "discord_bot_token"
    if token.exists() and len(token.read_text(encoding="utf-8").strip()) >= 8:
        out.append(("Discord bot token", token.read_text(encoding="utf-8").strip().encode()))
    mirror = ROOT / "local" / "changelog_channels.json"  # the private mirror server's channel ids
    if mirror.exists():
        for channel in json.loads(mirror.read_text(encoding="utf-8")).get("channels", []):
            if len(str(channel.get("id", ""))) >= 15:
                out.append(("private channel id", str(channel["id"]).encode()))
    terms = ROOT / "local" / "private_terms.txt"  # one private name per line (repository names and the like)
    if terms.exists():
        for line in terms.read_text(encoding="utf-8").splitlines():
            if line.strip():
                out.append(("private name", line.strip().encode()))
    for name in ("skeletons.json", "survey_worlds.json"):
        p = ROOT / "local" / name
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            vals = d.values() if isinstance(d, dict) else d
            for v in vals:
                for x in (v if isinstance(v, list) else [v]):
                    if isinstance(x, str) and len(x) >= 8:
                        out.append(("private world id", x.encode()))
    return out


def main():
    names = subprocess.run(["git", "diff", "--cached", "--name-only", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    staged = [n for n in names.decode("utf-8").split("\0") if n]
    found = []
    known = secrets()
    for n in staged:
        if not n.startswith(ALLOWED) and not os.environ.get("WIKI_SCAN_ALL"):
            found.append((n, "path outside the allowlist"))
            continue
        r = subprocess.run(["git", "show", ":" + n], cwd=ROOT, capture_output=True)
        if r.returncode:
            continue  # deleted file
        body = r.stdout
        for kind, value in known:
            if value in body:
                found.append((n, kind))
        for kind, rx in PATTERNS.items():
            for m in rx.finditer(body):
                if kind == "email address" and EMAIL_OK.search(m.group(0)):
                    continue
                found.append((n, kind))
                break
    for n, kind in sorted(set(found)):
        print("BLOCKED:", n, "-", kind)
    print("scanned", len(staged), "staged files,", len(found), "findings")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
