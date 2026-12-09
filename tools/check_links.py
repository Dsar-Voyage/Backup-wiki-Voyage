"""Check static HTML, fragments, assets and machine-readable links without a server."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from wiki_common import ROOT


class Document(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids, self.duplicates, self.resources = [], set(), [], []
        self.h1_count = 0
        self.base = None  # <base href>: only the 404 page has one (the site root), and it is not a link

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            if attrs['id'] in self.ids:
                self.duplicates.append(attrs['id'])
            self.ids.add(attrs['id'])
        if tag == 'h1':
            self.h1_count += 1
        if tag == 'base':
            self.base = attrs.get('href')
            return
        # rel=canonical and rel=alternate name an address; they do not load anything at runtime.
        rels = set((attrs.get('rel') or '').split())
        for key in ('href', 'src', 'action', 'poster'):
            if key in attrs:
                self.links.append(attrs[key])
                if key == 'src' or (tag == 'link' and not rels & {'canonical', 'alternate'}):
                    self.resources.append(attrs[key])


def check(root):
    root = root.resolve()
    errors, documents, checked = [], {}, 0
    for path in sorted(root.rglob('*.html')):
        doc = Document()
        doc.feed(path.read_text(encoding='utf-8'))
        documents[path] = doc
        errors.extend('%s: duplicate id %s' % (path.relative_to(root), anchor) for anchor in doc.duplicates)
        if doc.h1_count != 1:
            errors.append('%s: expected one h1, got %d' % (path.relative_to(root), doc.h1_count))

    def inspect(source, href, base=None):
        nonlocal checked
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc:
            if parsed.scheme not in ('http', 'https', 'mailto', 'tel'):
                errors.append('%s: unsafe URL scheme %s' % (source.relative_to(root), parsed.scheme))
            return
        checked += 1
        if href.startswith(('/', '\\')) or '\\' in href:
            errors.append('%s: internal URL must be relative: %s' % (source.relative_to(root), href))
            return
        target = ((base or source.parent) / unquote(parsed.path)).resolve() if parsed.path else source
        if not target.is_relative_to(root):
            errors.append('%s: link escapes docs/: %s' % (source.relative_to(root), href))
            return
        if target.is_dir():
            target = target / 'index.html'
        if not target.is_file():
            errors.append('%s: missing target: %s' % (source.relative_to(root), href))
        elif parsed.fragment and target.suffix == '.html':
            if target not in documents or unquote(parsed.fragment) not in documents[target].ids:
                errors.append('%s: missing anchor: %s' % (source.relative_to(root), href))

    for path, doc in documents.items():
        if doc.base is not None and (path.parent != root or not doc.base.endswith('/')):
            errors.append('%s: <base> is only allowed on a root page and must point at the site root' % path.relative_to(root))
        for href in doc.links:
            inspect(path, href)
        for resource in doc.resources:
            url = urlsplit(resource)
            if url.scheme and url.hostname not in ('fonts.googleapis.com', 'fonts.gstatic.com'):
                errors.append('%s: external runtime resource: %s' % (path.relative_to(root), resource))
        for match in re.finditer(r'data-branch-links="([^"]+)"', path.read_text(encoding='utf-8')):
            import html
            for href in json.loads(html.unescape(match[1])).values():
                inspect(path, href, root)
    for path in root.rglob('*.css'):
        for target in re.findall(r'url\([\s\"\']*([^\)\"\']+)', path.read_text(encoding='utf-8')):
            parsed = urlsplit(target)
            if parsed.scheme == 'data':
                if not target.startswith('data:image/svg+xml,'):
                    errors.append('Unexpected CSS data URI: ' + target[:40])
            elif parsed.scheme:
                if parsed.hostname not in ('fonts.googleapis.com', 'fonts.gstatic.com'):
                    errors.append('Disallowed CSS runtime host: ' + str(parsed.hostname))
            else:
                inspect(path, target)
    for path in root.rglob('*.json'):
        try:
            data = json.loads(path.read_text(encoding='utf-8'))
        except ValueError as error:
            errors.append('%s: invalid JSON: %s' % (path.relative_to(root), error))
            continue
        if path.name == 'search-index.json':
            for entry in data:
                inspect(path, entry['url'], root)
        elif isinstance(data, dict) and path.parent.name in ('prod', 'beta', 'alpha') and path.name == 'index.json':
            for group in ('records', 'settings', 'links', 'examples', 'start', 'conditions', 'effects', 'articles'):
                for target in (data.get(group) or {}).values():
                    if isinstance(target, str):
                        inspect(path, target)
            if isinstance(data.get('limits'), str):
                inspect(path, data['limits'])
        elif isinstance(data, dict) and path.parent.name in ('records', 'settings'):
            for target in data.get('links', {}).values():
                inspect(path, target)
    # Machine Markdown: every relative link in api/**/*.md must resolve inside docs/ (external links are not fetched;
    # code blocks and inline code are skipped).
    for path in sorted((root / 'api').rglob('*.md')) if (root / 'api').is_dir() else []:
        fence = False
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.lstrip().startswith(('```', '~~~')):
                fence = not fence
                continue
            if fence:
                continue
            for match in re.finditer(r'(?<!!)\[(?:[^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)', re.sub(r'`[^`]*`', '', line)):
                href = match[1]
                if href.startswith('#') or href.startswith('<'):
                    continue
                inspect(path, href)
    for path in root.rglob('*'):
        if path.is_file():
            if 'local' in path.relative_to(root).parts:
                errors.append('Private directory name in output: ' + str(path.relative_to(root)))
            if b'sk-voyage' in path.read_bytes().lower():
                errors.append('Forbidden API-key prefix in output: ' + str(path.relative_to(root)))
    if not (root / '.nojekyll').is_file():
        errors.append('Missing .nojekyll')
    return errors, len(documents), checked


def main():
    errors, pages, links = check(ROOT / 'docs')
    for error in errors:
        print(error)
    print('%d HTML pages; %d internal links checked; %d broken links or validation errors.' % (pages, links, len(errors)))
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
