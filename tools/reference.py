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

from wiki_common import ROOT, BRANCHES, read_json, slug, version_summary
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
    found = [int(x) for x in re.findall(r'\b(?:engine\s+|document\s+)?[vV](3\d)(?:\.\d+)?\b', text)]
    return 'v%d' % max(found) if found else None


def branch_in(text):
    low = text.lower()
    for word, b in (('production', 'prod'), ('prod', 'prod'), ('beta', 'beta'), ('alpha', 'alpha')):
        if re.search(r'\b' + word + r'\b', low):
            return b
    return None


def classify(text, inherit=None):
    """The evidence kind of one claim line, or the inherited kind when the line names none."""
    full = text.lower()
    low = re.sub(r'`[^`]*`', ' ', full)  # words inside code spans are names, not evidence words
    head = low.lstrip(' -*')[:60]
    if re.match(r'(?:\*\*)?(not tested|untested|still needs|not yet tested|needs a live test|open question|not run|not seen in play|test next)', head):
        return 'untested'
    # an evidence line usually names its source first
    for kind, pattern in (('tested', r'(live play|live test|live:|tested|round \d|testers?\b|playtests? (?:on|of)|\d+ of \d+|earlier live|large-world|large test worlds?)'),
                          ('validator', r'(validator|post /validate|probes?\b|validated|starter worlds? sent|empty-record probe|three example triggers)'),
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
    if re.search(r'validat|\bprobe|\berror\b|\bwarning\b|game-state\.|gameplay-music\.|expecting|\bdraft stage|\bpublish stage|\bfails?\b|\brejects?\b|\b(?:is|are|as) unknown\b|\bunknown[- ](?:field|type|effect|condition|key)|\bdiagnostic', full):
        return 'validator'
    if re.search(r'\bfield notes\b|\blogs?\b', low):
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
        history = ROOT / 'data' / 'history.json'
        if history.exists():
            for event in read_json(history).get('events', []):
                if event.get('scope') in self.doc_changes and any(c.get('area') == 'Blank world document' for c in event.get('changes', [])):
                    self.doc_changes[event['scope']].append(event['date'])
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
        eng = engine_in(text)
        if eng:
            meta['engine'] = eng
        br = branch_in(text) if kind in ('tested', 'patch', 'validator') else None
        if br:
            meta['branch'] = br
        undated = kind == 'tested' and not meta.get('date') and doc and str(doc.get('tested') or 'none') != 'none'
        if kind in ('validator', 'official') and not meta.get('date'):
            meta['date'] = (self.site.branches[b]['last_checked'] or '')[:10] or None
        if kind in ('validator', 'official'):
            meta.setdefault('branch', b)
        c = {'page': page.path if page else None, 'item': item, 'section': section, 'text': plain(text)[:1200], 'evidence': kind,
             'date': meta.get('date'), 'branch': meta.get('branch'), 'engine': meta.get('engine'), 'retest_due': False}
        if undated:  # the line names no date: say when the item was last tested, without claiming this line was
            c['item_last_tested'] = str(doc.get('tested'))
        if kind == 'tested':
            c['retest_due'] = self.retest_due(c)
        if page is not None:  # the bible tags claims again without adding them to the ledger twice
            self.claims.append(c)
        return c

    def retest_due(self, c):
        br = c.get('branch') or 'prod'
        current = self.current.get(br, {}).get('heroesVersion')
        if c.get('engine') and current and int(c['engine'][1:]) < int(current):
            return True
        if c.get('date'):
            return any(changed > c['date'] for changed in self.doc_changes.get(br, []))
        return False

    def badge_html(self, c):
        label, css = EVIDENCE[c['evidence']][:2]
        bits = []
        if c['evidence'] == 'tested':
            bits = [x for x in (c.get('branch'), c.get('engine')) if x]
        if c.get('date') and c['evidence'] in ('tested', 'validator', 'patch'):
            bits.append(c['date'])
        title = EVIDENCE[c['evidence']][3]
        if c.get('item_last_tested'):
            title += ' This line names no date; the item was last tested ' + c['item_last_tested'] + '.'
        out = '<span class="badge ev %s" title="%s">%s</span>' % (css, esc(title), esc(label + (' · ' + ' '.join(bits) if bits else '')))
        if c.get('retest_due'):
            out += '<span class="badge ev warn" title="The engine or document version on this branch changed after this test.">Retest due</span>'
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
            out.append('<span class="badge warn">Retest due × %d</span>' % due)
        return '<div class="page-meta ev-summary">' + ''.join(out) + extra + '</div>'

    def freshness(self, b, claims):
        doc = self.current[b]
        dated = [c['date'] for c in claims if c.get('date')]
        counts = [(k, sum(1 for c in claims if c['evidence'] == k)) for k in ORDER]
        parts = ', '.join('%d %s' % (n, EVIDENCE[k][0].split(' —')[0].lower()) for k, n in counts if n)
        due = sum(1 for c in claims if c.get('retest_due'))
        text = ('All claims on this page were checked against %s V%s rev %s (built %s). Newest evidence: %s. %d claims: %s.%s'
                % (b, doc['heroesVersion'], doc['compatibilityRevision'], self.H.BUILT, max(dated) if dated else 'none dated', len(claims), parts,
                   (' %d %s due for a retest because the engine changed since.' % (due, 'is' if due == 1 else 'are')) if due else ''))
        return '<p class="freshness">' + esc(text) + ' ' + self.H.link('evidence.html', 'How we verify', self.page_path) + '</p>'

    def field_table(self, page, rows, label='Fields'):
        """rows: dicts name/type/allowed/required/default/meaning. Each row gets a stable id and a copy-link."""
        headers = ['Field', 'Type', 'Allowed values', 'Required', 'Default', 'What it does']
        body, ids = [], []
        for r in rows:
            anchor = self.H.field_id(page, 'f-', r['name'])
            ids.append(anchor)
            body.append([self.H.field_cell(anchor, r['name']), esc(r.get('type') or '—'), r.get('allowed') or '<span class="muted">—</span>',
                         r.get('required') or '<span class="muted">unknown</span>', r.get('default') or '<span class="muted">—</span>',
                         r.get('meaning') or '<span class="muted">No note yet.</span>'])
        return self.H.table(headers, body, label, ids)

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
                    for n in names:
                        notes.setdefault(n.strip(), {'type': row.get('type', ''), 'required': row.get('required', row.get('req', '')),
                                                     'meaning': (renderer.inline(meaning) if renderer else plain(meaning)) if meaning else ''})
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
            k = classify(text) or 'untested'
            if k == 'untested':
                k = 'official' if re.search(r'openapi|agent guide|official', text, re.I) else 'survey' if 'survey' in text.lower() else 'tested'
            c = {'evidence': k, 'date': max(dates_in(text)) if dates_in(text) else None, 'branch': branch_in(text) if k == 'tested' else None,
                 'engine': engine_in(text), 'retest_due': False}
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
        what, _ = self.claim_blocks(page, name, 'What it is', doc['parts'].get('What it is', ''), b, doc, default='official')
        where, _ = self.claim_blocks(page, name, 'Where it lives', doc['parts'].get('Where it lives', ''), b, doc, default='official')
        self._marker = len(page.parts)
        page.add('')  # placeholder for the summary and freshness line, filled in by record_tail
        page.h('What it is', 'what-it-is')
        page.add(what + ('<h3 id="where-it-lives">Where it lives</h3>' + where if where else ''))
        return doc

    def record_behavior(self, page, b, name, folder='components'):
        doc = self.doc(folder, name)
        if not doc:
            return
        shape = re.sub(r'(?m)^\|.*\n?', '', doc['parts'].get('Shape', ''))
        html_, _ = self.claim_blocks(page, name, 'Shape', shape, b, doc, default='validator')
        self.section(page, 'Shape notes', 'shape-notes', html_)
        for title, anchor in (('How it works in play', 'in-play'), ('Pitfalls', 'pitfalls')):
            html_, _ = self.claim_blocks(page, name, title, doc['parts'].get(title, ''), b, doc)
            self.section(page, title, anchor, html_)

    def record_tail(self, page, b, name, folder='components'):
        doc = self.doc(folder, name)
        if not doc:
            return
        html_, _ = self.claim_blocks(page, name, 'Branch notes', doc['parts'].get('Branch notes', ''), b, doc, default='validator')
        self.section(page, 'Branch notes', 'branch-notes', html_)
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
        rows = []
        for n in names:
            seen = survey.get(n, {})
            values = next((v for k, v in enums.items() if k.split('.')[-1] == n), None)
            note = notes.get(n, {})
            kind = ', '.join(seen.get('types') or []) or plain(note.get('type', ''))
            rows.append({'name': n, 'type': kind, 'allowed': ' '.join('<code>' + esc(v) + '</code>' for v in values) if values else '',
                         'required': self.H.badge('Required', 'required') if n in req else code_spans(plain(note.get('required', ''))) or
                         '<span class="muted">' + ('optional (seen in %s records)' % format(seen['count'], ',') if seen else 'not required by the probe') + '</span>',
                         'meaning': note.get('meaning', '')})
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
                       self.H.table(['Limit', 'What', 'Draft', 'Publish', 'Code', 'Validator message'], rows, b + ' limits', ids))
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
                 '(from ' + page.a('history.html', 'Field history') + ' and the blank world), the claim shows <span class="badge warn">Retest due</span> until it is run again. '
                 'Validator facts are rechecked on every refresh. Each reference page has a freshness line naming the version it was checked against.</p><ul>' + lines + '</ul>')
        due = [c for c in claims if c.get('retest_due') and c.get('page')]
        page.h('Claims due for a retest', 'retest-due')
        if due:
            seen, items = set(), []
            for c in due:
                key = (c['item'], c['text'][:80])
                if key in seen:
                    continue
                seen.add(key)
                items.append('<li>' + page.a(c['page'], c['item']) + ' <span class="small muted">' + esc(c['section']) + '</span> ' + self.badge_html(c) +
                             '<p>' + esc(c['text'][:220] + ('…' if len(c['text']) > 220 else '')) + '</p></li>')
            page.add('<p>' + str(len(items)) + ' distinct claims, newest test first in each item.</p><ul class="entry-list">' + ''.join(items[:200]) + '</ul>')
        else:
            page.add('<p class="empty">No claim is due for a retest.</p>')
        page.h('The ledger', 'ledger')
        by_branch = ''.join('<li>' + esc(b) + ': ' + format(sum(1 for c in claims if c.get('page', '') and c['page'].startswith(b + '/')), ',') + ' claims on branch pages</li>' for b in BRANCHES)
        page.add('<p>' + page.a('api/claims.json', 'api/claims.json') + ' lists every claim on the reference pages and article evidence lists: the page, the text, '
                 'its evidence kind, date, branch and engine version, and whether a retest is due. ' + format(len(claims), ',') + ' claims in this build.</p><ul>' + by_branch + '</ul>')
        page.h('Report a mistake', 'report')
        page.add('<p>Every page has a “Report a mistake” link that opens a public issue with the page address. Tell us what is wrong and how you know: '
                 'a patch note, a validator message or a test.</p>')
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


def drop_examples(md, shown):
    """Remove ```json blocks that repeat an example already shown (the notes often quote the probe's own example)."""
    def same(m):
        try:
            return '' if json.loads(m.group(2)) in shown else m.group(0)
        except ValueError:
            return m.group(0)
    return re.sub(r'(?ms)^(```json)\n(.*?)\n```', same, md)
