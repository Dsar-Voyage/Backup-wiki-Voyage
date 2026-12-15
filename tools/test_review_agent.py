#!/usr/bin/env python3
"""Checks for the agent-review fixes (2026-12-09), run against the built docs/ folder.

python -m unittest test_review_agent   (from tools/, after a build)

- schema.json accepts each branch's blank world (skeleton.json) and its validated starter world;
- the lite bible stays under 60,000 characters with its sections numbered 1..N without gaps;
- no evidence tag pairs prod with v39 before production moved to v39 (2026-12-15);
- every relative link in docs/api/**/*.md resolves;
- index.json lists limits, the full starter world, Order and Template;
- each llms.txt has step 0 and file sizes."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
API = DOCS / 'api'
BRANCHES = ('prod', 'beta', 'alpha')
LITE_LIMIT = 60000


def schema_errors(schema, value, root=None, path='$'):
    """A small JSON Schema check: type, const, enum, pattern, maxProperties, required, properties,
    additionalProperties, items, anyOf, $ref. Enough for the wiki's world schema (jsonschema is not installed)."""
    root = root or schema
    if '$ref' in schema:
        node = root
        for part in schema['$ref'][2:].split('/'):
            node = node[part]
        return schema_errors(node, value, root, path)
    types = {'object': dict, 'array': list, 'string': str, 'boolean': bool, 'null': type(None)}
    allowed = schema.get('type')
    if allowed:
        ok = any((isinstance(value, (int, float)) and not isinstance(value, bool) and (t == 'number' or float(value).is_integer()))
                 if t in ('number', 'integer') else isinstance(value, types[t])
                 for t in (allowed if isinstance(allowed, list) else [allowed]))
        if not ok:
            return [path + ': expected ' + str(allowed)]
    if 'const' in schema and value != schema['const']:
        return [path + ': not ' + str(schema['const'])]
    if 'enum' in schema and value not in schema['enum']:
        return [path + ': ' + repr(value)[:60] + ' not in enum']
    if 'pattern' in schema and isinstance(value, str) and not re.search(schema['pattern'], value):
        return [path + ': ' + repr(value)[:60] + ' does not match ' + schema['pattern']]
    if 'anyOf' in schema and not any(not schema_errors(s, value, root, path) for s in schema['anyOf']):
        return [path + ': ' + repr(value)[:60] + ' matches no anyOf branch']
    errors = []
    if isinstance(value, dict):
        if 'maxProperties' in schema and len(value) > schema['maxProperties']:
            errors.append(path + ': more than %d properties' % schema['maxProperties'])
        errors += [path + '.' + k + ': required' for k in schema.get('required', []) if k not in value]
        for k, v in value.items():
            sub = schema.get('properties', {}).get(k, schema.get('additionalProperties'))
            if sub is False:
                errors.append(path + '.' + k + ': not allowed')
            elif isinstance(sub, dict):
                errors += schema_errors(sub, v, root, path + '.' + k)
    if isinstance(value, list) and isinstance(schema.get('items'), dict):
        for i, v in enumerate(value):
            errors += schema_errors(schema['items'], v, root, path + '[%d]' % i)
    return errors


def read(path):
    return path.read_text(encoding='utf-8')


def load(path):
    return json.loads(read(path))


@unittest.skipUnless(API.is_dir(), 'build the site first')
class SchemaTests(unittest.TestCase):
    def test_schema_accepts_blank_and_starter_worlds(self):
        for b in BRANCHES:
            schema = load(API / b / 'schema.json')
            self.assertEqual(schema_errors(schema, load(API / b / 'skeleton.json')), [], b + ' skeleton')
            starter = API / b / 'examples' / 'starter-world.json'
            if starter.exists():
                world = {'shortId': 'AbCd1234', 'title': 'Starter', 'initialGameState': load(starter)['initialGameState']}
                self.assertEqual(schema_errors(schema, world), [], b + ' starter world')

    def test_id_pattern_takes_new_keys_and_stock_ids_only(self):
        schema = load(API / 'prod' / 'schema.json')
        entity = schema['$defs']['entity']
        ok = {'id': 'AbCd1234', 'components': {}}
        self.assertEqual(schema_errors(entity, ok, schema), [])
        self.assertEqual(schema_errors(entity, {'id': 'health', 'components': {}}, schema), [])
        self.assertTrue(schema_errors(entity, {'id': 'my-long-record-key', 'components': {}}, schema))

    def test_template_is_an_empty_object_and_its_rule_is_stated(self):
        for b in BRANCHES:
            schema = load(API / b / 'schema.json')
            template = schema['$defs']['entity']['properties']['components']['properties']['Template']
            self.assertEqual(template.get('type'), 'object', b)
            self.assertIn('Template', schema['description'])
            self.assertNotIn('server adds', json.dumps(schema).lower(), b)


