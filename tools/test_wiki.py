"""Regression tests for source interpretation, Markdown safety and generated links."""
import json
import re
import tempfile
import unittest
from pathlib import Path

from wiki_common import guide_sections, operations, required_issues, public_text, ROOT
from wiki_markdown import Markdown, front_matter, safe_url
from diff_branches import changes, named_diff, guide_diff
from build_site import relative, Site, Page
from check_links import check


class ComparisonTests(unittest.TestCase):
    def test_missing_is_not_null_and_bool_is_not_number(self):
        result = changes({'n': None, 'b': True}, {'b': 1, 'added': None})
        indexed = {x['path']: x for x in result}
        self.assertFalse(indexed['$.n']['after_exists'])
        self.assertFalse(indexed['$.added']['before_exists'])
        self.assertEqual(indexed['$.b']['kind'], 'changed')
        self.assertTrue(changes({'flag': True}, {'flag': 1}))

    def test_nested_arrays_and_schema_changes(self):
        diff = named_diff({'Thing': {'properties': {'x': {'type': 'string'}}}},
                          {'Thing': {'properties': {'x': {'type': 'number'}}}, 'New': {}})
        self.assertEqual(diff['changed'][0]['changes'][0]['path'], '$.properties.x.type')
        self.assertEqual(diff['added'][0]['name'], 'New')
        self.assertEqual(changes([1, 2], [2, 1])[0]['after'], [2, 1])

    def test_inherited_parameters_are_resolved_and_overridden(self):
        spec = {'components': {'parameters': {'id': {'in': 'path', 'name': 'id', 'required': True}}},
                'paths': {'/x/{id}': {'parameters': [{'$ref': '#/components/parameters/id'}],
                                     'get': {'parameters': [{'in': 'query', 'name': 'q'}]},
                                     'post': {'parameters': [{'in': 'path', 'name': 'id', 'description': 'override'}]}}}}
        ops = operations(spec)
        self.assertEqual(len(ops['GET /x/{id}']['parameters']), 2)
        self.assertEqual(ops['POST /x/{id}']['parameters'][0]['description'], 'override')

    def test_guide_fences_and_short_diffs(self):
        before = guide_sections('# Guide\n## One\n```md\n## Fake\n```\n## Two\nold')
        after = guide_sections('# Guide\n## One\n```md\n## Fake\n```\n## Two\n' + '\n'.join('new ' + str(x) for x in range(100)))
        self.assertEqual(len(before), 3)
        result = guide_diff(before, after, 'prod', 'alpha')
        self.assertEqual(len(result), 1)
        self.assertTrue(result[0]['truncated'])
        self.assertLessEqual(len(result[0]['hunk'].splitlines()), 32)

    def test_probe_does_not_turn_invariants_into_fields(self):
        field = {'path': '$.entities.x.components.Area.description', 'message': 'got: undefined', 'code': 'invalid'}
        invariant = {'path': '$.entities.x.components.Area', 'message': 'Area needs Location', 'code': 'invariant'}
        baseline = {'path': '$.other', 'message': 'baseline'}
        required, other = required_issues({'errors': [field, invariant, baseline]}, 'Area', {'errors': [baseline]})
        self.assertEqual(required, [field])
        self.assertEqual(other, [invariant])


