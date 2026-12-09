"""Export the private Voyage feature library as public-safe reference notes (data/reference/<kind>/<slug>.md).

Reads the library folder named by the VOYAGE_LIBRARY environment variable, or the path in the git-ignored file
local/voyage_library_path.txt. When neither exists the export is skipped and data/reference is left as it is.

Each exported doc is scrubbed: private world and save ids, upload folder ids, local file paths, emails, test-world,
account and tester names, private notes files and the names of private world projects are removed or replaced, and
outfit-swap techniques are dropped. Evidence lines are rewritten to the public form used by content/ articles.

Publishing rule: a doc is exported only when it is tested in play, or its name appears in the official sources
(OpenAPI, agent guide or the official blank world) or in a Voyage patch note. Anything else is held back and listed
in the private folder (held_items.txt), never in the public repository.

Stdlib only (Python 3.9). No network calls.
"""
import json
import os
import re
import shutil
import sys
from datetime import date
from pathlib import Path

from wiki_common import ROOT, BRANCHES, read_json, template_rule
from wiki_markdown import front_matter, scalar

KINDS = ('components', 'settings', 'conditions', 'effects')
KIND_OF = {'components': 'component', 'settings': 'setting', 'conditions': 'condition', 'effects': 'effect'}
OUT = ROOT / 'data' / 'reference'
PRIVATE = ROOT / 'local'
SITE = 'https://dsar-voyage.github.io/Backup-wiki-Voyage/'
MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')

# Names of private world projects, test worlds and helpers. More come from local/private_terms.txt.
TEST_WORLD_NAMES = ('the Wiki Test Lab world', 'the wiki test lab world', 'Wiki Test Lab world', 'wiki test lab world', 'Wiki Test Lab', 'wiki test lab', 'test lab world', 'test lab')
PRIVATE_NAMES = ('Marvel-DC', 'Marvel DC', 'MarvelDC', 'MDC', 'MHA', 'Nexara',
                 'Astravael', 'Frieren', 'Food Wars', 'FoodWars', 'Hellaverse', 'Overlord', 'Isekai', 'Cyberpunk', 'Invincible',
                 'KonoSuba', 'Tensei', 'Korrvane', 'Bomivex', 'Nina', 'Seris', 'Zephyra')
DROP_LINE = re.compile(r'outfit|wardrobe|portrait[- ]swap technique', re.I)


def doc_meta(text):
    """Front matter of a library doc (simple key: value lines) and the body after it."""
    lines = text.lstrip('﻿').split('\n')
    if not lines or lines[0].strip() != '---':
        return {}, text
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
    if end is None:
        return {}, text
    meta = {}
    for line in lines[1:end]:
        m = re.match(r'^([\w-]+):\s*(.*)$', line)
        if m:
            meta[m[1]] = scalar(m[2]) if m[2].strip() else ''
    return meta, '\n'.join(lines[end + 1:])


def library_path():
    env = os.environ.get('VOYAGE_LIBRARY')
    if env:
        return Path(env)
    pointer = PRIVATE / 'voyage_library_path.txt'
    if pointer.exists():
        text = pointer.read_text(encoding='utf-8').strip()
        if text:
            return Path(text)
    return None


def private_terms():
    """Private names from the git-ignored lists (private_terms.txt, the world lists the scanner also reads)."""
    terms = []
    path = PRIVATE / 'private_terms.txt'
    if path.exists():
        terms += [x.strip() for x in path.read_text(encoding='utf-8').splitlines() if x.strip()]
    for name in ('skeletons.json', 'survey_worlds.json'):
        p = PRIVATE / name
        if p.exists():
            d = json.loads(p.read_text(encoding='utf-8'))
            for v in (d.values() if isinstance(d, dict) else d):
                for x in (v if isinstance(v, list) else [v]):
                    if isinstance(x, str) and len(x) >= 8:
                        terms.append(x)
    return terms


