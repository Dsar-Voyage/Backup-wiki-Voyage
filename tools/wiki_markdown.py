"""Small, escaped Markdown renderer and explicit front-matter subset. No raw HTML."""
import ast
import html
import re
from urllib.parse import urlsplit, unquote
from wiki_common import slug, public_text


def esc(value):
    return html.escape(public_text(value), quote=True)


def safe_url(url):
    url = html.unescape(url).strip()
    parsed = urlsplit(url)
    decoded = unquote(url)
    if (parsed.scheme.lower() not in ('', 'https', 'http', 'mailto') or url.startswith(('/', '\\'))
            or '\\' in decoded or any(ord(c) < 32 for c in decoded)):
        return None
    return url


def uncomment(value):
    quote, escaped = None, False
    for i, char in enumerate(value):
        if escaped:
            escaped = False
        elif char == '\\' and quote:
            escaped = True
        elif char in ('"', "'"):
            if quote == char:
                quote = None
            elif quote is None:
                quote = char
        elif char == '#' and quote is None and (i == 0 or value[i - 1].isspace()):
            return value[:i].strip()
    return value.strip()


def scalar(value):
    value = uncomment(value)
    if value.startswith('[') and value.endswith(']'):
        # Handles quoted commas without requiring YAML or permissive eval.
        pieces = re.split(r''',(?=(?:[^"']|"[^"]*"|'[^']*')*$)''', value[1:-1])
        return [scalar(x.strip()) for x in pieces if x.strip()]
    if value.startswith(('"', "'")):
        try:
            return ast.literal_eval(value)
        except (ValueError, SyntaxError):
            raise ValueError('Invalid quoted front-matter value: ' + value)
    return value


def front_matter(text):
    lines = text.lstrip('\ufeff').splitlines()
    if not lines or lines[0].strip() != '---':
        raise ValueError('Article needs --- front matter')
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == '---'), None)
    if end is None:
        raise ValueError('Unclosed front matter')
    meta, current = {}, None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        item = re.match(r'^\s*-\s+(.*)', line)
        if item and current:
            if not isinstance(meta[current], list):
                raise ValueError('List item following a scalar: ' + current)
            meta[current].append(scalar(item[1]))
            continue
        pair = re.match(r'^([\w-]+):\s*(.*)$', line)
        if not pair:
            raise ValueError('Unsupported front-matter line: ' + line)
        current = pair[1]
        meta[current] = scalar(pair[2]) if uncomment(pair[2]) else []
    for key in ('title', 'section', 'branches', 'verified', 'evidence', 'summary'):
        if key not in meta:
            raise ValueError('Missing front-matter key: ' + key)
    if meta['section'] not in ('guides', 'engine', 'reference'):
        raise ValueError('Unknown article section')
    if not isinstance(meta['branches'], list) or not meta['branches'] or set(meta['branches']) - {'prod', 'beta', 'alpha'}:
        raise ValueError('branches must be a nonempty list of prod, beta, alpha')
    if not isinstance(meta['evidence'], list):
        raise ValueError('evidence must be a list')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(meta['verified'])):
        raise ValueError('verified must be YYYY-MM-DD')
    if 'order' in meta and not re.fullmatch(r'-?\d{1,6}', str(meta['order'])):
        raise ValueError('order must be a whole number (reading order within the section)')
    return meta, '\n'.join(lines[end + 1:]).strip()


def code_block(text, language=''):
    return ('<div class="code-block"><div class="code-toolbar"><span>' + esc(language or 'text') +
            '</span><button type="button" class="copy-code js-only" aria-label="Copy code">Copy</button></div>' +
            '<pre tabindex="0" role="group" aria-label="' + esc((language or 'text') + ' code') + '"><code>' + esc(text) + '</code></pre></div>')


# Inline evidence pills ([[Label ...]]): label -> badge class, matching the evidence kinds in reference.py.
EVIDENCE_PILLS = {'Tested in play': 'verified', 'Validator': 'verified', 'Official docs': '', 'Patch note': 'warn',
                  'Field survey': '', 'Not yet tested': 'warn'}