class MarkdownTests(unittest.TestCase):
    def test_frontmatter_lists_colons_and_comments(self):
        source = '''---
title: "Example: title"
section: engine # comment
branches: [prod, beta, alpha]
verified: 2026-12-03 # date
evidence:
  - "live test: one, two"
  - 'validator: check'
summary: "a # literal"
---
## Body
text'''
        meta, body = front_matter(source)
        self.assertEqual(meta['branches'], ['prod', 'beta', 'alpha'])
        self.assertEqual(meta['evidence'][0], 'live test: one, two')
        self.assertEqual(meta['summary'], 'a # literal')
        self.assertIn('## Body', body)

    def test_features_and_duplicate_anchors(self):
        renderer = Markdown()
        result = renderer.render('''## A
Text **strong** and *emphasis* with `x < 2`.

1. First
   - Child
2. Second

> **Warning**
> Check this.

| Key | Value |
| --- | --- |
| `a|b` | c\\|d |

```js
<script>bad()</script>
```
## A
[Next](next.md#part)
''')
        self.assertIn('<strong>strong</strong>', result)
        self.assertIn('<em>emphasis</em>', result)
        self.assertIn('id="a-2"', result)
        self.assertIn('<ol start="1">', result)
        self.assertIn('callout warning', result)
        self.assertIn('<code>a|b</code>', result)
        self.assertIn('c|d', result)
        self.assertNotIn('<script>', result)
        self.assertIn('href="next.md#part"', result)

    def test_untrusted_markup_and_remote_images(self):
        result = Markdown().render('<img src=x onerror=bad()>\n\n[bad](javascript:alert(1)) ![remote](https://example.com/a.png)')
        self.assertNotIn('<img', result)
        self.assertNotIn('href="javascript', result)
        self.assertNotIn('src=', result.replace('&lt;img src=', ''))
        self.assertIn('href="https://example.com/a.png"', result)
        self.assertIsNone(safe_url('//example.com'))
        self.assertIsNone(safe_url('java%0ascript:bad'))

    def test_code_and_emphasis_in_link_labels(self):
        result = Markdown().render('[**`field`**](#field) and [a\\*b](#escaped)')
        self.assertIn('<a href="#field"><strong><code>field</code></strong></a>', result)
        self.assertIn('<a href="#escaped">a*b</a>', result)

    def test_key_prefix_is_redacted(self):
        self.assertNotIn('sk-voyage', public_text('Example sk-voyage-v1-<token>'))