def human_date(text):
    """2026-12-09 -> Dec 9, 2026 (other text unchanged)."""
    return re.sub(r'\b(20\d\d)-(\d\d)-(\d\d)\b', lambda m: '%s %d, %s' % (MONTHS[int(m[2]) - 1], int(m[3]), m[1]), text)


def article_titles():
    titles = {}
    for path in (ROOT / 'content').rglob('*.md'):
        meta, _ = front_matter(path.read_text(encoding='utf-8-sig'))
        titles[path.parent.name + '/' + path.stem] = meta.get('title', path.stem)
        titles[path.stem] = meta.get('title', path.stem)
    return titles


def scrub(text, terms=(), titles=None):
    """Remove private details from one doc's text. Safe to run twice."""
    titles = titles or {}
    out = []
    for line in text.split('\n'):
        if DROP_LINE.search(line):
            continue  # outfit-swap technique: not published
        out.append(line)
    text = '\n'.join(out)
    for term in sorted(set(terms), key=len, reverse=True):
        text = text.replace(term, 'a private world')
    # emails
    text = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+', '[address removed]', text)
    # local paths, with or without backticks
    text = re.sub(r'`[A-Za-z]:[/\\][^`]*`', 'a private file', text)
    text = re.sub(r'(?<![\w/])[A-Za-z]:[/\\][^\s`)\]"\',;]*', 'a private file', text)
    # private notes files and the private suite
    text = re.sub(r'`?(?:voyage/)?(?:(?:RUNTIME_FIELD_NOTES|SYSTEM_PATTERNS)(?:\.md)?|[A-Z][A-Z_]{3,}\.md)`?(?:\s*(?:\([^)]*\)|"[^"]*"|section|“[^”]*”))?',
                  'field notes', text)
    text = re.sub(r'\bSuite patterns?:', 'Earlier pattern:', text)
    text = re.sub(r"\b[Tt]he suite's\b", "the field notes'", text)
    text = re.sub(r"\bsuite's\b", "the field notes'", text)
    text = re.sub(r'\bSuite\b', 'Field notes', text)
    text = re.sub(r'\bsuite\b', 'field notes', text)
    for _ in range(3):
        text = re.sub(r'\b([Ff]ield notes)(?:[\s,:]+(?:notes|field notes)\b)+', r'\1', text)
    text = re.sub(r'\b(?:guidance|notes?) from a private world\b', 'guidance', text)
    # the author's name, test worlds, then private world projects (optionally followed by a release number)
    text = re.sub(r'\s*\bfrom Dsar\b', '', text)
    text = re.sub(r"\bDsar(?:'s)?\b", 'the wiki author', text)
    for name in TEST_WORLD_NAMES:
        text = text.replace(name, 'a private test world')
    text = re.sub(r'\b(?:the|a) a private test world\b', 'a private test world', text)
    for name in sorted(PRIVATE_NAMES, key=len, reverse=True):
        text = re.sub(r'(?<![\w-])' + re.escape(name) + r"(?:'s)?(?:\s+\d+(?:\.\d+)+)?(?![\w-])", 'large-world', text)
    text = re.sub(r'\blarge-world(?:\s+large-world)+', 'large-world', text)
    text = re.sub(r'\b(a|the) large-world (world|test world)\b', r'\1 large \2', text)
    text = re.sub(r'\blarge-world (world|test world|alt world)\b', r'a large \1', text)
    text = re.sub(r'\(large-world\)', '', text)
    # accounts, testers and runs
    text = re.sub(r'\b(?:(?:the|a|an|our|his)\s+)?(?:TEST|test|main|business|personal|unlimited) account\b', 'a test account', text)
    text = re.sub(r'\breport_[A-Z0-9]+\b(?:\.txt)?', 'a tester report', text)
    text = re.sub(r'\b[Tt]ester (?:[A-Z]|\d+)\b', 'a tester', text)
    text = re.sub(r'\brun(?: id)? [0-9a-f]{6,}\b', 'a test run', text)
    # ids: saves, upload folders, world short ids (12 characters with upper, lower and a digit)
    text = re.sub(r'\bsave(?:\s+id)?\s*#?\d{5,}\b', 'a save', text, flags=re.I)
    text = re.sub(r'(user_content|uploads)/(?![<{.])[A-Za-z0-9_-]{6,}/', r'\1/<uid>/', text)
    text = re.sub(r'(?<![\w-])(?=[A-Za-z0-9_-]{12}(?![\w-]))(?=[A-Za-z0-9_-]*\d)(?=[A-Za-z0-9_-]*[A-Z])(?=[A-Za-z0-9_-]*[a-z])[A-Za-z0-9_-]{12}(?![\w-])',
                  'a private world', text)
    text = re.sub(r'\b(a private (?:test )?world)(?:,?\s+\(?a private world\)?)+', r'\1', text)
    # evidence wording, as in content/ articles
    text = re.sub(r'\bprivate prod test world\b', 'private production test world', text)
    text = re.sub(r'\bprod test world\b', 'production test world', text)
    text = re.sub(r'\bthe alpha test world\b', 'a private alpha test world', text)
    text = re.sub(r'^(\s*-\s*)Live:\s*', r'\1Live play: ', text, flags=re.M)

    def wiki_ref(m):
        key = m[1] + '/' + m[2]
        return 'the “' + titles.get(key, titles.get(m[2], m[2])) + '” article'
    text = re.sub(r'\bwiki `(guides|engine|reference)/([a-z0-9-]+)\.md`', wiki_ref, text)
    text = re.sub(r'`(guides|engine|reference)/([a-z0-9-]+)\.md`', wiki_ref, text)
    return text