class Markdown:
    def __init__(self, link_resolver=None):
        self.link_resolver = link_resolver or (lambda x: x)
        self.headings = []
        self.ids = {}

    def inline(self, source):
        tokens, originals = [], []

        def hold(value, original=None):
            tokens.append(value)
            originals.append(original)
            return '\x00%d\x00' % (len(tokens) - 1)

        source = source.replace('\x00', '')
        source = re.sub(r'(`+)(.+?)\1(?!`)', lambda m: hold('<code>' + esc(m[2]) + '</code>', m[0]), source)
        source = re.sub(r'\\([\\`*{}\[\]()#+.!_|>~-])', lambda m: hold(esc(m[1]), m[0]), source)
        # [[Validator · 2026-12-09]] becomes an evidence pill; the label must start with one of the ledger's evidence kinds.
        source = re.sub(r'\[\[((' + '|'.join(EVIDENCE_PILLS) + r')\b[^\[\]\n]*)\]\]',
                        lambda m: hold('<span class="' + ' '.join(x for x in ('badge', 'ev', EVIDENCE_PILLS[m[2]]) if x) + '">' + esc(m[1]) + '</span>', m[0]),
                        source)
        # Image syntax becomes an explicit link, never a remote runtime fetch.
        pattern = r'!?\[([^\]\n]+)\]\(((?:[^\s()]|\([^()]*\))+)(?:\s+"[^"]*")?\)'

        def link(match):
            target = safe_url(match[2])
            if target is None:
                return hold(esc(match[1]))
            target = safe_url(self.link_resolver(target))
            if target is None:
                return hold(esc(match[1]))
            label_source = re.sub(r'\x00(\d+)\x00', lambda m: originals[int(m[1])] or '', match[1])
            label = self.inline(label_source)
            return hold('<a href="' + esc(target) + '">' + label + '</a>')

        source = re.sub(pattern, link, source)
        source = esc(source)
        source = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', source)
        source = re.sub(r'__(?=\S)(.+?)(?<=\S)__', r'<strong>\1</strong>', source)
        source = re.sub(r'(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)', r'<em>\1</em>', source)
        source = re.sub(r'(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)', r'<em>\1</em>', source)
        for _ in range(2):
            source = re.sub(r'\x00(\d+)\x00', lambda m: tokens[int(m[1])], source)
        return source

    @staticmethod
    def cells(line):
        # Code spans can contain pipes; escaped pipes also stay in their cell.
        cells, current, fence = [], [], 0
        for part in re.split(r'(`+|\\\||\|)', line.strip().strip('|')):
            if part.startswith('`'):
                fence = 0 if fence == len(part) else len(part) if not fence else fence
            if part == '|' and not fence:
                cells.append(''.join(current).strip())
                current = []
            else:
                current.append(part)
        cells.append(''.join(current).strip())
        return cells

    def render(self, source):
        lines, out, i = source.splitlines(), [], 0
        list_re = re.compile(r'^(\s*)([-+*]|\d+[.)])\s+(.*)$')

        def starts(line):
            return bool(re.match(r'^\s*(?:#{1,6}\s|`{3,}|~{3,}|>|[-+*]\s|\d+[.)]\s|:::)', line))

        while i < len(lines):
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            # ":::details Summary" ... ":::" becomes a collapsed disclosure (escaped Markdown inside, no raw HTML).
            box = re.match(r'^\s*:::\s*details\s+(.+?)\s*$', line)
            if box:
                inner, i = [], i + 1
                while i < len(lines) and not re.match(r'^\s*:::\s*$', lines[i]):
                    inner.append(lines[i])
                    i += 1
                out.append('<details class="disclosure"><summary>' + self.inline(box[1]) + '</summary>' +
                           self.render('\n'.join(inner)) + '</details>')
                i += 1
                continue
            fence = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
            if fence:
                content, i = [], i + 1
                while i < len(lines) and not re.match(r'^\s*' + re.escape(fence[1][0]) + '{' + str(len(fence[1])) + r',}\s*$', lines[i]):
                    content.append(lines[i])
                    i += 1
                out.append(code_block('\n'.join(content), fence[2].strip()))
                i += 1
                continue
            heading = re.match(r'^(#{1,6})\s+(.+?)\s*#*$', line)
            if heading:
                label = re.sub(r'[`*_]', '', heading[2])
                base = slug(label)
                self.ids[base] = self.ids.get(base, 0) + 1
                anchor = base + ('-' + str(self.ids[base]) if self.ids[base] > 1 else '')
                level = max(2, len(heading[1]))
                self.headings.append((anchor, label))
                out.append('<h%d id="%s">%s</h%d>' % (level, esc(anchor), self.inline(heading[2]), level))
                i += 1
                continue
            if line.lstrip().startswith('>'):
                quoted = []
                while i < len(lines) and lines[i].lstrip().startswith('>'):
                    quoted.append(re.sub(r'^\s*> ?', '', lines[i]))
                    i += 1
                warning = quoted and re.match(r'\*\*Warning\b', quoted[0], re.I)
                out.append('<blockquote class="callout ' + ('warning' if warning else 'note') + '">' + self.render('\n'.join(quoted)) + '</blockquote>')
                continue
            item = list_re.match(line)
            if item:
                ordered, indent = item[2][0].isdigit(), len(item[1])
                tag = 'ol' if ordered else 'ul'
                start = ' start="%s"' % re.match(r'\d+', item[2])[0] if ordered else ''
                items = []
                while i < len(lines):
                    match = list_re.match(lines[i])
                    if not match or len(match[1]) != indent or match[2][0].isdigit() != ordered:
                        break
                    inner, offset = [match[3]], len(match[1]) + len(match[2]) + 1
                    i += 1
                    while i < len(lines):
                        if not lines[i].strip():
                            if i + 1 < len(lines) and len(lines[i + 1]) - len(lines[i + 1].lstrip()) > indent:
                                inner.append('')
                                i += 1
                                continue
                            break
                        if len(lines[i]) - len(lines[i].lstrip()) <= indent:
                            break
                        inner.append(lines[i][min(offset, len(lines[i]) - len(lines[i].lstrip())):])
                        i += 1
                    items.append('<li>' + self.render('\n'.join(inner)) + '</li>')
                    if i < len(lines) and not lines[i].strip() and i + 1 < len(lines) and list_re.match(lines[i + 1]):
                        i += 1
                out.append('<' + tag + start + '>' + ''.join(items) + '</' + tag + '>')
                continue
            if i + 1 < len(lines) and '|' in line and all(re.fullmatch(r':?-{3,}:?', c) for c in self.cells(lines[i + 1])):
                heads = self.cells(line)
                out.append('<div class="table-wrap" tabindex="0" role="region" aria-label="Article table"><table><thead><tr>' + ''.join('<th scope="col">' + self.inline(c) + '</th>' for c in heads) + '</tr></thead><tbody>')
                i += 2
                while i < len(lines) and '|' in lines[i] and lines[i].strip():
                    row = (self.cells(lines[i]) + [''] * len(heads))[:len(heads)]
                    labels = [re.sub(r'[`*_]', '', h).strip() for h in heads]
                    out.append('<tr>' + ''.join('<td data-label="' + esc(lab) + '">' + self.inline(c) + '</td>' for lab, c in zip(labels, row)) + '</tr>')
                    i += 1
                out.append('</tbody></table></div>')
                continue
            para = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not starts(lines[i]):
                if i + 1 < len(lines) and '|' in lines[i] and all(re.fullmatch(r':?-{3,}:?', c) for c in self.cells(lines[i + 1])):
                    break
                para.append(lines[i].strip())
                i += 1
            out.append('<p>' + self.inline(' '.join(para)) + '</p>')
        return '\n'.join(out)