@unittest.skipUnless(API.is_dir(), 'build the site first')
class LiteBibleTests(unittest.TestCase):
    def test_lite_is_under_the_limit_with_contiguous_sections(self):
        for b in BRANCHES:
            text = read(API / b / 'voyage-bible-lite.md')
            self.assertLessEqual(len(text), LITE_LIMIT, b)
            numbers = [int(n) for n in re.findall(r'^## (\d+)\. ', text, re.M)]
            self.assertTrue(numbers, b)
            self.assertEqual(numbers, list(range(1, len(numbers) + 1)), b)

    def test_full_bible_sections_are_contiguous(self):
        for b in BRANCHES:
            numbers = [int(n) for n in re.findall(r'^## (\d+)\. ', read(API / b / 'voyage-bible.md'), re.M)]
            self.assertEqual(numbers, list(range(1, len(numbers) + 1)), b)

    def test_lite_has_step_zero_and_the_template_rule(self):
        for b in BRANCHES:
            text = read(API / b / 'voyage-bible-lite.md')
            self.assertRegex(text, r'(?m)^0\. ', b)
            self.assertIn('"Template": {}', text, b)


@unittest.skipUnless(API.is_dir(), 'build the site first')
class EvidenceTagTests(unittest.TestCase):
    def test_no_prod_v39_anywhere(self):
        # beta has been v39 since 2026-12-09 and production since 2026-12-15: a dated prod tag can say v39 only from then on
        bad = re.compile(r'\b(?:prod|production) v39 (\d{4}-\d\d-\d\d)\b', re.I)
        hits = [str(p.relative_to(DOCS)) for p in API.rglob('*') if p.suffix in ('.md', '.json', '.txt')
                and any(d < '2026-12-15' for d in bad.findall(read(p)))]
        self.assertEqual(hits, [])


@unittest.skipUnless(API.is_dir(), 'build the site first')
class MarkdownLinkTests(unittest.TestCase):
    def test_every_relative_link_in_machine_markdown_resolves(self):
        broken = []
        for path in API.rglob('*.md'):
            fence = False
            for line in read(path).splitlines():
                if line.lstrip().startswith(('```', '~~~')):
                    fence = not fence
                    continue
                if fence:
                    continue
                for m in re.finditer(r'(?<!!)\[[^\]]*\]\(([^)\s]+)\)', re.sub(r'`[^`]*`', '', line)):
                    url = urlsplit(m[1])
                    if url.scheme or url.netloc or not url.path:
                        continue
                    target = (path.parent / unquote(url.path)).resolve()
                    if not target.is_file() or DOCS.resolve() not in target.parents:
                        broken.append(str(path.relative_to(DOCS)) + ' -> ' + m[1])
        self.assertEqual(broken, [], '\n'.join(broken[:20]))

    def test_no_raw_library_paths_in_machine_markdown(self):
        raw = re.compile(r"\[\.\./(?:conditions|effects|components|settings|systems)/[^\]]*\]|the library's")
        hits = [str(p.relative_to(DOCS)) for p in API.rglob('*.md') if raw.search(read(p))]
        self.assertEqual(hits, [])


@unittest.skipUnless(API.is_dir(), 'build the site first')
class IndexTests(unittest.TestCase):
    def test_index_lists_limits_starter_world_and_companion_records(self):
        for b in BRANCHES:
            index = load(API / b / 'index.json')
            if (API / b / 'limits.json').exists():
                self.assertEqual(index.get('limits'), 'limits.json', b)
            self.assertEqual(index['start'].get('starter_world_full'), 'examples/starter-world.json', b)
            for name in ('Order', 'Template'):
                self.assertIn(name, index['records'], b)
                self.assertTrue((API / b / index['records'][name]).is_file(), b + ' ' + name)
            self.assertIn('validation_note', index)
            for kind in ('conditions', 'effects'):
                self.assertIsInstance(index['untested_trigger_types'][kind], list)
                self.assertFalse(set(index['untested_trigger_types'][kind]) & set(index[kind]), b + ' ' + kind)
            for path in (index.get('examples') or {}).values():
                self.assertTrue((API / b / path).is_file(), b + ' ' + path)


@unittest.skipUnless(API.is_dir(), 'build the site first')
class LlmsTests(unittest.TestCase):
    def test_llms_files_have_step_zero_and_sizes(self):
        for path in [DOCS / 'llms.txt'] + [API / b / 'llms.txt' for b in BRANCHES]:
            text = read(path)
            self.assertRegex(text, r'(?m)^0\. ', path)
            self.assertIn('## New world (step 0)', text, path)
            self.assertRegex(text, r'voyage-bible-lite\.md \([\d,]+ bytes, [\d,]+ KB\)', path)
            self.assertIn('POST /worlds', text, path)
            self.assertIn('not documented', text, path)


if __name__ == '__main__':
    unittest.main()
