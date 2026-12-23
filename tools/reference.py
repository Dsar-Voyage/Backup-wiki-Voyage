"""Per-item reference pages, the evidence ledger, freshness and the one-file bible.

Inputs (all public, all checked in):
  data/reference/<kind>/<slug>.md   community feature notes exported by tools/export_library.py (scrubbed, gated)
  sources/<branch>/examples/conditions.json, effects.json   validator probes of every trigger type
  data/history.json                 dated changes of the official sources (blank-world document versions)
  data/limits/<branch>.json         optional: probed limits (schema {"branch","probed","limits":[...]})

Every behavior line on a reference page is a claim with an evidence kind. The kind is read from the line's own words
(and the paragraph that introduces a list), never assumed: a line with no evidence words is labeled "Not yet tested".
"""
import json
import re
from datetime import date
from urllib.parse import urlsplit

from wiki_common import ROOT, BRANCHES, moved_fields, read_json, slug, version_summary, uses_split_places
from wiki_markdown import Markdown, code_block, esc
from export_library import doc_meta, sections

REF = ROOT / 'data' / 'reference'
FOLDER_KIND = {'components': 'component', 'settings': 'setting', 'conditions': 'condition', 'effects': 'effect'}
MONTHS = {m: i + 1 for i, m in enumerate(('jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'))}

# Evidence kinds, strongest first: label, badge class (DESIGN.md tinted pills), bible tag, what it means.
EVIDENCE = {
    'tested': ('Tested in play', 'verified', 'tested',
               'Seen in singleplayer live play on a private test world. The badge names the branch, the engine version and the date.'),
    'validator': ('Validator', 'verified', 'validator',
                  'The official validator (POST /validate) answered this, at the draft or publish stage. Probes are rerun on every refresh.'),
    'official': ('Official docs', '', 'official',
                 'Stated in Voyage’s own Creator API description (OpenAPI), agent guide or official blank world.'),
    'patch': ('Patch note — not yet tested', 'warn', 'patch note, untested',
              'Announced in a Voyage patch note, stored verbatim in this wiki’s changelog. Not yet seen in play by us.'),
    'survey': ('Field survey', '', 'survey',
               'Seen in real worlds read through the Creator API. Shows what creators use, not what the engine requires.'),
    'untested': ('Not yet tested', 'warn', 'not yet tested',
                 'No evidence yet. Stated as an open question or as the expected behavior; treat it as unconfirmed.'),
}
ORDER = list(EVIDENCE)
# Shown as the tooltip of every Retest due pill and explained on evidence.html#retest-due.
RETEST_TITLE = 'Tested on an older engine or document version. We still believe it holds; a retest is scheduled.'


def iso(y, m, d=None):
    return '%04d-%02d' % (int(y), int(m)) + ('-%02d' % int(d) if d else '')