class OutputTests(unittest.TestCase):
    def test_relative_links_for_project_pages(self):
        self.assertEqual(relative('api/prod/records/Area.json', 'prod/records/Area.html'), '../../api/prod/records/Area.json')
        self.assertEqual(relative('alpha/records/Area.html', 'prod/records/Area.html'), '../../alpha/records/Area.html')

    def test_checker_detects_missing_files_fragments_and_root_urls(self):
        with tempfile.TemporaryDirectory(dir=str(ROOT / 'work')) as tmp:
            root = Path(tmp)
            (root / '.nojekyll').touch()
            (root / 'index.html').write_text('<h1>Test</h1><a href="missing.html">Missing</a><a href="#no">Anchor</a><a href="/absolute">Absolute</a>', encoding='utf-8')
            errors, _, _ = check(root)
            self.assertEqual(len(errors), 3)

    def test_json_tree_escapes_script_and_keeps_paths(self):
        page = Page(None, 'test.html', 'Test')
        result = page.tree({'a/b': {'quote"': '</script><script>alert(1)</script>'}})
        self.assertEqual(result.count('</script>'), 1)
        self.assertIn('\\u003c/script\\u003e', result)
        self.assertIn('data-path="[&quot;a/b&quot;', result)

    def test_article_pipeline_and_source_link_conversion(self):
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        meta = {'title': 'Fixture', 'section': 'engine', 'branches': ['prod'], 'verified': '2026-12-03',
                'summary': 'Test fixture', 'evidence': ['validator: fixture'], 'source': 'source markdown'}
        site.articles = [dict(meta, slug='one', body='## Intro\n[Two](two.md#intro)', source_path='content/one.md', file=(ROOT / 'content/one.md').resolve()),
                         dict(meta, slug='two', body='## Intro\nText', source_path='content/two.md', file=(ROOT / 'content/two.md').resolve())]
        site.planned.update(('articles/one.html', 'articles/two.html'))
        site.articles_pages()
        self.assertIn('href="two.html#intro"', outputs['articles/one.html'])
        self.assertEqual(outputs['api/articles/one.md'], 'source markdown')
        self.assertIn('Verified 2026-12-03', outputs['articles/one.html'])

    def test_missing_probe_is_unknown_and_switcher_falls_back(self):
        site = Site()
        site.branches['alpha']['components'] = {'Transform': site.branches['alpha']['components']['Transform']}
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        site.records('alpha')
        self.assertFalse(outputs['api/alpha/records/Transform.json']['probe_available'])
        self.assertIsNone(outputs['api/alpha/records/Transform.json']['probe'])
        page = outputs['alpha/records/Transform.html']
        self.assertIn('Required fields are unknown', page)
        self.assertIn('href="../../prod/index.html" data-branch-choice="prod"', page)

    def test_tool_pages_feeds_and_creator_marks(self):
        import xml.etree.ElementTree as ET
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        entry = {'id': 'fixture-1', 'posted': '2026-12-05T00:00:00Z', 'edited': '', 'title': 'Fixture notes', 'source_url': '',
                 'body': '## Fixture notes\n\n**Improvements**\n- Studio now shows trigger errors.\n- Settings are reorganized for players.\n- A <b> & "quote".'}
        site.changelog = {b: {'branch': b, 'entries': [entry] if b == 'prod' else []} for b in ('prod', 'beta', 'alpha')}
        site.changelog_pages()
        page = outputs['prod/changelog.html']
        self.assertEqual(page.count('class="for-creators"'), 1)
        self.assertIn('data-creator="1"', page)
        self.assertIn('type="application/atom+xml"', page)
        feed = ET.fromstring(outputs['prod/changelog.xml'])
        ns = '{http://www.w3.org/2005/Atom}'
        self.assertEqual(feed.find(ns + 'entry/' + ns + 'title').text, '[Prod] Fixture notes')
        ET.fromstring(outputs['changelog.xml'])
        site.messages_page()
        codes = {c['code']: c for c in outputs['api/messages.json']['codes']}
        self.assertIn('game-state.invariant.invalid-reference', codes)
        probe_messages = {e['message'] for p in (ROOT / 'sources/prod/probes').glob('*.json')
                          for e in json.loads(p.read_text(encoding='utf-8')).get('errors') or []}
        listed = {m['message'] for c in codes.values() for m in c['messages']}
        self.assertTrue(probe_messages <= listed)
        site.checker_page()
        html_page = outputs['checker.html']
        self.assertEqual(html_page.count('</script>'), 4)  # site.js, the data block, scriptlint.js and checker.js: nothing breaks out
        data = outputs['api/checker.json']
        self.assertEqual(set(data['branches']), {'prod', 'beta', 'alpha'})
        self.assertTrue(any(l['severity'] == 'error' for l in data['branches']['prod']['links']))
        site.compare_page()
        compare_html = outputs['compare.html']
        self.assertIn('assets/compare.js', compare_html)
        blob = re.search(r'id="compare-data">(.*?)</script>', compare_html, flags=re.S).group(1)
        compare_data = json.loads(blob)
        self.assertIsInstance(compare_data['components'], list)
        self.assertTrue(compare_data['sample'])
        required = data['branches']['prod']['required']
        self.assertNotIn('creationTick', [f['field'] for f in required.get('Quest', [])])  # real worlds omit it: not required
        self.assertTrue(all(f['kind'] in ('string', 'number', 'array', 'enum', 'any') for fs in required.values() for f in fs))
        self.assertTrue({'trigger-length', 'one-shot', 'portrait-url', 'storage-keys'} <= set(data['rules']))
        sample_effects = [x for e in data['sample']['initialGameState']['entities'].values()
                          for x in (e['components'].get('TriggerDefinition') or {}).get('effects') or []]
        self.assertTrue(any(x.get('type') == 'npc-portrait' for x in sample_effects))  # the sample shows the portrait check
        # Every page offers a prefilled "report a mistake" issue that carries only the title and address.
        self.assertIn('/issues/new?title=Mistake%20on%3A%20World%20checker', html_page)
        site.examples_page()
        examples = outputs['api/examples.json']['examples']
        self.assertGreaterEqual(len(examples), 5)
        for ex in examples:
            for b, v in ex['branches'].items():
                self.assertTrue(v['draft'] and v['publish'], (ex['slug'], b))
                world = outputs[v['document']]['initialGameState']
                self.assertTrue(set(ex['records']) <= set(world['entities']))
        self.assertIn('download', outputs['examples.html'])

    def test_trigger_reference_tools_and_shapes(self):
        from shapes import parse_shape, example_entry
        shape = parse_shape('(({ operator: ("set" | "toggle") } & Partial<{ value: boolean }>) & { type: "write-boolean", key: string })')
        self.assertEqual(shape['type'], 'write-boolean')
        self.assertEqual([(f['name'], f['kind'], f['optional']) for f in shape['fields']],
                         [('key', 'string', False), ('operator', 'enum', False), ('value', 'boolean', True)])
        self.assertIsNone(parse_shape('({ operator: "set" } & { type: "pla...'))  # cut short: never guessed
        self.assertEqual(example_entry('effects', 'write-boolean', shape), {'type': 'write-boolean', 'key': 'festivalOpened', 'operator': 'set', 'value': True})
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        site.conditions_page()
        conds = outputs['api/conditions.json']
        types = {c['type'] for c in conds['conditions']}
        self.assertTrue({'story', 'party-location', 'read-boolean', 'quest-status', 'npc-health'} <= types)
        self.assertTrue(set(conds['not_condition_types']).isdisjoint(types))
        self.assertTrue(all(c['example_valid'] for c in conds['conditions']))  # every example passed the validator
        self.assertIn('Quest statuses', outputs['conditions.html'])
        site.images_page()
        self.assertEqual(outputs['api/images.json']['branches']['prod']['maxFileSizeBytes'], 5242880)
        self.assertIn('NPC_PORTRAIT', outputs['images.html'])
        site.builder_page()
        builder_html = outputs['builder.html']
        self.assertEqual(builder_html.count('</script>'), 5)  # site.js, data block, scriptlint, script-check, builder
        blob = json.loads(re.search(r'id="builder-data">(.*?)</script>', builder_html, flags=re.S).group(1))
        effects = blob['branches']['prod']['effects']
        self.assertIn('npc-portrait', effects)
        self.assertNotIn('location-move', effects)  # its shape is cut short, so it is left out
        self.assertTrue(all(v['fields'] is not None for vs in effects.values() for v in vs))
        presets = blob['presets']
        self.assertGreaterEqual(len(presets), 5)
        self.assertTrue(all(re.fullmatch(r'ex-[a-z0-9-]+', p['id']) for p in presets))  # plain anchors only
        self.assertTrue(all('<option id="' + p['id'] + '"' in builder_html for p in presets))  # "Open in builder" links resolve
        site.effects_page()
        eff = outputs['api/effects.json']
        etypes = {e['type'] for e in eff['effects']}
        self.assertTrue({'story', 'write-boolean', 'npc-placement', 'player-level', 'win-game'} <= etypes)
        self.assertTrue(set(eff['not_effect_types']).isdisjoint(etypes))
        bad = [e['type'] for e in eff['effects'] if e['example'] and not e['example_valid']]
        self.assertEqual(bad, [])  # every example validates (music-track-set uses the stock family Calm)
        self.assertIn('location-move', outputs['effects.html'])  # shown with its cut-short shape
        site.examples_page()
        self.assertIn('builder.html#ex-', outputs['examples.html'])
        site.script_check_page()
        self.assertIn('assets/script-check.js', outputs['script-check.html'])
        self.assertIn('#1-wrap-every-script-in-a-function', outputs['script-check.html'])

    def test_field_history_is_names_only_and_dated(self):
        from schema_history import fingerprint, diff
        old = fingerprint({'info': {'version': '1'}, 'paths': {'/a': {'get': {}}},
                           'components': {'schemas': {'S': {'type': 'object', 'properties': {'x': {'type': 'string', 'description': 'text'}}}}}})
        new = fingerprint({'info': {'version': '2'}, 'paths': {'/a': {'get': {}}, '/b': {'post': {}}},
                           'components': {'schemas': {'S': {'type': 'object', 'properties': {'y': {'type': 'string'}}},
                                                      'T': {'type': 'object', 'properties': {'z': {'type': 'number'}}}}}})
        changes = {c['area']: c for c in diff(old, new)}
        self.assertEqual(changes['Endpoints']['added'], ['POST /b'])
        self.assertEqual(changes['Schemas']['added'], ['T'])
        self.assertEqual(changes['Schema fields']['added'], ['S.y'])  # T.z is listed with its schema, not on its own
        self.assertEqual(changes['Schema fields']['removed'], ['S.x'])
        self.assertEqual(changes['API version']['to'], '2')
        self.assertNotIn('text', json.dumps(new))  # descriptions are never kept
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        site.history_page()
        events = outputs['api/history.json']['events']
        self.assertEqual(events, sorted(events, key=lambda e: e['date'], reverse=True))
        self.assertEqual({e['scope'] for e in events if e['kind'] == 'baseline'} - {'api-copy'}, {'prod', 'beta', 'alpha'})
        self.assertIn('Field history', outputs['history.html'])
        import xml.etree.ElementTree as ET
        feed = ET.fromstring(outputs['history.xml'])
        entries = feed.findall('{http://www.w3.org/2005/Atom}entry')
        self.assertEqual(len(entries), len([e for e in events if e['kind'] == 'change'][:40]))
        self.assertIn('history.xml', outputs['history.html'])

    def test_changelog_history_newest_first_and_grouped(self):
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)

        def post(n, month, extra=None):
            e = {'id': str(1000 + n), 'posted': '2026-%02d-%02dT12:00:00Z' % (month, n), 'edited': '', 'title': 'Notes %d' % n,
                 'source_url': '', 'body': '-# 2.%d.0\n**Bug Fixes**\n- Fixed thing %d.' % (n, n)}
            e.update(extra or {})
            return e
        shared = post(20, 11, {'also': ['beta']})
        prod = [shared] + [post(n, 10) for n in range(12, 3, -1)]
        site.changelog = {'prod': {'branch': 'prod', 'entries': prod},
                          'beta': {'branch': 'beta', 'entries': [dict(shared, also=['prod'])]},
                          'alpha': {'branch': 'alpha', 'entries': []}}
        site.changelog_pages()
        page = outputs['prod/changelog.html']
        self.assertEqual(page.count('<h2 id="r-'), 6)  # the newest six in full
        self.assertIn('<details class="release-month" id="m-2026-10">', page)
        self.assertIn('<p class="release-version">2.20.0</p>', page)  # subtext version line is its own block
        merged = outputs['changelog.html']
        self.assertEqual(merged.count('id="r-1020"'), 1)  # a post tagged for two branches is listed once
        self.assertIn('rel-prod">[Prod]</span> <span class="rel-tag rel-beta">[Beta]', merged)
        self.assertEqual(outputs['api/changelog.json']['latest'][0]['branches'], ['prod', 'beta'])
        versions = outputs['api/versions.json']['versions']
        self.assertEqual(versions[0]['version'], '2.20')  # grouped by minor version, newest first
        self.assertEqual(versions[0]['prod']['versions'], ['2.20.0'])
        self.assertIn('data-changelog-search=', page)
        self.assertIn('creator-changes.html', outputs)

    def test_text_palette_meets_contrast(self):
        # All small-text roles, including branch links and status badges.
        palettes = [
            {'ground':'f6f4ef','paper':'fffefa','ink':'202622','muted':'5c625c','line':'d8dbd2','soft':'eaece4',
             'link':'0f5c63','tint':'e2efeb','warning':'854800','warn-bg':'fff0d3','required':'a3331d','req-bg':'fce9e2',
             'verified':'25633f','verified-bg':'e4f1e7','violet':'6b3fa0','violet-bg':'eee5fa'},
            {'ground':'171b19','paper':'202522','ink':'edf0e8','muted':'b0b9ad','line':'414a43','soft':'2b342e',
             'link':'90d5ce','tint':'203e3d','warning':'ffd08a','warn-bg':'47351d','required':'ffb49d','req-bg':'4a2922',
             'verified':'a4deb4','verified-bg':'263f2d','violet':'d2b4fc','violet-bg':'3a2d4d'}]
        def luminance(color):
            channels = [int(color[i:i+2],16)/255 for i in (0,2,4)]
            linear = [c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in channels]
            return sum(c*w for c,w in zip(linear,(.2126,.7152,.0722)))
        def contrast(a,b):
            hi,lo = sorted((luminance(a),luminance(b)),reverse=True)
            return (hi+.05)/(lo+.05)
        for palette in palettes:
            for fg,bg in (('ink','ground'),('ink','paper'),('muted','ground'),('muted','paper'),('muted','soft'),
                          ('link','ground'),('link','paper'),('link','tint'),('warning','warn-bg'),('required','req-bg'),
                          ('verified','verified-bg'),('violet','violet-bg')):
                self.assertGreaterEqual(contrast(palette[fg],palette[bg]),4.5,(fg,bg))
        for fg,bg in (('805000','fbedd4'),('6b3fa0','eee5fa'),('f2c473','403421'),('d2b4fc','382b47')):
            self.assertGreaterEqual(contrast(fg,bg),4.5)