KIND_WORD = {'components': 'record', 'settings': 'setting', 'conditions': 'condition', 'effects': 'effect'}
FOLDER_LINKS = {'conditions': ('trigger condition list', 'conditions.html'), 'effects': ('trigger effect list', 'effects.html'),
                'components': ('record pages', None), 'settings': ('world settings', None)}
# Public corrections, applied at export after the scrubber: wording the library uses for itself, and statements the
# validator probes contradict (the server does not add Template for you: tools/probe_template.py).
CORRECTIONS = (
    (r"\b[Tt]his library's\b", "this wiki's"), (r"\b[Tt]he library's\b", "the wiki's"), (r'\b[Tt]his library\b', 'this wiki'),
    (r'\ban empty marker the server adds to world definitions\b', 'an empty marker on world definitions'),
    (r'\(server adds `Template`\)', '(they carry `Template`)'),
    (r'\bthe server adds `?Template`?\b', 'world definitions carry `Template`'),
    # Review 2026-12-09 (#29): the premade pitfall carries the same caveat as the Character creation article.
    (r'(Save traits, read back ids, then add the premade\.)(?! The official)',
     r'\1 The official guide says keys that are already valid 8-character ids are kept; we have not tested whether that avoids this case.'),
)


def label_words(folder, slug_, titles, names):
    """Plain words for a link whose label is a raw library path such as ../effects/party-region.md."""
    if folder == 'systems':
        return titles.get(slug_, slug_.replace('-', ' '))
    name = names.get((folder, slug_), slug_)
    return '`' + name + '` ' + KIND_WORD.get(folder, '') if folder in KIND_WORD else name


def correct(text, folder=None, titles=None, names=None):
    """Public corrections for one exported doc. Safe to run twice."""
    titles, names = titles or {}, names or {}
    for pattern, repl in CORRECTIONS:
        text = re.sub(pattern, repl, text)

    def folder_link(m):  # [../conditions/](../conditions/) -> the wiki's list page, or plain words
        words, page = FOLDER_LINKS.get(m[1], (m[1], None))
        return '[' + words + '](' + SITE + page + ')' if page else words
    text = re.sub(r'\[[^\]]*\]\(\.\./(conditions|effects|components|settings)/\)', folder_link, text)
    text = re.sub(r'((?:conditions|effects)\.html\)) folders\b', r'\1', text)

    def raw_label(m):  # a link label that is a library path: the target's name in plain words
        label, target = m[1], m[2]
        lm = re.fullmatch(r'(?:\.\./)?(?:(systems|components|settings|conditions|effects)/)?([a-z0-9-]+)\.md', label.strip())
        tm = re.search(r'(?:\.\./(components|settings|conditions|effects)/)?([a-z0-9-]+)\.md(?:#.*)?$', target)
        if not lm and tm and label.strip() == tm[2]:  # a label that is just the target's file name
            lm = tm
        if not lm:
            return m[0]
        words = label_words(lm[1] or folder or '', lm[2], titles, names)
        return '[' + words + '](' + target + ')'
    text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', raw_label, text)
    # a bare library path left in prose (an unexported target already lost its link)
    text = re.sub(r'(?<![\w(/])(?:\.\./)?(systems|components|settings|conditions|effects)/([a-z0-9-]+)\.md\b',
                  lambda m: label_words(m[1], m[2], titles, names), text)
    return text