def dates_in(text):
    """Every date in a line, as ISO strings (YYYY-MM-DD, or YYYY-MM when no day is given)."""
    found = [iso(y, m, d) for y, m, d in re.findall(r'\b(20\d\d)-(\d\d)-(\d\d)\b', text)]
    found += [iso(y, m) for y, m in re.findall(r'\b(20\d\d)-(\d\d)\b(?!-\d)', text)]
    for mon, d1, d2, y in re.findall(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?\s+(\d{1,2})(?:\s*[-–]\s*(\d{1,2}))?,?\s+(20\d\d)', text):
        found.append(iso(y, MONTHS[mon[:3].lower()], d2 or d1))
    for mon, y in re.findall(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?\s+(20\d\d)\b', text):
        found.append(iso(y, MONTHS[mon[:3].lower()]))
    for mon, y in re.findall(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*\s+(20\d\d)\b', text):
        found.append(iso(y, MONTHS[mon[:3].lower()]))
    return found


def engine_in(text):
    """The newest engine version a line names ('v38'), or None."""
    found = [int(x) for x in re.findall(r'\b(?:engine\s+|document\s+)?[vV](3\d)(?:\.\d+)?\b', text)]
    return 'v%d' % max(found) if found else None


BRANCH_WORD = r'(production|prod|beta|alpha)'
NOT_BRANCH = r'(?:(?!\b(?:production|prod|beta|alpha)\b)[^.;\n])'


def _branch(word):
    return 'prod' if word in ('production', 'prod') else word


def branch_in(text):
    """The one branch a line names, or None when it names none or several (a line naming prod and alpha does not say where a test ran)."""
    found = {_branch(w) for w in re.findall(r'\b' + BRANCH_WORD + r'\b', text.lower())}
    return found.pop() if len(found) == 1 else None


def test_context(text, page_branch=None):
    """(branch, engine) of the test a line describes, read from the line's own words.

    Branch and version written together ('alpha v39', 'production test world (engine v38)', 'v38, prod') win; with several
    pairs, the page's own branch is preferred. Otherwise a branch next to a test word ('live play on alpha', 'beta test world'),
    or the single branch the line names. The engine is the one version the line names, or None when it names several.
    A range ('prod v37-v38') counts as its newest version."""
    low = re.sub(r'\bv(3\d)\s*[-–]\s*v?(3\d)\b', r'v\2', text.lower())
    pairs = [(_branch(m[1]), 'v' + m[2]) for m in re.finditer(r'\b' + BRANCH_WORD + r'\b' + NOT_BRANCH + r'{0,40}?\b(?:engine\s+|document\s+)?v(3\d)\b', low)]
    pairs += [(_branch(m[2]), 'v' + m[1]) for m in re.finditer(r'\bv(3\d)\b[\s,]{1,3}' + BRANCH_WORD + r'\b', low)]
    if pairs:
        return next((p for p in pairs if p[0] == page_branch), pairs[0])
    m = (re.search(r'\b(?:live play|live[- ]test(?:ed|s)?|tested|playtests?|test world|runs?)\b(?:\s+(?:on|in|through))?(?:\s+(?:a|the|one|two))?(?:\s+private)?\s+' + BRANCH_WORD + r'\b', low)
         or re.search(r'\b' + BRANCH_WORD + r'\s+(?:test world|live play|live test|playtest|test)\b', low))
    branch = _branch(m[1]) if m else branch_in(text)
    versions = {int(x) for x in re.findall(r'\b(?:engine\s+|document\s+)?v(3\d)(?:\.\d+)?\b', low)}
    return branch, ('v%d' % versions.pop() if len(versions) == 1 else None)


def doc_tests(doc):
    """The item's recorded tests from its front matter ("2026-12-09 prod v38; 2026-12-09 alpha v39 (rev 3)"): [{date, branch, engine}]."""
    out = []
    for part in str((doc or {}).get('tested') or '').split(';'):
        if not part.strip() or part.strip().lower() == 'none':
            continue
        ds = dates_in(part)
        branch, engine = test_context(part)
        out.append({'date': max(ds) if ds else None, 'branch': branch, 'engine': engine})
    return out


# Validator code names (the part after the last dot), filled from the messages page's notes by Reference.__init__.
VALIDATOR_CODES = set()


def classify(text, inherit=None):
    """The evidence kind of one claim line, or the inherited kind when the line names none."""
    full = text.lower()
    low = re.sub(r'`[^`]*`', ' ', full)  # words inside code spans are names, not evidence words
    head = low.lstrip(' -*')[:60]
    if re.match(r'(?:\*\*)?(not tested|untested|still needs|not yet tested|needs a live test|open question|not run|not seen in play|test next)', head):
        return 'untested'
    # an evidence line usually names its source first
    for kind, pattern in (('tested', r'(live play|live test|live:|tested|round \d|testers?\b|playtests? (?:on|of)|\d+ of \d+|earlier live|large-world|large test worlds?|field notes)'),
                          ('validator', r'(validator|post /validate|probes?\b|validated|starter worlds?\b|empty-record probe|three example triggers)'),
                          ('patch', r'(patch notes?|voyage patch notes|voyage release|release notes?)'),
                          ('official', r'(official|latitude\S* (?:agent )?guide|openapi|api description|agent guide|the creator api description)'),
                          ('survey', r'(field survey|survey)')):
        if re.match(r'(?:\*\*)?' + pattern, head):
            return kind
    if re.search(r'\blive play\b|\blive test|\btested\b|\bround \d|\bin play\b|\btesters?\b|\bplaytest|\bgames?\b.*\b(?:showed|saw|kept|stayed)|'
                 r'\b\d+ of \d+ (?:runs|games|turns|tests)\b|\bruns?,|\bseen in (?:a|one|the) (?:game|save|world)', low) and not re.match(r'(?:\*\*)?(?:not|never) ', head):
        return 'tested'
    if re.search(r'\bpatch notes?\b|\bannounced\b|\brelease notes?\b', low):
        return 'patch'
    if re.search(r'\bfield notes\b', low):  # an earlier live test, named as such: it outranks the rule words in the same paragraph
        return 'tested'
    codes = {c.split('.')[-1] for c in re.findall(r'`([a-z0-9.-]+)`', full)}
    if re.search(r'validat|\bprobe|\berror\b|\bwarning\b|game-state\.|gameplay-music\.|expecting|\bdraft stage|\bpublish stage|\bfails?\b|\brejects?\b|\b(?:is|are|as) unknown\b|\bunknown[- ](?:field|type|effect|condition|key)|\bdiagnostic|\bstarter worlds?\b', full) \
            or codes & VALIDATOR_CODES:
        return 'validator'
    if re.search(r'\blogs?\b', low):
        return 'tested'
    if re.search(r'\bsurvey', low):
        return 'survey'
    if re.search(r'\bofficial\b|agent guide|\bopenapi\b|api description|blank[- ]world|\bthe guide\b', low):
        return 'official'
    return inherit


def section_default(doc, section, default=None):
    """The behavior and pitfall sections of a tested note come from its live tests (the notes' own standard);
    an unmarked line there inherits the note's last test. Elsewhere an unmarked line has no evidence of its own."""
    if default:
        return default
    tested = str((doc or {}).get('tested') or 'none').strip().lower()
    if section in ('How it works in play', 'Pitfalls') and tested and tested != 'none':
        return 'tested'
    return None


def fmt_limit(value):
    """A limit value: numbers with thousands separators, text (such as "no limit found up to ...") as it is."""
    if value is None or value == '':
        return '—'
    return format(value, ',') if isinstance(value, int) and not isinstance(value, bool) else str(value)


def code_spans(text):
    """Escape a short note and show its `code` spans as code."""
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', esc(text))


def plain(md):
    text = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', md)
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    return re.sub(r'\s+', ' ', text).strip()


def blocks(md):
    """Split Markdown into ('para'|'item'|'code'|'table'|'heading', text) blocks; list items stay whole."""
    lines, out, i = md.split('\n'), [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        fence = re.match(r'^\s*(`{3,}|~{3,})', line)
        if fence:
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(fence[1]):
                j += 1
            out.append(('code', '\n'.join(lines[i:j + 1])))
            i = j + 1
            continue
        if line.lstrip().startswith('|'):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith('|'):
                j += 1
            out.append(('table', '\n'.join(lines[i:j])))
            i = j
            continue
        if re.match(r'^#{1,6}\s', line):
            out.append(('heading', line))
            i += 1
            continue
        if re.match(r'^([-*+]|\d+[.)])\s+', line):
            j = i + 1
            while j < len(lines) and lines[j].strip() and not re.match(r'^([-*+]|\d+[.)])\s+', lines[j]) and \
                    (lines[j].startswith((' ', '\t')) or not re.match(r'^\s*(`{3,}|\||#)', lines[j])):
                j += 1
            # an indented sub-list belongs to its item
            while j < len(lines) and lines[j].startswith(('  ', '\t')) and lines[j].strip():
                j += 1
            out.append(('item', '\n'.join(lines[i:j])))
            i = j
            continue
        j = i + 1
        while j < len(lines) and lines[j].strip() and not re.match(r'^\s*(`{3,}|\||#{1,6}\s|[-*+]\s|\d+[.)]\s)', lines[j]):
            j += 1
        out.append(('para', '\n'.join(lines[i:j])))
        i = j
    return out


class Reference:
    def __init__(self, site, helpers):
        self.site, self.H = site, helpers
        self.docs, self.by = {}, {}
        index = REF / 'index.json'
        if index.exists():
            for entry in read_json(index).get('docs', []):
                path = REF / entry['folder'] / (entry['slug'] + '.md')
                if not path.exists():
                    continue
                meta, body = doc_meta(path.read_text(encoding='utf-8'))
                order, parts = sections(body)
                doc = dict(entry, meta=meta, parts=parts, order=order, source='data/reference/' + entry['folder'] + '/' + entry['slug'] + '.md')
                self.docs[(entry['folder'], entry['slug'])] = doc
                self.by[(entry['folder'], entry['title'])] = doc
        self.claims = []
        self.current = {b: version_summary(site.branches[b])['document'] for b in BRANCHES}
        self.doc_changes = {b: [] for b in BRANCHES}
        self.tracked_since = {b: None for b in BRANCHES}  # first dated snapshot of each branch's own sources in data/history.json
        history = ROOT / 'data' / 'history.json'
        if history.exists():
            for event in read_json(history).get('events', []):
                scope = event.get('scope')
                if scope in self.doc_changes:
                    if not self.tracked_since[scope] or event['date'] < self.tracked_since[scope]:
                        self.tracked_since[scope] = event['date']
                    if any(c.get('area') == 'Blank world document' for c in event.get('changes', [])):
                        self.doc_changes[scope].append(event['date'])
        # every dated test the notes record ("2026-10-19 prod v37"): which engine a branch ran on a given day
        self.known_engines = {b: sorted({(t['date'], t['engine']) for d in self.docs.values() for t in doc_tests(d)
                                         if t['branch'] == b and t['date'] and t['engine']}) for b in BRANCHES}
        VALIDATOR_CODES.update(code.rsplit('.', 1)[-1] for code in list(getattr(helpers, 'MESSAGE_NOTES', {})) +
                               [m.get('code', '') for m in getattr(helpers, 'MESSAGE_EXTRA', [])]
                               if re.match(r'game-state\.(?:invariant|schema|entity)\.[a-z0-9]+-[a-z0-9-]+$', code))
        self.limits = {}
        for b in BRANCHES:
            p = ROOT / 'data' / 'limits' / (b + '.json')
            if p.exists():
                try:
                    data = read_json(p)
                except ValueError:
                    continue
                if isinstance(data.get('limits'), list):
                    self.limits[b] = data

    # ---------- lookups ----------
    def doc(self, folder, title):
        return self.by.get((folder, title))

    def extra_components(self, b):
        """Exported components with no record page of their own (companions such as Order, Template, Place)."""
        return [d for (folder, _), d in sorted(self.docs.items()) if folder == 'components' and b in d['branches']
                and d['title'] not in self.site.branches[b]['components'] and re.fullmatch(r'[A-Za-z][A-Za-z0-9]*', d['title'])]

    def detail_path(self, kind, b, t):
        return b + '/' + kind + '/' + t + '.html'

    def trigger_items(self, specs, kind, b):
        """Types that get a detail page on branch b: accepted by its validator and exported from the notes."""
        accepted = specs.get(b, {}).get(kind, {})
        return [t for t in sorted(accepted) if self.doc(kind, t)]

    def plan(self, specs):
        pages = set()
        for b in BRANCHES:
            for kind in ('conditions', 'effects'):
                pages.update(self.detail_path(kind, b, t) for t in self.trigger_items(specs, kind, b))
            pages.update(b + '/records/' + d['title'] + '.html' for d in self.extra_components(b))
        pages.add('evidence.html')
        return pages

    def target(self, folder, slug_, b):
        doc = self.docs.get((folder, slug_))
        if not doc:
            return None
        path = {'components': b + '/records/' + doc['title'] + '.html', 'settings': b + '/settings/' + doc['title'] + '.html',
                'conditions': b + '/conditions/' + doc['title'] + '.html', 'effects': b + '/effects/' + doc['title'] + '.html'}[folder]
        return path if path in self.site.planned else None

    def resolver(self, page, b, folder):
        site_url = self.H.SITE_URL

        def fn(target):
            parsed = urlsplit(target)
            if target.startswith(site_url):
                local = target[len(site_url):]
                return self.H.relative(local, page.path) if local.split('#')[0] in self.site.planned else target
            if parsed.scheme:
                return target
            if parsed.path.endswith('.md'):
                parts = parsed.path.split('/')
                tfolder, tslug = (parts[1], parts[2][:-3]) if parts[0] == '..' and len(parts) == 3 else (folder, parts[-1][:-3])
                path = self.target(tfolder, tslug, b)
                return self.H.relative(path, page.path) if path else 'about:blank'
            return 'about:blank'
        return fn

    # ---------- claims ----------
    def claim(self, page, item, section, text, kind, b, inherit_meta=None, doc=None):
        """One claim: evidence kind, date, branch, engine version, freshness. Recorded in the ledger."""
        meta = dict(inherit_meta or {})
        ds = dates_in(text)
        if ds:
            meta['date'] = max(ds)
        inherited = False
        if kind == 'tested':
            inherited = self.tested_meta(text, b, doc, meta)
            if not (meta.get('date') or meta.get('branch') or meta.get('engine')):
                kind = 'untested'  # a bare "tested" with no branch, version or date of its own or of its item is not evidence
        else:
            br = branch_in(text) if kind in ('patch', 'validator') else None
            if br:
                meta['branch'] = br
        if kind in ('validator', 'official') and not meta.get('date'):
            meta['date'] = (self.site.branches[b]['last_checked'] or '')[:10] or None
        if kind in ('validator', 'official'):
            meta.setdefault('branch', b)
        c = {'page': page.path if page else None, 'item': item, 'section': section, 'text': plain(text)[:1200], 'evidence': kind,
             'date': meta.get('date'), 'branch': meta.get('branch'), 'engine': meta.get('engine'), 'retest_due': False}
        if inherited and kind == 'tested':  # the line names no test of its own: its branch, version and date are the item's last test
            c['item_last_tested'] = str(doc.get('tested'))
        if kind == 'tested':
            c['retest_due'] = self.retest_due(c)
        if page is not None:  # the bible tags claims again without adding them to the ledger twice
            self.claims.append(c)
        return c

    def engine_at(self, br, day):
        """The engine version branch br ran on that day, when the evidence pins it: the branch's own sources were tracked from
        that day with no document change since (current version), or recorded tests before and after the day agree."""
        cur = self.current.get(br or '', {}).get('heroesVersion')
        if not br or not day or not cur:
            return None
        cur = 'v%s' % cur
        since = self.tracked_since.get(br)
        if since and day >= since and not any(ch > day for ch in self.doc_changes.get(br, [])):
            return cur
        known = self.known_engines.get(br, [])
        before = [e for d, e in known if d <= day]
        after = [e for d, e in known if d >= day]
        if before and ((after and before[-1] == after[0]) or (not after and before[-1] == cur)):
            return before[-1]  # versions only go up, so equal versions on both sides pin the day
        return None

    def tested_meta(self, text, b, doc, meta):
        """Fill branch, engine and date of a tested claim in meta. A line that names no test of its own inherits its item's
        recorded test (the one on this page's branch first). A version the branch had not reached (prod v39) means the test
        ran on the branch that has it. Returns True when the values were inherited."""
        br, eng = test_context(text, b)
        day = meta.get('date')
        inherited = False
        tests = doc_tests(doc)
        if not br and tests:
            same_day = [t for t in tests if day and t['date'] and (t['date'].startswith(day) or day.startswith(t['date']))]
            pick = (same_day and (next((t for t in same_day if t['branch'] == b), None) or same_day[0])) if day else \
                (next((t for t in tests if t['branch'] == b), None) or tests[0])
            if pick and eng and pick['engine'] and eng != pick['engine']:
                pick = None  # the line names its own engine (field notes v37): the item's newer test says nothing about its branch or day
            if pick:
                br = pick['branch']
                eng = eng or (pick['engine'] if not day or day == pick['date'] else None)
                if not day and pick['date']:
                    day = meta['date'] = pick['date']
                    inherited = True
        current = {x: self.current[x].get('heroesVersion') for x in BRANCHES}
        if br and eng and current.get(br) and int(eng[1:]) > int(current[br]):
            later = [x for x in BRANCHES if current[x] and int(current[x]) == int(eng[1:])]
            if len(later) == 1:
                br = later[0]
            else:
                eng = None
        if br and not eng:
            eng = self.engine_at(br, day)
        if br:
            meta['branch'] = br
        if eng:
            meta['engine'] = eng
        return inherited

    def retest_due(self, c):
        br = c.get('branch') or 'prod'
        current = self.current.get(br, {}).get('heroesVersion')
        if c.get('engine') and current and int(c['engine'][1:]) < int(current):
            return True
        if c.get('date'):
            return any(changed > c['date'] for changed in self.doc_changes.get(br, []))
        return False

    @staticmethod
    def retest_groups(due):
        """Retest-due claims by page set (prod, beta, alpha, articles): {group: {page: [claims]}}, one entry per distinct claim per page."""
        groups = {}
        for c in due:
            group = c['page'].split('/', 1)[0] if c['page'].split('/', 1)[0] in BRANCHES else 'articles'
            pages = groups.setdefault(group, {})
            listed = pages.setdefault(c['page'], [])
            if c['text'] not in [x['text'] for x in listed]:
                listed.append(c)
        return groups

    def retest_by_branch(self, page, due):
        """How many claims are due on each branch's pages, with a link to each page."""
        groups = self.retest_groups(due)
        rows = []
        for group in list(BRANCHES) + ['articles']:
            pages = groups.get(group)
            if not pages:
                continue
            total = sum(len(v) for v in pages.values())
            tested_on = sorted({c.get('branch') or 'prod' for v in pages.values() for c in v})
            def label(path):  # conditions/day and effects/day share an item name: show the folder too
                return path.split('/', 1)[1].rsplit('.', 1)[0]
            links = ', '.join(page.a(p, label(p) + (' (%d)' % len(v) if len(v) > 1 else '')) for p, v in sorted(pages.items(), key=lambda kv: label(kv[0]).lower()))
            rows.append([esc(group if group in BRANCHES else 'Articles (all branches)'), str(total), str(len(pages)), esc(', '.join(tested_on)), links])
        return ('<p>Claims due on each branch’s pages. Every branch has its own complete page set, so a claim tested once can show on the prod, beta and alpha pages. '
                '“Tested on” is the branch whose engine changed after the test.</p>' +
                self.H.table(['Pages', 'Claims due', 'Pages affected', 'Tested on', 'Where'], rows, 'Claims due for a retest by branch'))

    def badge_html(self, c):
        label, css = EVIDENCE[c['evidence']][:2]
        bits = []
        if c['evidence'] == 'tested':
            bits = [x for x in (c.get('branch'), c.get('engine')) if x]
        if c.get('date') and c['evidence'] in ('tested', 'validator', 'patch'):
            bits.append(c['date'])
        title = EVIDENCE[c['evidence']][3]
        if c.get('item_last_tested'):
            title += ' This line names no test of its own; its branch, version and date are the item’s last test (' + c['item_last_tested'] + ').'
        out = '<span class="badge ev %s" title="%s">%s</span>' % (css, esc(title), esc(label + (' · ' + ' '.join(bits) if bits else '')))
        if c.get('retest_due'):
            out += retest_pill('badge ev warn')
        return out

    def tag(self, c):
        """Short bible tag such as [tested prod v38 2026-12-09]."""
        parts = [EVIDENCE[c['evidence']][2]]
        if c['evidence'] == 'tested':
            parts += [x for x in (c.get('branch'), c.get('engine')) if x]
        if c.get('date') and c['evidence'] in ('tested', 'validator'):
            parts.append(c['date'])
        return '[' + ' '.join(parts) + ']' + (' [retest due]' if c.get('retest_due') else '')

    def claim_blocks(self, page, item, section, md, b, doc, default=None, render=True):
        """Render a section's blocks with one evidence badge per claim; returns (html, claims)."""
        out, found, context, pending = [], [], None, []
        default = section_default(doc, section, default)
        renderer = Markdown(self.resolver(page, b, doc['folder'] if doc else 'components')) if page else None

        def flush():
            if pending:
                out.append('<ul class="claims">' + ''.join(pending) + '</ul>')
                pending.clear()
        for kind, text in blocks(md):
            if kind in ('code', 'table', 'heading'):
                flush()
                if render:
                    out.append(renderer.render(text))
                continue
            k = classify(text, context or default) or 'untested'
            c = self.claim(page, item, section, text, k, b, doc=doc)
            found.append(c)
            if kind == 'para':
                flush()
                context = k if text.rstrip().endswith(':') else None  # a lead-in line sets the evidence for the list after it
                if render:
                    out.append('<div class="claim"><p class="claim-badges">' + self.badge_html(c) + '</p>' + renderer.render(text) + '</div>')
            else:
                if render:
                    body = re.sub(r'^([-*+]|\d+[.)])\s+', '', text)
                    pending.append('<li><span class="claim-badges">' + self.badge_html(c) + '</span>' + renderer.render(body) + '</li>')
        flush()
        return '\n'.join(out), found

    # ---------- shared page parts ----------
    def summary_badges(self, claims, extra=''):
        counts = {k: sum(1 for c in claims if c['evidence'] == k) for k in ORDER}
        out = []
        tested = [c for c in claims if c['evidence'] == 'tested' and c.get('date')]
        if tested:
            newest = max(tested, key=lambda c: c['date'])
            out.append('<span class="badge verified">Tested in play · ' + esc(' '.join(x for x in (newest.get('branch'), newest.get('engine'), newest['date']) if x)) + '</span>')
        for k in ('validator', 'official', 'patch', 'untested'):
            if counts[k] and not (k == 'untested' and not tested and not counts['validator']):
                out.append('<span class="badge %s">%s</span>' % (EVIDENCE[k][1], esc(EVIDENCE[k][0] + ' × ' + str(counts[k]))))
        due = sum(1 for c in claims if c.get('retest_due'))
        if due:
            out.append(retest_pill('badge warn', 'Retest due × %d' % due))
        return '<div class="page-meta ev-summary">' + ''.join(out) + extra + '</div>'

    def freshness(self, b, claims):
        doc = self.current[b]
        dated = [c['date'] for c in claims if c.get('date')]
        counts = [(k, sum(1 for c in claims if c['evidence'] == k)) for k in ORDER]
        parts = ', '.join('%d %s' % (n, EVIDENCE[k][0].split(' —')[0].lower()) for k, n in counts if n)
        due = sum(1 for c in claims if c.get('retest_due'))
        text = ('All claims on this page were checked against %s V%s rev %s (built %s). Newest evidence: %s. %d claims: %s.%s'
                % (b, doc['heroesVersion'], doc['compatibilityRevision'], self.H.BUILT, max(dated) if dated else 'none dated', len(claims), parts,
                   (' %d %s marked Retest due: tested on an older engine or document version. We still believe %s; a retest is scheduled.'
                    % (due, 'is' if due == 1 else 'are', 'it holds' if due == 1 else 'they hold')) if due else ''))
        return '<p class="freshness">' + esc(text) + ' ' + self.H.link('evidence.html', 'How we verify', self.page_path) + '</p>'

    def field_table(self, page, rows, label='Fields'):
        """rows: dicts name/type/allowed/required/default/seen/meaning. Each row gets a stable id and a copy-link.
        A column with no value in any row (Type, Allowed values, Default, Seen in) is left out, so phone cards stay short."""
        dash = '<span class="muted">—</span>'
        cols = [('Field', None), ('Type', 'type'), ('Allowed values', 'allowed'), ('Required', 'required'), ('Default', 'default'), ('Seen in', 'seen'), ('What it does', 'meaning')]
        cols = [(h, k) for h, k in cols if k in (None, 'required', 'meaning') or any(r.get(k) for r in rows)]
        body, ids = [], []
        for r in rows:
            anchor = self.H.field_id(page, 'f-', r['name'])
            ids.append(anchor)
            cells = []
            for h, k in cols:
                if k is None:
                    cells.append(self.H.field_cell(anchor, r['name']))
                elif k == 'type':
                    cells.append(esc(r.get('type') or '—'))
                elif k == 'required':
                    cells.append(r.get('required') or '<span class="muted">unknown</span>')
                elif k == 'meaning':
                    cells.append(r.get('meaning') or '<span class="muted">No note yet.</span>')
                else:
                    cells.append(r.get(k) or dash)
            body.append(cells)
        return self.H.table([h for h, _ in cols], body, label, ids)

    def field_notes(self, doc, renderer):
        """Field meanings from the notes' Shape tables and `field`: bullets -> {name: {'type','required','meaning'}}."""
        notes = {}
        if not doc:
            return notes
        shape = doc['parts'].get('Shape', '') + '\n' + doc['parts'].get('Where it lives', '')
        lines = shape.split('\n')
        i = 0
        while i < len(lines):
            if lines[i].lstrip().startswith('|') and i + 1 < len(lines) and re.match(r'^\s*\|?\s*:?-{3,}', lines[i + 1]):
                heads = [h.strip().lower() for h in Markdown.cells(lines[i])]
                i += 2
                while i < len(lines) and lines[i].lstrip().startswith('|'):
                    cells = Markdown.cells(lines[i])
                    names = re.findall(r'`([^`]+)`', cells[0]) if cells else []
                    row = dict(zip(heads, cells))
                    extra = [(h, v) for h, v in zip(heads[1:], cells[1:]) if h not in ('type', 'required', 'req') and v.strip()]
                    meaning = '; '.join((h.title() + ': ' if h not in ('notes', 'note', 'meaning', 'what it does', 'values') else '') + v for h, v in extra)
                    for idx, n in enumerate(names):
                        m_ = meaning
                        if idx and names and ('"' + names[0] + ' must') in m_:  # a message quoted for the first name only
                            m_ = m_.replace('"' + names[0] + ' must', 'the message for `' + names[0] + '` reads "' + names[0] + ' must')
                        notes.setdefault(n.strip(), {'type': row.get('type', ''), 'required': row.get('required', row.get('req', '')),
                                                     'meaning': (renderer.inline(m_) if renderer else plain(m_)) if m_ else ''})
                    i += 1
                continue
            m = re.match(r'^\s*[-*]\s+`([\w.\[\]-]+)`(?:\s*\(([^)]*)\))?\s*[:—-]\s*(.+)$', lines[i])
            if m and m[1] not in notes:
                notes[m[1]] = {'type': '', 'required': m[2] or '', 'meaning': renderer.inline(m[3]) if renderer else plain(m[3])}
            i += 1
        return notes

    def evidence_list(self, page, doc, b, item):
        ev = doc['parts'].get('Evidence', '') if doc else ''
        items = [x for k, x in blocks(ev) if k == 'item']
        if not items:
            return ''
        renderer = Markdown(self.resolver(page, b, doc['folder']))
        rows = []
        for text in items:
            k = classify(text) or ('official' if re.search(r'openapi|agent guide|official', text, re.I) else 'survey' if 'survey' in text.lower()
                                   else 'tested' if dates_in(text) else 'untested')
            c = self.claim(None, item, 'Evidence', text, k, b, doc=doc)  # not added to the ledger; same branch, engine and date rules as the claims
            rows.append('<li><span class="claim-badges">' + self.badge_html(c) + '</span>' + renderer.render(re.sub(r'^[-*]\s+', '', text)) + '</li>')
        return '<div class="evidence ev-list"><h3>Evidence behind this page</h3><ul class="claims">' + ''.join(rows) + '</ul><p class="small muted">' + \
               'From the community notes for this item (' + self.H.source_link(doc['source'], 'source') + '). Test worlds are private and never published.</p></div>'

    def section(self, page, title, anchor, html_):
        if html_.strip():
            page.h(title, anchor)
            page.add(html_)

    # ---------- trigger detail pages ----------
    def trigger_pages(self, specs):
        for kind in ('conditions', 'effects'):
            for b in BRANCHES:
                for t in self.trigger_items(specs, kind, b):
                    self.trigger_page(specs, kind, b, t)

    def trigger_page(self, specs, kind, b, t):
        H, doc = self.H, self.doc(kind, t)
        spec = specs[b][kind][t]
        singular = 'Trigger condition' if kind == 'conditions' else 'Trigger effect'
        what = doc['parts'].get('What it is', '')
        lead = plain(what.split('\n\n')[0]) if what else singular + ' type ' + t + '.'
        machine = 'api/' + b + '/' + kind + '/' + t + '.json'
        page = H.Page(self.site, self.detail_path(kind, b, t), t, b, singular, lead, machine)
        self.page_path = page.path
        start = len(self.claims)
        renderer = Markdown(self.resolver(page, b, kind))
        overview = ('conditions.html#c-' if kind == 'conditions' else 'effects.html#e-') + t
        others = [x for x in BRANCHES if x != b and t in specs.get(x, {}).get(kind, {})]
        differs = [x for x in others if [v['fields'] for v in specs[x][kind][t]['variants']] != [v['fields'] for v in spec['variants']]]
        missing = [x for x in BRANCHES if x != b and t not in specs.get(x, {}).get(kind, {})]
        parts = []

        def add(title, anchor, html_):
            parts.append((title, anchor, html_))

        first, _, rest = what.partition('\n\n')
        if first.strip():  # the lead shows the first paragraph; the ledger still records it as a claim
            self.claim_blocks(page, t, 'What it is', first, b, doc, default='official')
        html_, _ = self.claim_blocks(page, t, 'What it is', rest, b, doc, default='official') if rest.strip() else ('', [])
        where, _ = self.claim_blocks(page, t, 'Where it lives', doc['parts'].get('Where it lives', ''), b, doc, default='official')
        if html_:
            add('What it is', 'what-it-is', html_ + ('<h3 id="where-it-lives">Where it lives</h3>' + where if where else ''))
        else:
            add('Where it lives', 'where-it-lives', where)
        notes = self.field_notes(doc, renderer)
        rows = []
        variants = spec['variants']
        fields = []
        for v in variants:
            for f in v['fields']:
                if f['name'] not in [x['name'] for x in fields]:
                    fields.append(f)
        rows.append({'name': 'type', 'type': 'string', 'allowed': '<code>' + esc(json.dumps(t)) + '</code>', 'required': H.badge('Required', 'required'),
                     'meaning': 'Names the ' + singular.lower().split()[-1] + ' type.'})
        for f in fields:
            note = notes.get(f['name'], {})
            rows.append({'name': f['name'], 'type': {'any': 'text, number or true/false'}.get(f['kind'], f['kind']),
                         'allowed': ' '.join('<code>' + esc(o) + '</code>' for o in f['options']) if f['options'] else '',
                         'required': '<span class="muted">optional</span>' if f['optional'] else H.badge('Required', 'required'),
                         'meaning': note.get('meaning', '')})
        for name, note in notes.items():  # fields the notes describe that the validator line did not list (cut-short shapes)
            if name not in [r['name'] for r in rows] and re.fullmatch(r'[A-Za-z][\w]*', name) and not fields:
                rows.append({'name': name, 'type': plain(note.get('type', '')), 'allowed': '', 'required': code_spans(plain(note.get('required', ''))) or '',
                             'meaning': note.get('meaning', '')})
        probe_date = (self.site.branches[b]['last_checked'] or '')[:10]
        c = self.claim(page, t, 'Fields', 'The ' + b + ' validator accepts ' + t + ' with these fields and operators.', 'validator', b)
        field_html = ('<p><span class="claim-badges">' + self.badge_html(c) + '</span>Fields, types, allowed values and required flags are the validator’s own answer on ' + esc(b) +
                      ' when sent this type alone. The last column is from our notes.</p>' + self.field_table(page, rows, t + ' fields'))
        if not variants and spec['raw']:
            field_html += '<p class="small muted">The validator cuts this shape short; its words as given:</p>' + code_block(spec['raw'][0], 'text')
        add('Fields', 'fields', field_html)
        ex_html = ''
        for v in variants:
            if v.get('example'):
                c = self.claim(page, t, 'Example', 'This example was validated on its own on the ' + b + ' starter world at the draft stage: ' +
                               ('valid' if v.get('valid') else 'rejected') + '.', 'validator', b)
                ex_html += ('<p><span class="claim-badges">' + self.badge_html(c) + '</span>' + ('Validated on its own on the ' + esc(b) + ' starter world (draft stage): valid.' if v.get('valid')
                            else 'Sent on its own to the ' + esc(b) + ' validator: rejected.') + (' Ids are the starter world’s; use your own.' if v.get('valid') else '') + '</p>' +
                            code_block(json.dumps(v['example'], ensure_ascii=False, indent=2), 'json'))
        shown = [v['example'] for v in variants if v.get('example')]
        shape_md = drop_examples(re.sub(r'(?m)^\|.*\n?', '', doc['parts'].get('Shape', '')), shown)
        shape_html, _ = self.claim_blocks(page, t, 'Shape', shape_md, b, doc, default='validator')
        add('Shape and validated example', 'shape', ex_html + shape_html)
        for title, anchor, default in (('How it works in play', 'in-play', None), ('Pitfalls', 'pitfalls', None)):
            html_, _ = self.claim_blocks(page, t, title, doc['parts'].get(title, ''), b, doc, default=default)
            add(title, anchor, html_)
        rows = []
        for x in BRANCHES:
            if t not in specs.get(x, {}).get(kind, {}):
                rows.append([esc(x), H.badge('Not accepted', 'changed'), '', ''])
                continue
            same = [v['fields'] for v in specs[x][kind][t]['variants']] == [v['fields'] for v in spec['variants']]
            ex = next((v for v in specs[x][kind][t]['variants'] if v.get('example')), None)
            cell = H.link(self.detail_path(kind, x, t), x, page.path) if self.detail_path(kind, x, t) in self.site.planned and x != b else esc(x)
            rows.append([cell, H.badge('Accepted', 'verified'), H.badge('Same as ' + b, 'verified') if same else H.badge('Differs from ' + b, 'changed'),
                         esc('valid' if ex and ex.get('valid') else 'not valid' if ex else 'no example')])
        branch_html = H.table(['Branch', 'Validator', 'Shape', 'Example'], rows, 'Branches')
        notes_html, _ = self.claim_blocks(page, t, 'Branch notes', doc['parts'].get('Branch notes', ''), b, doc, default='validator')
        add('Branch notes', 'branches', ('<span class="rev" data-rev-label="Shape differs on ' + esc(', '.join(differs + missing)) + '"></span>' if differs or missing else '') +
            branch_html + notes_html)
        related = doc['parts'].get('Related', '')
        add('Related', 'related', '<ul><li>' + H.link(overview, 'All ' + kind + ' (overview table)', page.path) + '</li></ul>' + (renderer.render(related) if related else ''))
        claims = self.claims[start:]
        page.add(self.summary_badges(claims, H.badge('Differs on ' + ', '.join(differs + missing), 'changed') if differs or missing else ''))
        page.add(self.freshness(b, claims))
        if b != 'prod':
            page.add('<p class="small muted">Live tests on this page ran on the branch their badge names. Validator facts are from ' + esc(b) + '.</p>')
        for title, anchor, html_ in parts:
            self.section(page, title, anchor, html_)
        page.add(self.evidence_list(page, doc, b, t))
        page.evidence(['sources/' + b + '/examples/' + kind + '.json', doc['source'], 'tools/probe_triggers.py'],
                      'Validator facts: the type and the example were each sent alone to POST /validate (draft stage) on ' + b + '. Nothing was saved.')
        self.site.write(machine, {'branch': b, 'kind': kind[:-1], 'type': t, 'fields': fields, 'variants': variants, 'raw_shapes': spec['raw'],
                                  'accepted_on': [x for x in BRANCHES if t in specs.get(x, {}).get(kind, {})], 'differs_on': differs, 'probe_date': probe_date,
                                  'notes_markdown': doc['source'], 'claims': [dict(c, page=None) for c in claims],
                                  'links': {'html': '../../../' + page.path, 'overview': '../../../' + overview}})
        page.finish()

    # ---------- record and setting pages ----------
    def record_intro(self, page, b, name, folder='components'):
        """Opening of a record or setting page: evidence summary, freshness, What it is, Where it lives. Returns claims start."""
        self.page_path = page.path
        doc = self.doc(folder, name)
        self._start = len(self.claims)
        self._parts = []
        if not doc:
            return None
        self._alpha = []
        what, _ = self.claim_blocks(page, name, 'What it is', self.branch_part(b, doc, 'What it is'), b, doc, default='official')
        where, _ = self.claim_blocks(page, name, 'Where it lives', self.branch_part(b, doc, 'Where it lives'), b, doc, default='official')
        self._marker = len(page.parts)
        page.add('')  # placeholder for the summary and freshness line, filled in by record_tail
        page.h('What it is', 'what-it-is')
        page.add(what + ('<h3 id="where-it-lives">Where it lives</h3>' + where if where else ''))
        return doc

    def record_behavior(self, page, b, name, folder='components'):
        doc = self.doc(folder, name)
        if not doc:
            return
        shape = tidy(re.sub(r'(?m)^\|.*\n?', '', doc['parts'].get('Shape', '')))
        html_, _ = self.claim_blocks(page, name, 'Shape', self.branch_part(b, doc, 'Shape', shape), b, doc, default='validator')
        self.section(page, 'Shape notes', 'shape-notes', html_)
        for title, anchor in (('How it works in play', 'in-play'), ('Pitfalls', 'pitfalls')):
            html_, _ = self.claim_blocks(page, name, title, self.branch_part(b, doc, title), b, doc)
            self.section(page, title, anchor, html_)

    def branch_part(self, b, doc, title, md=None):
        """A notes section for this branch's page: on prod and beta, alpha-only lines are held for the "On alpha" block."""
        md = tidy(doc['parts'].get(title, '') if md is None else md)
        if b == 'alpha' or not md.strip():
            return md
        shared, alpha = split_alpha(md)
        if alpha.strip():
            self._alpha.append((title, alpha, {'What it is': 'official', 'Where it lives': 'official', 'Shape': 'validator'}.get(title)))
        return shared

    def record_tail(self, page, b, name, folder='components'):
        doc = self.doc(folder, name)
        if not doc:
            return
        if b == 'alpha':
            html_, _ = self.claim_blocks(page, name, 'Branch notes', tidy(doc['parts'].get('Branch notes', '')), b, doc, default='validator')
            self.section(page, 'Branch notes', 'branch-notes', html_)
        else:
            shared, alpha = split_alpha(tidy(doc['parts'].get('Branch notes', '')))
            html_, _ = self.claim_blocks(page, name, 'Branch notes', shared, b, doc, default='validator')
            self.section(page, 'Branch notes', 'branch-notes', html_)
            if alpha.strip():
                self._alpha.append(('Branch notes', alpha, 'validator'))
            if getattr(self, '_alpha', None):
                inner = ''
                for title, md, default in self._alpha:
                    part, _ = self.claim_blocks(page, name, title + ' (alpha)', md, b, doc, default=default)
                    inner += '<h3>' + esc(title) + '</h3>' + part
                split = uses_split_places(b)
                page.h('On the v39 layout' if split else 'On alpha (v39)', 'on-alpha')
                page.add((('<details class="disclosure" open><summary>This branch stores places in the v39 split layout (alpha and beta since December 9, 2026; production since December 15, 2026). '
                           'These notes apply here; notes above that describe the v38 layout apply to worlds not yet upgraded</summary>') if split else
                          '<details class="disclosure"><summary>Alpha stores places differently (the v39 split layout). Show what applies only there</summary>') +
                         inner + ('<p>' + self.H.link('alpha/records/' + name + '.html', 'The alpha page for ' + name, page.path) + ' has all of it in place.</p>' if 'alpha/records/' + name + '.html' in self.site.planned else '') + '</details>')
        related = doc['parts'].get('Related', '')
        if related:
            page.h('Related', 'related')
            page.add(Markdown(self.resolver(page, b, folder)).render(related))
        page.add(self.evidence_list(page, doc, b, name))
        claims = self.claims[self._start:]
        page.parts[self._marker] = self.summary_badges(claims) + self.freshness(b, claims)

    def fields_rows_record(self, page, b, name, required, enums, doc):
        """Field reference rows for a record: required fields, allowed values, survey types and the notes' meanings."""
        renderer = Markdown(self.resolver(page, b, 'components'))
        notes = self.field_notes(doc, renderer)
        survey = ((self.site.branches[b]['survey'] or {}).get('components') or {}).get(name, {})
        req = {}
        for issue in required:
            m = re.search(r'components\.' + re.escape(name) + r'\.([\w.]+)', str(issue.get('path', '')))
            if m:
                req[m[1]] = issue
        names = list(dict.fromkeys(list(req) + [k.split('.')[0] for k in enums if '.' not in k.replace(name + '.', '', 1)] +
                                   [p for p in survey if '.' not in p and '[' not in p] + [n for n in notes if re.fullmatch(r'[A-Za-z]\w*', n)]))
        names += [f for (rec, f) in FIELD_FALLBACK if rec == name and f not in names]
        # Our notes describe the layout of the older branches. A field this branch keeps on another component (NAMED_MOVES)
        # gets no row here unless the validator or the survey still shows it; the page lists the moves under the table.
        moved = {old for old, _, _ in moved_fields(self.site.branches[b]['starter'], name)}
        names = [n for n in names if n not in moved or n in req or n in survey]
        total = ((self.site.branches[b]['survey'] or {}).get('records') or {}).get(name)
        starter_keys = set()
        for ent in (self.site.starter_for(b, name) or {}).values() if isinstance(self.site.starter_for(b, name), dict) else []:
            starter_keys.update((((ent or {}).get('components') or {}).get(name) or {}).keys())
        rows = []
        for n in names:
            seen = survey.get(n, {})
            values = next((v for k, v in enums.items() if k.split('.')[-1] == n), None)
            note = notes.get(n, {})
            kind = ', '.join(seen.get('types') or []) or plain(note.get('type', ''))
            meaning = re.sub(r'^\s*\[[\d,\s/]+\]\.?\s*', '', note.get('meaning', '') or '')  # survey counts moved to the Seen in column
            meaning = re.sub(r'(?i)^\s*surveyed\s*\[[\d,\s/]+\];?\s*', '', meaning)
            meaning = re.sub(r'\s*\[(?:[\d,\s/]+|(?:\w+ [\d,]+(?:,\s*)?)+)\]', '', meaning)
            meaning = meaning[:1].upper() + meaning[1:] if meaning and not meaning.startswith('<') else meaning
            if re.search(r'(?i)no source explains it', meaning) and n not in req and starter_keys and n not in starter_keys:
                meaning += ' Optional: the validated starter world leaves it out.'
            said = plain(note.get('required', '')).strip()
            if n not in req and said and not re.match(r'(?i)(no|optional|—|-)\b', said):
                lead = ('The validator does not require it (the empty-record probe did not ask for it); set it anyway. Our notes: '
                        if re.match(r'(?i)(yes|required|in practice|always)', said) else 'Our notes: ')
                meaning = lead + code_spans(said) + '. ' + meaning
            if not meaning and (name, n) in FIELD_FALLBACK:
                meaning = FIELD_FALLBACK[(name, n)]
            if not meaning and n not in req and starter_keys and n not in starter_keys:
                meaning = '<span class="muted">No note yet. Optional: the validated starter world leaves it out.</span>'
            rows.append({'name': n, 'type': kind, 'allowed': ' '.join('<code>' + esc(v) + '</code>' for v in values) if values else '',
                         'required': self.H.badge('Required', 'required') if n in req else 'Optional',
                         'seen': ('%s of %s' % (format(seen['count'], ','), format(total, ',')) if total else format(seen['count'], ',')) if seen else '',
                         'meaning': meaning.strip()})
        return rows

    def setting_rows(self, page, b, key, default, doc):
        renderer = Markdown(self.resolver(page, b, 'settings'))
        notes = self.field_notes(doc, renderer)
        rows = []
        items = default.items() if isinstance(default, dict) else [(key, default)]
        for n, v in items:
            text = json.dumps(v, ensure_ascii=False)
            note = notes.get(n, {})
            rows.append({'name': n, 'type': {dict: 'object', list: 'array', str: 'string', bool: 'boolean', int: 'number', float: 'number', type(None): 'null'}.get(type(v), 'value'),
                         'allowed': '', 'required': code_spans(plain(note.get('required', ''))) or '<span class="muted">unknown</span>',
                         'default': '<code>' + esc(text if len(text) <= 80 else text[:77] + '…') + '</code>', 'meaning': note.get('meaning', '')})
        for n, note in notes.items():
            if n not in [r['name'] for r in rows] and re.fullmatch(r'[A-Za-z]\w*', n) and isinstance(default, dict):
                rows.append({'name': n, 'type': plain(note.get('type', '')), 'allowed': '', 'required': code_spans(plain(note.get('required', ''))),
                             'default': '<span class="muted">not in the blank world</span>', 'meaning': note.get('meaning', '')})
        return rows

    def companion_pages(self):
        H = self.H
        for b in BRANCHES:
            for doc in self.extra_components(b):
                name = doc['title']
                what = doc['parts'].get('What it is', '')
                page = H.Page(self.site, b + '/records/' + name + '.html', name, b, 'Companion component', plain(what.split('\n\n')[0]) if what else name,
                              'api/' + b + '/records/' + name + '.json')
                page.add('<div class="page-meta">' + H.badge('Not creator-editable on its own', '') + '</div>')
                self.record_intro(page, b, name)
                renderer = Markdown(self.resolver(page, b, 'components'))
                rows = []
                for n, note in self.field_notes(doc, renderer).items():
                    if re.fullmatch(r'[A-Za-z][\w.\[\]]*', n):
                        rows.append({'name': n, 'type': plain(note.get('type', '')), 'required': code_spans(plain(note.get('required', ''))), 'meaning': note.get('meaning', '')})
                if rows:
                    page.h('Fields', 'fields')
                    page.add(self.field_table(page, rows, name + ' fields'))
                self.record_behavior(page, b, name)
                self.record_tail(page, b, name)
                page.evidence([doc['source']], 'Community notes, published because: ' + ', '.join(doc['published_because']) + '.')
                page.finish()

    # ---------- articles ----------
    def article_claims(self, page, article):
        out = []
        for text in article.get('evidence') or []:
            k = classify(text) or ('tested' if dates_in(text) else 'untested')
            out.append(self.claim(page, article['slug'], 'Evidence', text, k, (article.get('branches') or ['prod'])[0]))
        return out

    def article_freshness(self, page, article, claims):
        self.page_path = page.path
        b = 'prod' if 'prod' in (article.get('branches') or []) else (article.get('branches') or ['prod'])[0]
        return self.freshness(b, claims)

    def limits_html(self, page):
        if not self.limits:
            return ''
        out = ['<h2 id="probed-limits">Probed limits on each branch</h2><p>Each limit below was found by sending a world just over it to '
               '<code>POST /validate</code> at the draft and publish stages. Nothing was saved. Machine copies: ' +
               ', '.join(self.H.link('api/' + b + '/limits.json', b + '/limits.json', page.path) for b in self.limits) + '.</p>']
        for b, data in self.limits.items():
            rows, ids = [], []
            for item in data['limits']:
                anchor = self.H.field_id(page, 'limit-' + b + '-', str(item.get('key', '')))
                ids.append(anchor)
                rows.append([self.H.field_cell(anchor, str(item.get('key', ''))), esc(str(item.get('what', ''))), esc(fmt_limit(item.get('draft'))),
                             esc(fmt_limit(item.get('publish'))), '<code>' + esc(str(item['error_code'])) + '</code>' if item.get('error_code') else '—',
                             '<span class="message">' + esc(str(item['message'])) + '</span>' if item.get('message') else '<span class="muted">accepted at every size sent</span>'])
            out.append('<h3 id="limits-' + b + '">' + esc(b) + ' (probed ' + esc(str(data.get('probed', 'date not recorded'))) + ')</h3>' +
                       '<details class="disclosure"><summary>Show the ' + str(len(rows)) + ' probed limits on ' + esc(b) + '</summary>' +
                       self.H.table(['Limit', 'What', 'Draft', 'Publish', 'Code', 'Validator message'], rows, b + ' limits', ids) + '</details>')
        return ''.join(out)

    # ---------- the evidence page and ledger ----------
    def evidence_page(self):
        H = self.H
        page = H.Page(self.site, 'evidence.html', 'How we verify', kind='Evidence policy', machine='api/claims.json',
                      lead='Every claim on this wiki carries the evidence behind it. Here is what each kind of evidence means, how tests are run, and when a claim is due for a retest.')
        self.page_path = page.path
        claims = self.claims
        page.h('Evidence kinds, strongest first', 'kinds')
        page.add('<p>Each behavior line on a reference page has one of these pills. A line that names no evidence is shown as <strong>Not yet tested</strong>; '
                 'we never upgrade a line we cannot back.</p>')
        rows = []
        for k in ORDER:
            label, css, tag, meaning = EVIDENCE[k]
            rows.append([H.badge(label, css), esc(meaning), '<code>' + esc('[' + tag + ']') + '</code>', format(sum(1 for c in claims if c['evidence'] == k), ',')])
        page.add(H.table(['Pill', 'What it means', 'Tag in the bible files', 'Claims'], rows, 'Evidence kinds'))
        page.h('How tests are run', 'tests')
        page.add('<ul><li><strong>Live play.</strong> Singleplayer games on private test worlds kept on a test account, never published. '
                 'A test world holds the smallest set of records that shows one behavior, with keyword triggers so a tester can start each check by typing. '
                 'Testers read the screen, the journal and the turn logs, and report each check as pass or fail. We never test in multiplayer.</li>'
                 '<li><strong>Validator probes.</strong> The official validator, <code>POST /validate</code>, at the draft and publish stages on each branch. '
                 'Every record type, condition type and effect type is probed on its own, and every example on this wiki is validated before it is shown. '
                 'Probes run in the daily refresh; nothing is saved.</li>'
                 '<li><strong>Official sources.</strong> The Creator API description (OpenAPI), the agent guide and the blank world, fetched for each branch every day.</li>'
                 '<li><strong>Patch notes.</strong> Voyage’s release posts, stored verbatim in the ' + page.a('changelog.html', 'changelog') + '. A feature known only from a patch note is labeled untested until we see it in play.</li>'
                 '<li><strong>Field surveys.</strong> Real worlds read through each branch’s host: which fields creators use and the values seen. A survey shows use, not rules.</li></ul>')
        page.h('What we publish', 'publishing')
        page.add('<p>A feature note goes up only when it is tested in play, or when the feature appears in the official sources or a Voyage patch note. '
                 'A feature that only our own schema watch has seen, and that nobody has tested yet, stays off the wiki until one of those is true. '
                 'Test worlds, accounts and private projects are never named.</p>')
        page.h('Freshness and retests', 'freshness')
        lines = ''.join('<li><strong>' + esc(b) + '</strong>: document V' + esc(str(self.current[b]['heroesVersion'])) + ' rev ' + esc(str(self.current[b]['compatibilityRevision'])) +
                        (' (document changes recorded: ' + esc(', '.join(sorted(self.doc_changes[b]))) + ')' if self.doc_changes[b] else '') + '</li>' for b in BRANCHES)
        page.add('<p>A live test belongs to the branch and engine version it ran on. When that branch’s engine or document version changes after the test date '
                 '(from ' + page.a('history.html', 'Field history') + ' and the blank world), the claim shows ' + retest_pill('badge warn') + ' until it is run again. '
                 'Validator facts are rechecked on every refresh. Each reference page has a freshness line naming the version it was checked against.</p><ul>' + lines + '</ul>')
        due = [c for c in claims if c.get('retest_due') and c.get('page')]
        page.h('Claims due for a retest', 'retest-due')
        page.add('<p>' + retest_pill('badge warn') + ' means: ' + esc(RETEST_TITLE) + ' The pill does not mean the claim is wrong. '
                 'Until the retest runs, treat the claim as likely but check it in your own world if your design depends on it.</p>')
        if due:
            page.add(self.retest_by_branch(page, due))
            seen, items = set(), []
            for c in due:
                key = (c['item'], c['text'][:80])
                if key in seen:
                    continue
                seen.add(key)
                items.append('<li>' + page.a(c['page'], c['item']) + ' <span class="small muted">' + esc(c['section']) + '</span> ' + self.badge_html(c) +
                             '<p>' + esc(c['text'][:220] + ('…' if len(c['text']) > 220 else '')) + '</p></li>')
            page.add('<h3 id="retest-due-list">Every claim due for a retest</h3><p>' + str(len(items)) +
                     ' distinct claims (the same claim appears once per branch page set), newest test first in each item.</p><ul class="entry-list">' + ''.join(items[:200]) + '</ul>')
        else:
            page.add('<p class="empty">No claim is due for a retest.</p>')
        page.h('The ledger', 'ledger')
        by_branch = ''.join('<li>' + esc(b) + ': ' + format(sum(1 for c in claims if c.get('page', '') and c['page'].startswith(b + '/')), ',') + ' claims on branch pages</li>' for b in BRANCHES)
        page.add('<p>' + page.a('api/claims.json', 'api/claims.json') + ' lists every claim on the reference pages and article evidence lists: the page, the text, '
                 'its evidence kind, date, branch and engine version, and whether a retest is due. ' + format(len(claims), ',') + ' claims in this build.</p><ul>' + by_branch + '</ul>')
        page.h('Report a mistake', 'report')
        page.add('<p>Every page has a “Report a mistake” link that opens a public correction form with the page address filled in. Tell us what is wrong and how you know: '
                 'a patch note, a validator message or a test. ' + page.a('articles/contributing.html', 'Contributing') +
                 ' lists every way to send feedback, ask for a test or send a guide.</p>')
        page.evidence(['data/reference/index.json', 'data/history.json', 'tools/export_library.py', 'tools/reference.py'])
        page.finish()

    def write_ledger(self):
        counts = {k: sum(1 for c in self.claims if c['evidence'] == k) for k in ORDER}
        self.site.write('api/claims.json', {
            'about': 'Every claim on the reference pages and in article evidence lists, with its evidence kind, date, branch and engine version. '
                     'evidence: ' + ', '.join(k + ' = ' + EVIDENCE[k][0] for k in ORDER) + '. retest_due = the branch’s engine or document version changed after the test.',
            'built': self.H.BUILT, 'current_documents': {b: 'V%s rev %s' % (v['heroesVersion'], v['compatibilityRevision']) for b, v in self.current.items()},
            'counts': counts, 'retest_due': sum(1 for c in self.claims if c.get('retest_due')), 'claims': self.claims})
        for b, data in self.limits.items():
            self.site.write('api/' + b + '/limits.json', data)


def retest_pill(css, label='Retest due'):
    return '<span class="%s" title="%s">%s</span>' % (css, esc(RETEST_TITLE), esc(label))


def drop_examples(md, shown):
    """Remove ```json blocks that repeat an example already shown (the notes often quote the probe's own example)."""
    def same(m):
        try:
            return '' if json.loads(m.group(2)) in shown else m.group(0)
        except ValueError:
            return m.group(0)
    return re.sub(r'(?ms)^(```json)\n(.*?)\n```', same, md)


# Lines about alpha's v39 place layout. On prod and beta pages they move into one collapsed "On alpha" block.
ALPHA_ONLY = re.compile(r'\balpha\b|\bv39\b|\b(?:compatibility )?rev(?:ision)? [23]\b|`(?:Transform|Place|PlacePaths|Discovery|parentRealm|parentRegion|'
                        r'parentLocation|parentId|gridPosition|entryAreaId|Name|Description)`', re.I)
SHARED = re.compile(r'\b(?:prod|production|beta|all three|every branch|all branches|each branch)\b', re.I)


def join_blocks(items):
    out = ''
    for i, (kind, text) in enumerate(items):
        if i:
            out += '\n' if kind == 'item' and items[i - 1][0] == 'item' else '\n\n'
        out += text
    return out


def tidy(md):
    """Drop headings with nothing under them and lead-in lines (ending with a colon) whose list, table or code was removed."""
    items = blocks(md)
    keep = []
    for i, (kind, text) in enumerate(items):
        nxt = items[i + 1][0] if i + 1 < len(items) else None
        if kind == 'heading' and nxt in (None, 'heading'):
            continue
        if kind == 'para' and text.rstrip().endswith(':') and nxt not in ('item', 'code', 'table'):
            continue
        keep.append((kind, text))
    return md if len(keep) == len(items) else join_blocks(keep)


def split_alpha(md):
    """(shared Markdown, alpha-only Markdown). A code block or table follows the line before it."""
    main, alpha, last = [], [], False
    for kind, text in blocks(md):
        if kind in ('code', 'table'):
            (alpha if last else main).append((kind, text))
            continue
        if kind == 'heading':
            main.append((kind, text))
            last = False
            continue
        last = bool(ALPHA_ONLY.search(re.sub(r'\]\([^)]*\)', ']', text))) and not SHARED.search(text)
        (alpha if last else main).append((kind, text))
    return tidy(join_blocks(main)), tidy(join_blocks(alpha))


# Field meanings the notes do not hold yet, each from a recorded check (shown only when the notes have no meaning).
FIELD_FALLBACK = {
    ('TriggerDefinition', 'recurring'): ('<code>true</code> lets the trigger fire again on later turns; <code>false</code> makes it a one-shot. '
                                         'The validator accepts a trigger without it (draft and publish, 2026-12-09); what an omitted value does in play is not yet tested.'),
    ('QuestTrigger', 'recurring'): ('<code>true</code> lets the trigger fire again on later turns; <code>false</code> makes it a one-shot. '
                                    'The validator accepts a quest trigger without it; every surveyed quest trigger sets it.'),
    ('PremadeCharacter', 'gender'): 'Free text. The validator accepted <code>male</code>, <code>female</code> and <code>nonbinary</code> (prod, draft and publish, 2026-12-09).',
    ('StoryStart', 'allowPlayerInput'): ('A boolean for the “Write Your Own” start: <code>true</code> and <code>false</code> validated with no warning on all three branches (2026-12-09). '
                                         'See the Story starts article.'),
}
