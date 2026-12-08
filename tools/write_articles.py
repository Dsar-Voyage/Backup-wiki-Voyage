"""Turn fact packs (work/packs/<slug>.md) into wiki articles (content/<section>/<slug>.md) with Gemini Argon (agy CLI).

The pack is the ONLY source: the writer may reword and organise, never add facts. Front matter (title, section,
branches, verified, evidence) is copied from the pack, so evidence always matches what was tested.

Usage: python -X utf8 tools/write_articles.py [slug ...]     (default: every pack without an article)
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKS = ROOT / "work" / "packs"
AGY = os.path.expandvars(r"%LOCALAPPDATA%\agy\bin\agy.exe")
MODEL = "gemini-pro-orchestrator-argon"

PROMPT = """You are writing one article for a community reference wiki for creators who build worlds in Voyage
(Latitude's AI role-play game). Readers are world creators, often building with AI agents.

Read the file pack.md in the current folder. Its FACTS list is your ONLY source.

Write the article "{title}".

Rules:
- Use ONLY the facts in pack.md. Do not add facts, numbers, field names, error messages or advice that are not there.
  Keep every number, field name, code value and error message exactly as written. If something is uncertain in the
  pack (for example "reported", "about"), keep that uncertainty.
- Practical and clear: short lead paragraph (what this is and why it matters), then ## sections. Use bullet lists,
  a small table or a short code block where they help. Include one callout as a blockquote starting with
  "> **Warning**" or "> **Tip**".
- Plain American English, short sentences, no hype, no emoji. Address the reader as "you".
- Do not mention any specific world, creator, tester, AI model or tool used to test.
- Length: 350 to 650 words.

Output ONLY the article body in Markdown (no front matter, no H1 title, nothing before or after it). Start with the
lead paragraph. End with a "## Summary" section of 3 to 5 bullets.
"""


def parse_pack(text):
    head, _, facts = text.partition("FACTS:")
    meta, evidence, key = {}, [], None
    for line in head.splitlines():
        if line.startswith("- ") and key == "evidence":
            evidence.append(line[2:].strip().strip('"'))
        elif ":" in line:
            key, val = [x.strip() for x in line.split(":", 1)]
            if val:
                meta[key] = val
    meta["evidence"] = evidence
    return meta, facts.strip()


def run(slug):
    pack = PACKS / (slug + ".md")
    meta, facts = parse_pack(pack.read_text(encoding="utf-8"))
    job = ROOT / "work" / "gemini" / slug
    shutil.rmtree(job, ignore_errors=True)
    job.mkdir(parents=True)
    shutil.copy(pack, job / "pack.md")
    prompt = PROMPT.format(title=meta["title"])
    for attempt in range(3):
        p = subprocess.run([AGY, "-p", prompt, "--model", MODEL, "--output-format", "json"], cwd=str(job),
                           capture_output=True, text=True, encoding="utf-8", timeout=900)
        try:
            body = json.loads(p.stdout)["response"].strip()
        except Exception:
            body = ""
        body = re.sub(r"^```(?:markdown)?\s*|\s*```$", "", body).strip()
        words = len(body.split())
        if 250 <= words <= 900 and "## " in body:
            break
        print(slug, "retry: words", words, (p.stderr or "")[-200:])
    else:
        print(slug, "FAILED")
        return False
    fm = ["---", "title: " + json.dumps(meta["title"]), "section: " + meta["section"],
          "branches: " + meta["branches"], "verified: " + meta["verified"], "evidence:"]
    fm += ["  - " + json.dumps(e) for e in meta["evidence"]]
    lead = body.split("\n\n")[0].replace("\n", " ").strip()
    first = re.split(r"(?<=[.!?])\s", lead)[0]
    fm += ["summary: " + json.dumps(first if len(first) <= 220 else first[:217].rsplit(" ", 1)[0] + "..."), "---", ""]
    out = ROOT / "content" / meta["section"] / (slug + ".md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(fm) + body + "\n", encoding="utf-8")
    (job / "facts.md").write_text(facts, encoding="utf-8")
    print(slug, "ok", words, "words ->", out.relative_to(ROOT))
    return True


def main():
    slugs = sys.argv[1:] or [p.stem for p in sorted(PACKS.glob("*.md"))
                             if not list((ROOT / "content").glob("*/%s.md" % p.stem))]
    ok = sum(run(s) for s in slugs)
    print("done", ok, "of", len(slugs))


if __name__ == "__main__":
    main()