def template_note(body):
    """The Template note states the one Template rule (from the validator probe) right after its first paragraph."""
    rule = template_rule('prod', 'md')
    if rule in body:
        return body
    return re.sub(r'(## What it is\n\n[^\n]+(?:\n[^\n#]+)*)', lambda m: m[1] + '\n\n' + rule, body, count=1)


def to_test_plan(text):
    """Drop internal to-do sentences ("To test on ...: ...") from Not-tested notes."""
    return re.sub(r'(?<=[.!?])\s+To (?:test|learn|check)[^.]*?(?:\.(?=\s|$)|$)', '', text)


def sections(body):
    parts, current = {}, None
    order = []
    for line in body.split('\n'):
        m = re.match(r'^##\s+(.+?)\s*$', line)
        if m:
            current = m[1].strip()
            order.append(current)
            parts[current] = []
        elif current:
            parts[current].append(line)
    return order, {k: '\n'.join(v).strip() for k, v in parts.items()}


def official_text():
    out = {}
    for b in BRANCHES:
        src = ROOT / 'sources' / b
        text = ''
        for name in ('openapi.json', 'agent-guide.md'):
            if (src / name).exists():
                text += (src / name).read_text(encoding='utf-8-sig')
        world = ROOT / 'skeleton' / b / 'world.json'
        out[b] = (text, world.read_text(encoding='utf-8-sig') if world.exists() else '')
    return out


def changelog_text():
    text = []
    for b in BRANCHES:
        p = ROOT / 'data' / 'changelog' / (b + '.json')
        if p.exists():
            text += [e.get('title', '') + '\n' + e.get('body', '') for e in read_json(p).get('entries', [])]
    return '\n'.join(text)


def gate(kind, title, raw, official, notes):
    """Why this doc may be published: tested, official, patch note. Empty = hold it back."""
    meta, body = doc_meta(raw)
    reasons = []
    tested = str(meta.get('tested') or 'none').strip()
    if tested and tested.lower() != 'none':
        reasons.append('tested')
    word = re.compile(r'(?<![\w-])' + re.escape(title) + r'(?![\w-])')
    for b, (text, world) in official.items():
        if word.search(text) or (kind == 'settings' and '"' + title + '"' in world):
            reasons.append('official')
            break
    evidence = sections(body)[1].get('Evidence', '')
    if word.search(notes) or re.search(r'^\s*-\s*Patch[- ]notes?\b', evidence, re.M | re.I):
        reasons.append('patch-note')
    return reasons