class BranchBundleTests(unittest.TestCase):
    def test_every_branch_has_a_validator_proven_starter_and_links(self):
        for b in ('prod', 'beta', 'alpha'):
            ex = ROOT / 'sources' / b / 'examples'
            starter = json.loads((ex / 'starter.json').read_text(encoding='utf-8'))
            for stage in ('draft', 'publish'):
                self.assertIs(starter['validation'][stage]['valid'], True, b + ' ' + stage)
            links = json.loads((ex / 'links.json').read_text(encoding='utf-8'))['links']
            self.assertTrue(any(r['checked'] for r in links), b)
            ids = set(starter['entities'])
            for r in links:
                self.assertTrue(set(r['example_value_ids']) <= ids, r)

    def test_effect_parser_groups_lines_by_type(self):
        from build_examples import variants
        msg = '\n'.join(['Expecting one of:', '    { type: "story", instruction: string }',
                         '    { type: "story", instruction: string }',
                         '    ({ type: "win-game" } & Partial<{ endScope: ("game" | "players") }>)',
                         'at entities.x but instead got: {}'])
        got = {v['type']: v['shapes'] for v in variants(msg)}
        self.assertEqual(sorted(got), ['story', 'win-game'])
        self.assertEqual(len(got['story']), 1)

    def test_survey_values_only_for_enum_like_fields(self):
        from field_inventory import enum_values
        from collections import defaultdict
        def rec(vals):
            r = {'values': defaultdict(int)}
            r['values'].update(vals)
            return r
        self.assertIsNone(enum_values(rec({None: 30})))  # prose and names are stored as None by walk()
        self.assertIsNone(enum_values(rec({None: 5, 'a': 30})))
        self.assertIsNone(enum_values(rec({'a': 3})))
        self.assertEqual(enum_values(rec({'major': 25, 'minor': 5})), {'major': 25, 'minor': 5})


    def test_discord_markdown_and_changelog_parsing(self):
        from build_site import discord_markdown
        from fetch_changelog import title_of, pick_branch, original_url
        out = discord_markdown('# Patch <:v:123456789012345678>\n-# small <@&1> <#2> <@3>\n## Fixes\n||x||')
        self.assertIn('### Patch :v:', out)
        self.assertIn('small @role #channel @member', out)
        self.assertIn('#### Fixes', out)
        self.assertNotIn('||', out)
        self.assertEqual(title_of('\n## **Beta 2.6** release <:v:1>\nbody'), 'Beta 2.6 release')
        self.assertEqual(pick_branch('auto', '# Alpha 2.7 notes'), 'alpha')
        self.assertEqual(pick_branch('auto', '# Patch notes'), 'prod')
        self.assertEqual(pick_branch('beta', '# Alpha mention'), 'beta')
        ref = {'guild_id': '1', 'channel_id': '2', 'message_id': '3'}
        self.assertEqual(original_url({'flags': 2, 'message_reference': ref}), 'https://discord.com/channels/1/2/3')
        self.assertIsNone(original_url({'flags': 0, 'message_reference': ref}))  # never link into the private mirror


if __name__ == '__main__':
    unittest.main()