def export(library, verbose=True):
    official, notes, terms, titles = official_text(), changelog_text(), private_terms(), article_titles()
    docs, held = [], []
    for kind in KINDS:
        for path in sorted((library / kind).glob('*.md')):
            raw = path.read_text(encoding='utf-8-sig')
            meta, _ = doc_meta(raw)
            title = str(meta.get('title') or path.stem)
            reasons = gate(kind, title, raw, official, notes)
            entry = {'kind': KIND_OF[kind], 'folder': kind, 'slug': path.stem, 'title': title, 'branches': meta.get('branches') or [],
                     'status': meta.get('status'), 'tested': meta.get('tested'), 'updated': str(meta.get('updated') or ''), 'published_because': reasons}
            (docs if reasons else held).append((entry, raw))
    exported = {(e['folder'], e['slug']) for e, _ in docs}
    names = {(e['folder'], e['slug']): e['title'] for e, _ in docs + held}
    content_slugs = {p.stem for p in (ROOT / 'content').rglob('*.md')}

    def relink(text, folder):
        def one(m):
            label, target, anchor = m[1], m[2], m[3] or ''
            parts = target.split('/')
            if parts[0] == '..' and len(parts) == 3:
                tfolder, tslug = parts[1], parts[2][:-3]
            elif len(parts) == 1:
                tfolder, tslug = folder, parts[0][:-3]
            else:
                return label
            if tfolder == 'systems':
                words = label_words('systems', tslug, titles, names) if re.search(r'\.md$', label.strip()) else label
                return '[' + words + '](' + SITE + 'articles/' + tslug + '.html)' if tslug in content_slugs else words
            if (tfolder, tslug) in exported:
                return '[' + label + '](' + ('../' + tfolder + '/' if tfolder != folder else '') + tslug + '.md' + anchor + ')'
            return label_words(tfolder, tslug, titles, names) if re.search(r'\.md$', label.strip()) or label.strip() == tslug else label
        return re.sub(r'\[([^\]]+)\]\(([^)\s]+?\.md)(#[^)]*)?\)', one, text)

    if OUT.exists():
        shutil.rmtree(OUT)
    index = []
    for entry, raw in docs:
        meta, body = doc_meta(raw)
        body = to_test_plan(correct(relink(scrub(body, terms, titles), entry['folder']), entry['folder'], titles, names))
        if entry['folder'] == 'components' and entry['title'] == 'Template':
            body = template_note(body)
        order, parts = sections(body)
        if 'Evidence' in parts:  # public evidence lines read like the articles' evidence
            ev = '\n'.join(human_date(x) if x.lstrip().startswith('-') else x for x in parts['Evidence'].split('\n'))
            body = body.replace(parts['Evidence'], ev)
        head = ['---', 'id: ' + str(meta.get('id', entry['kind'] + '/' + entry['title'])), 'kind: ' + entry['kind'],
                'title: "' + entry['title'] + '"', 'branches: [' + ', '.join(entry['branches']) + ']', 'status: ' + str(entry['status']),
                'tested: ' + scrub(str(entry['tested']), terms, titles), 'updated: ' + entry['updated'],
                'published_because: [' + ', '.join(entry['published_because']) + ']']
        if meta.get('wiki'):
            head.append('wiki: ' + str(meta['wiki']))
        text = '\n'.join(head) + '\n---\n' + body.strip() + '\n'
        dest = OUT / entry['folder'] / (entry['slug'] + '.md')
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding='utf-8')
        entry['tested'] = scrub(str(entry['tested']), terms, titles)
        index.append(entry)
    (OUT / 'index.json').write_text(json.dumps({
        'about': 'Public-safe copies of the community feature notes. Each doc is published because it was tested in play, or its '
                 'name appears in the official sources or a Voyage patch note (published_because). Generated by tools/export_library.py.',
        'exported': str(date.today()), 'docs': index}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    hold_dir = PRIVATE / 'explore'
    hold_dir.mkdir(parents=True, exist_ok=True)
    (hold_dir / 'held_items.txt').write_text(
        'Library docs held back from the public export (' + str(date.today()) + '): untested, and not in the official sources or a patch note.\n' +
        ''.join('%s/%s  %s  branches=%s  status=%s\n' % (e['folder'], e['slug'], e['title'], ','.join(e['branches']), e['status']) for e, _ in held),
        encoding='utf-8')
    if verbose:
        print('Exported %d library docs to data/reference; held back %d (listed in the private folder).' % (len(index), len(held)))
    return index, [e for e, _ in held]


def main():
    library = library_path()
    if not library or not library.is_dir():
        print('Library not found (set VOYAGE_LIBRARY); export skipped, data/reference unchanged.')
        return 0
    export(library)
    return 0


if __name__ == '__main__':
    sys.exit(main())
