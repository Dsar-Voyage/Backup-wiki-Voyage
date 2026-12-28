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


class NamedComponentTests(unittest.TestCase):
    """Voyage 2.67: record names and text in the shared Name / Description components (wiki_common.split_named)."""
    def test_split_named_moves_listed_types_only(self):
        from wiki_common import split_named
        ents = {'lore0001': {'id': 'lore0001', 'components': {'WorldLore': {'name': 'Tide', 'text': 'Grey.'}, 'Template': {}}},
                'voic0001': {'id': 'voic0001', 'components': {'WorldVoice': {'label': 'Keeper', 'voiceTag': 'calm'}}},
                'strt0001': {'id': 'strt0001', 'components': {'StoryStart': {'name': 'Go', 'description': 'D', 'storyStart': 'S',
                                                                             'startingItems': []}}}}
        out = split_named(ents, ['WorldLore', 'WorldVoice', 'StoryStart'])
        self.assertEqual(out['lore0001']['components']['Name'], {'name': 'Tide'})
        self.assertEqual(out['lore0001']['components']['Description'], {'text': 'Grey.'})
        self.assertEqual(out['lore0001']['components']['WorldLore'], {})
        self.assertEqual(out['voic0001']['components']['WorldVoice'], {'voiceTag': 'calm'})
        self.assertNotIn('StartingItems', out['strt0001']['components'])  # an empty list is dropped, not moved
        self.assertEqual(split_named(ents, [])['lore0001'], ents['lore0001'])
        self.assertIn('name', ents['lore0001']['components']['WorldLore'])  # the input is not changed

    def test_split_named_moves_item_fields(self):
        """Alpha revision 28 (2026-12-21): item fields sit in shared components; category and tier stay, empty bonuses go."""
        from wiki_common import split_named
        ents = {'item0001': {'components': {'ItemDefinition': {
            'name': 'Helm', 'category': 'Armor', 'tier': 'mundane', 'description': 'Copper.', 'slot': 'head',
            'bonuses': [], 'imageUrl': 'uploads/a/b.png', 'mediaContent': 'Text.'}}}}
        self.assertEqual(split_named(ents, ['ItemDefinition'])['item0001']['components'], {
            'ItemDefinition': {'category': 'Armor', 'tier': 'mundane'}, 'Name': {'name': 'Helm'},
            'Description': {'text': 'Copper.'}, 'Equipment': {'slot': 'head'},
            'Image': {'url': 'uploads/a/b.png'}, 'ItemImage': {'mediaContent': 'Text.'}})

    def test_split_named_moves_npc_fields(self):
        """Alpha revision 30 (2026-12-22): NPC settings sit in shared components; type and personality stay, faction is factionId."""
        from wiki_common import split_named
        ents = {'npc00001': {'components': {'NPC': {
            'name': 'Mara', 'type': 'ntyp0001', 'personality': ['warm'], 'basicInfo': 'Innkeeper.', 'hiddenInfo': 'Owes money.',
            'faction': 'fact0001', 'currentLocation': 'loc00001', 'currentArea': 'area0002', 'level': 3, 'tier': 'average',
            'initialRelationship': 5, 'resistances': []}}}}
        self.assertEqual(split_named(ents, ['NPC'])['npc00001']['components'], {
            'NPC': {'type': 'ntyp0001', 'personality': ['warm'], 'factionId': 'fact0001'}, 'Name': {'name': 'Mara'},
            'Description': {'text': 'Innkeeper.'}, 'Secrets': {'text': 'Owes money.'},
            'Placement': {'currentLocation': 'loc00001', 'currentArea': 'area0002'}, 'Level': {'level': 3},
            'NPCScaling': {'tier': 'average'}, 'RelationshipDefaults': {'initialRelationship': 5}})

    def test_guide_named_roles_reads_the_component_list(self):
        from wiki_common import guide_named_roles
        guide = ("   - `Realm`: required `Name`, `Description`; optional `Discovery`\n"
                 "   - `NPCType`: required `Name`, `Description`; optional `DamageAffinities`\n"
                 "   - `WorldVoice`: required `Name`\n")
        self.assertEqual(guide_named_roles(guide), ['NPCType', 'WorldVoice'])

    def test_game_mode_and_quest_names_move_on_alpha_rev14(self):
        # alpha compatibility revision 14 (2026-12-16): the guide lists GameMode and Quest with Name / Description, and
        # POST /validate answers "GameMode requires Name." and "Quest requires Name." for the old fields
        from wiki_common import guide_named_roles, split_named
        guide = ("   - `GameMode`: required `Name`, `Description`\n"
                 "   - `Quest`: required `Name`\n"
                 "   - `Arc`: optional `Name`\n")
        self.assertEqual(guide_named_roles(guide), ['GameMode', 'Quest'])
        ents = {'mode0001': {'GameMode': {'name': 'Standard', 'description': 'Usual.', 'instructions': 'Calm.'}},
                'ques0001': {'Quest': {'name': 'Fresh Nets', 'mainObjective': 'Nets.'}}}
        out = split_named(ents, ['GameMode', 'Quest'])
        self.assertEqual(out['mode0001'], {'GameMode': {'instructions': 'Calm.'}, 'Name': {'name': 'Standard'},
                                           'Description': {'text': 'Usual.'}})
        self.assertEqual(out['ques0001'], {'Quest': {'mainObjective': 'Nets.'}, 'Name': {'name': 'Fresh Nets'}})

    def test_history_tracks_the_components_each_type_uses(self):
        from schema_history import type_components
        guide = ("   - `GameMode`: required `Name`, `Description`\n"
                 "   - `Arc`: optional `Name`\n")
        self.assertEqual(type_components(guide), ['Arc: Name (optional)', 'GameMode: Description (required)', 'GameMode: Name (required)'])

    def test_starters_record_their_named_types(self):
        for b in ('prod', 'beta', 'alpha'):
            st = json.loads((ROOT / 'sources' / b / 'examples' / 'starter.json').read_text(encoding='utf-8'))
            if str(st.get('layout', '')).endswith('-named-components'):
                self.assertTrue(st.get('named_components'), b)
                for role in st['named_components']:
                    for eid, ent in st['entities'].items():
                        if role in ent['components']:
                            self.assertNotIn('name', ent['components'][role], (b, eid))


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
        # Since alpha compatibility revision 3 every alpha component has a probe and none is alpha-only,
        # so a fixture name stands in for an alpha-only record with no probe.
        name = 'FixtureOnly'
        site.branches['alpha']['components'] = {name: site.branches['alpha']['components']['Region']}
        site.branches['alpha']['probes'].pop(name, None)
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        site.records('alpha')
        self.assertFalse(outputs['api/alpha/records/%s.json' % name]['probe_available'])
        self.assertIsNone(outputs['api/alpha/records/%s.json' % name]['probe'])
        page = outputs['alpha/records/%s.html' % name]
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
        # Every page offers the correction form, prefilled with only the title and address.
        self.assertIn('/issues/new?template=correction.yml&amp;title=Mistake%20on%3A%20World%20checker&amp;page=https%3A%2F%2F', html_page)
        from build_site import issue_form
        forms = ROOT / '.github/ISSUE_TEMPLATE'
        for name in ('correction', 'feedback', 'test-request'):
            self.assertTrue(issue_form(name).endswith('/issues/new?template=' + name + '.yml'))
            self.assertTrue((forms / (name + '.yml')).is_file(), name)
        self.assertIn('id: page', (forms / 'correction.yml').read_text(encoding='utf-8'))  # the report link fills this field
        self.assertIn('blank_issues_enabled: true', (forms / 'config.yml').read_text(encoding='utf-8'))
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
        self.assertIn('location-move', effects)  # cut short by the validator, completed from proved field probes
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
        specs = site.trigger_specs()
        for kind, listed in (('conditions', types), ('effects', etypes)):  # a beta or alpha type is listed too, with its branch
            self.assertEqual({t for b in specs for t in specs[b][kind]} - listed, set())
        for e in eff['effects']:
            self.assertEqual(e['shape_from'], 'prod' if 'prod' in e['branches'] else e['branches'][0])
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

    def test_rollout_note_shows_until_a_post_for_that_branch_replaces_it(self):
        import build_site
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        note = {'branch': 'prod', 'switched': '2026-12-15', 'checked': '2026-12-15', 'version': 'V39 rev 9',
                'described_by': ('beta', 'b14'), 'opening_deleted': True, 'imported': '2026-12-14'}
        post = lambda i, day, title: {'id': i, 'posted': day + 'T12:00:00Z', 'edited': '', 'title': title, 'source_url': '',
                                       'body': '-# 2.67.0\n**Bug Fixes**\n- Fixed a thing.'}
        site.changelog = {'prod': {'branch': 'prod', 'entries': [post('p5', '2026-12-05', 'December 5th Notes')]},
                          'beta': {'branch': 'beta', 'entries': [post('b14', '2026-12-14', 'December 14th Notes')]},
                          'alpha': {'branch': 'alpha', 'entries': []}}
        saved = build_site.ROLLOUT_NOTES
        build_site.ROLLOUT_NOTES = [note]
        try:
            site.changelog_pages()
            for path in ('prod/changelog.html', 'changelog.html'):
                page = outputs[path]
                self.assertEqual(page.count('class="callout rollout-note"'), 1, path)
                self.assertIn('beta/changelog.html#r-b14', page)  # the beta post that describes the build
                self.assertIn('history.html#d-2026-12-15', page)
                self.assertIn('(2.67.0)', page)
                self.assertIn('deleted on Discord', page)
            self.assertNotIn('rollout-note', outputs['beta/changelog.html'])
            self.assertNotIn('rollout-note', outputs['alpha/changelog.html'])
            self.assertEqual(outputs['api/changelog.json']['rollout_notes'][0]['branch'], 'prod')
            # A production post dated on or after the switch replaces the note everywhere.
            site.changelog['prod']['entries'].insert(0, post('p15', '2026-12-15', 'December 15th Notes'))
            outputs.clear()
            site.changelog_pages()
            self.assertNotIn('rollout-note', outputs['prod/changelog.html'])
            self.assertNotIn('rollout-note', outputs['changelog.html'])
            self.assertEqual(outputs['api/changelog.json']['rollout_notes'], [])
        finally:
            build_site.ROLLOUT_NOTES = saved

    def test_announcements_show_on_their_branches_and_stay_out_of_the_release_list(self):
        entries = json.loads((ROOT / 'data' / 'announcements.json').read_text(encoding='utf-8'))['entries']
        self.assertEqual(len({e['id'] for e in entries}), len(entries))
        released = {e['title'] for b in ('prod', 'beta', 'alpha')
                    for e in json.loads((ROOT / 'data' / 'changelog' / (b + '.json')).read_text(encoding='utf-8'))['entries']}
        for e in entries:
            self.assertRegex(e['source_url'], r'^https://discord\.com/channels/\d+/\d+/\d+$')
            self.assertNotIn(e['title'], released)
            for path in ['changelog.html'] + [b + '/changelog.html' for b in ('prod', 'beta', 'alpha')]:
                shown = 'id="a-' + e['id'] + '"' in (ROOT / 'docs' / path).read_text(encoding='utf-8')
                self.assertEqual(shown, path == 'changelog.html' or path.split('/')[0] in e['branches'], path)

    def test_rollout_notes_point_at_real_posts(self):
        import build_site
        site = Site()
        for n in build_site.ROLLOUT_NOTES:
            src_branch, src_id = n['described_by']
            self.assertTrue(any(e['id'] == src_id for e in site.changelog[src_branch]['entries']), n)
            self.assertIn(n['branch'], ('prod', 'beta', 'alpha'))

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

    def test_theme_tokens_meet_contrast(self):
        # Reads the live tokens from site.css: small text and status badges (text on a 14% tint of itself) must reach
        # 4.5:1 on the page, raised and surface grounds, in both themes.
        css = (ROOT / 'tools/site_assets/site.css').read_text(encoding='utf-8')
        def tokens(selector):
            block = re.search(re.escape(selector) + r'\{(.*?)\}', css, flags=re.S).group(1)
            return dict(re.findall(r'--([\w-]+):([^;]+);?', block))
        def rgba(value, ground=None):
            value = value.strip()
            if value.startswith('#'):
                return [int(value[i:i + 2], 16) for i in (1, 3, 5)]
            nums = [float(x) for x in re.findall(r'[\d.]+', value)]
            return [round(c * nums[3] + g * (1 - nums[3])) for c, g in zip(nums[:3], ground)]
        def luminance(rgb):
            linear = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in (x / 255 for x in rgb)]
            return sum(c * w for c, w in zip(linear, (.2126, .7152, .0722)))
        def contrast(a, b):
            hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
            return (hi + .05) / (lo + .05)
        dark = tokens(':root')
        light = dict(dark, **tokens(':root[data-theme=light]'))
        for name, t in (('dark', dark), ('light', light)):
            for ground_name in ('bg', 'raised', 'surface'):
                ground = rgba(t[ground_name])
                for role in ('text', 'text-2', 'text-3', 'accent', 'danger', 'warn', 'ok', 'diff'):
                    fg = rgba(t[role], ground)
                    self.assertGreaterEqual(contrast(fg, ground), 4.5, (name, role, ground_name))
                    if role in ('accent', 'danger', 'warn', 'ok', 'diff'):
                        tint = [round(c * .14 + g * .86) for c, g in zip(fg, ground)]
                        self.assertGreaterEqual(contrast(fg, tint), 4.5, (name, role, 'tint on ' + ground_name))
        self.assertEqual(dark['r-xs'].strip(), '6px')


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


class SiteQualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = Site()
        cls.outputs = {}
        cls.site.write = lambda path, value: cls.outputs.__setitem__(path, value)

    def test_titles_canonical_and_social_tags(self):
        from build_site import page_title, SITE_NAME, SITE_URL
        self.assertEqual(page_title('Anything', None, 'index.html'), SITE_NAME)
        self.assertEqual(page_title('Area', 'prod', 'prod/records/Area.html'), 'Area · prod · ' + SITE_NAME)
        self.assertEqual(page_title('Prod changelog', 'prod', 'prod/changelog.html'), 'Prod changelog · ' + SITE_NAME)
        self.site.landing()
        home = self.outputs['index.html']
        self.assertEqual(home.count(SITE_NAME + ' · ' + SITE_NAME), 0)
        self.assertIn('<title>' + SITE_NAME + '</title>', home)
        self.assertIn('<link rel="canonical" href="' + SITE_URL + '">', home)
        self.assertIn('property="og:title"', home)
        self.assertIn('href="assets/favicon.svg"', home)
        self.assertIn('theme-icon-sun', home)
        self.assertNotIn('role="menu"', home)
        self.assertIn('drawer-close"', home)
        self.assertIn('href="builder.html"', home)  # the Trigger builder tile
        self.assertIn('href="articles/index.html"', home)
        # The note for first-time readers: a heading, at most five lines, the What's new link and the feedback forms.
        welcome = re.search(r'<section class="welcome".*?</section>', home, flags=re.S).group(0)
        self.assertIn('id="new-here"', welcome)
        self.assertLessEqual(welcome.count('<dt>'), 5)
        self.assertIn('not affiliated with Latitude', welcome)
        self.assertIn('href="whats-new.html"', welcome)
        self.assertIn('template=feedback.yml', welcome)
        self.assertEqual('articles/first-world.html' in welcome, 'articles/first-world.html' in self.site.planned)  # linked only once it exists
        self.site.whats_new_page()
        news = self.outputs['whats-new.html']
        from build_site import WHATS_NEW
        self.assertEqual([d for d, _, _ in WHATS_NEW], sorted((d for d, _, _ in WHATS_NEW), reverse=True))  # newest first
        self.assertIn('id="d-' + WHATS_NEW[0][0] + '"', news)

    def test_not_found_page_robots_and_sitemap(self):
        self.site.not_found_page(False)
        page = self.outputs['404.html']
        self.assertIn('<base href="/Backup-wiki-Voyage/">', page)
        self.assertIn('<meta name="robots" content="noindex">', page)
        self.assertNotIn('rel="canonical"', page)
        self.assertIn("base-uri 'self'", page)
        self.site.not_found_page(True)
        self.assertIn('<base href="/">', self.outputs['404.html'])
        self.site.landing()
        self.assertIn("base-uri 'none'", self.outputs['index.html'])
        self.site.crawler_files()
        self.assertIn('Sitemap: https://', self.outputs['robots.txt'])
        sitemap = self.outputs['sitemap.xml']
        self.assertNotIn('404.html', sitemap)
        self.assertIn('<loc>https://dsar-voyage.github.io/Backup-wiki-Voyage/</loc>', sitemap)

    def test_article_order_and_index(self):
        from build_site import article_sort_key
        guides = [a['slug'] for a in self.site.articles if a['section'] == 'guides']
        self.assertEqual(guides[:5], ['save-a-world', 'safe-saves', 'v38-entities', 'publish-checklist', 'troubleshooting'])
        self.assertEqual([a['slug'] for a in self.site.articles], [a['slug'] for a in sorted(self.site.articles, key=article_sort_key)])
        self.assertLess(article_sort_key({'slug': 'x', 'section': 'guides', 'order': 0, 'title': 'Z'}),
                        article_sort_key({'slug': 'save-a-world', 'section': 'guides', 'title': 'A'}))
        self.site.articles_index()
        index = self.outputs['articles/index.html']
        for a in self.site.articles:
            self.assertIn('href="' + a['slug'] + '.html"', index)
        with self.assertRaises(ValueError):
            front_matter('---\ntitle: "X"\nsection: guides\nbranches: [prod]\nverified: 2026-12-08\nevidence:\n  - "x"\nsummary: "x"\norder: first\n---\nBody')
        meta, _ = front_matter('---\ntitle: "X"\nsection: guides\nbranches: [prod]\nverified: 2026-12-08\nevidence:\n  - "x"\nsummary: "x"\norder: 3\n---\nBody')
        self.assertEqual(int(meta['order']), 3)

    def test_search_text_is_capped(self):
        from build_site import cap_search_text
        long_text = 'word ' * 5000
        self.assertLessEqual(len(cap_search_text(long_text, 'Changelog')), 1500)
        self.assertFalse(cap_search_text(long_text, 'Changelog').endswith('wor'))
        self.assertEqual(cap_search_text('short', 'Changelog'), 'short')
        self.assertLessEqual(len(cap_search_text(long_text, 'Article')), 12000)

    def test_guide_anchors_and_studio_coverage(self):
        from build_site import guide_anchor
        used = {'sections'}
        self.assertEqual(guide_anchor('Direct music upload flow', used), 'direct-music-upload-flow')
        self.assertEqual(guide_anchor('Direct music upload flow', used), 'direct-music-upload-flow-2')
        self.assertEqual(guide_anchor('Sections', used), 'sections-2')
        self.site.guide('prod')
        guide = self.outputs['prod/guide.html']
        ids = re.findall(r'<li id="([^"]+)"><a class="guide-anchor" href="#([^"]+)"', guide)
        self.assertTrue(ids)
        self.assertTrue(all(a == b for a, b in ids))
        self.assertEqual(len({a for a, _ in ids}), len(ids))
        self.site.api('prod')
        api = self.outputs['prod/api.html']
        self.assertIn('id="studio-actions"', api)
        self.assertIn('<th scope="col">Studio action</th>', api)
        for target in re.findall(r'href="#(endpoint-[^"]+)"', api):
            self.assertIn('id="' + target + '"', api)

    def test_checker_conditions_and_code_blocks(self):
        self.site.checker_page()
        data = self.outputs['api/checker.json']
        self.assertIn('Order', data['branches']['prod']['extraComponents'])
        self.site.conditions_page()
        conditions = self.outputs['conditions.html']
        npcs = conditions[conditions.index('id="npcs"'):]
        npcs = npcs[:npcs.index('<h2', 10)]
        self.assertIn('c-npc-in-scene', npcs)
        self.assertIn('c-npc-type', npcs)
        player = conditions[conditions.index('id="player"'):]
        self.assertIn('c-skill-value', player[:player.index('<h2', 10)])
        html_out = Markdown().render('```json\n{"a": 1}\n```')
        self.assertIn('<pre tabindex="0" role="group" aria-label="json code">', html_out)

    def test_completed_shapes_are_proved_and_shown(self):
        import json as _json
        from shapes import COMPLETIONS, parse_shape
        for (kind, t), (line, proofs, note) in COMPLETIONS.items():
            self.assertTrue(parse_shape(line), t)
            self.assertTrue(any(ok for _, ok in proofs) and any(not ok for _, ok in proofs), t)
            rows = _json.loads((ROOT / 'sources' / 'prod' / 'examples' / (kind + '.json')).read_text(encoding='utf-8'))[kind]
            row = next(r for r in rows if r['type'] == t)
            if row.get('completed'):
                self.assertEqual(row['shapes'][0], line)
                self.assertTrue(all(e['valid'] for e in row['examples']))
        self.site.effects_page()
        self.site.conditions_page()
        for page, anchor in ((self.outputs['effects.html'], 'e-location-move'), (self.outputs['conditions.html'], 'c-action-success-level')):
            self.assertIn('id="' + anchor + '"', page)
            self.assertIn('rebuilt from field-by-field probes', page)

    def test_every_code_quoted_in_articles_is_on_the_messages_page(self):
        self.site.messages_page()
        listing = {c['code']: c for c in self.outputs['api/messages.json']['codes']}
        quoted = {}
        for path in (ROOT / 'content').rglob('*.md'):
            for code in re.findall(r'`((?:game-state|gameplay-music)(?:\.[a-z0-9-]+)+)`', path.read_text(encoding='utf-8')):
                quoted.setdefault(code, path.name)
        self.assertTrue(quoted)
        missing = {c: f for c, f in quoted.items() if c not in listing}
        self.assertEqual(missing, {})
        self.assertTrue(listing['game-state.invariant.premade-attribute-cap']['message_recorded'])
        self.assertTrue(all(c['message_recorded'] for c in listing.values()))
        self.assertTrue(listing['gameplay-music.trigger-track-missing']['message_recorded'])
        self.assertEqual(listing['gameplay-music.trigger-track-missing']['article'], 'articles/music-and-audio.html')
        page = self.outputs['messages.html']
        self.assertIn('id="gameplay-music-trigger-track-missing"', page)
        self.assertNotIn('Message not recorded', page)

    def test_check_links_ignores_canonical_and_checks_base(self):
        with tempfile.TemporaryDirectory(dir=str(ROOT / 'work')) as tmp:
            root = Path(tmp)
            (root / '.nojekyll').touch()
            (root / 'index.html').write_text('<link rel="canonical" href="https://example.org/"><h1>Home</h1><a href="sub/page.html">Page</a>', encoding='utf-8')
            (root / 'sub').mkdir()
            (root / 'sub/page.html').write_text('<base href="/"><h1>Page</h1><a href="../index.html">Home</a>', encoding='utf-8')
            errors, _, _ = check(root)
            self.assertEqual(len(errors), 1, errors)
            self.assertIn('base', str(errors[0]).lower())


class EvidenceTests(unittest.TestCase):
    """The library export scrubber, the claim classifier, the ledger and the one-file bible."""

    SAMPLE = '\n'.join([
        '- Live play on the Wiki Test Lab world Zq9xK2mPa7Lb (engine v38), Dec 9, 2026: it worked.',
        '- Save 1324892 on the TEST account showed the change; tester B wrote report_B.txt.',
        '- Image at https://images.aidungeon.com/user_content/AbCdEf123456/night.png and uploads/QwErTy7890ab/day.png.',
        '- Notes in E:/Voyage_Playtest/worlds/wiki/build/build_wiki_world.py and `C:\\Users\\someone\\notes.md`.',
        '- Suite `RUNTIME_FIELD_NOTES.md` "Names and records"; Suite pattern: `SYSTEM_PATTERNS.md`.',
        '- Mail private.person' + '@' + 'example-mail.net about the MHA 11.14 combat tests and Nexara.',  # split so the privacy scan does not flag the fixture
        '- Outfit swaps by wardrobe triggers every turn.',
        '- Keep `heroesVersion` and `REGION_MAP` and `npc00001` as they are.',
    ])

    def test_export_scrubber_removes_private_details(self):
        from export_library import scrub
        out = scrub(self.SAMPLE, terms=['SecretRepoName'])
        for private in ('Zq9xK2mPa7Lb', 'Wiki Test Lab', '1324892', 'TEST account', 'tester B', 'report_B', 'AbCdEf123456', 'QwErTy7890ab',
                        'E:/', 'C:\\', 'Voyage_Playtest', 'RUNTIME_FIELD_NOTES', 'SYSTEM_PATTERNS', 'Suite', 'private.person', '@',
                        'MHA', 'Nexara', 'utfit', 'wardrobe'):
            self.assertNotIn(private, out, private)
        for kept in ('heroesVersion', 'REGION_MAP', 'npc00001', 'engine v38', 'Dec 9, 2026', 'user_content/<uid>/night.png', 'uploads/<uid>/day.png',
                     'private test world', 'field notes'):
            self.assertIn(kept, out, kept)
        self.assertEqual(scrub(out), out)  # running it twice changes nothing

    def test_export_gate_needs_a_test_an_official_source_or_a_patch_note(self):
        from export_library import gate
        raw = '---\ntitle: "zz-made-up-type"\ntested: none\n---\n# x\n\n## Evidence\n\n- Validator probe, 2026-12-08.\n'
        official = {'prod': ('{"openapi": "3.1"}', '{}')}
        self.assertEqual(gate('effects', 'zz-made-up-type', raw, official, 'Release notes about other things.'), [])
        self.assertEqual(gate('effects', 'zz-made-up-type', raw.replace('tested: none', 'tested: 2026-12-09 prod v38'), official, ''), ['tested'])
        self.assertEqual(gate('effects', 'zz-made-up-type', raw, official, 'Triggers gained zz-made-up-type today.'), ['patch-note'])
        self.assertEqual(gate('effects', 'zz-made-up-type', raw, {'prod': ('"type": "zz-made-up-type"', '{}')}, ''), ['official'])

    def test_claim_classifier_and_dates(self):
        from reference import classify, dates_in, engine_in
        self.assertEqual(classify('Live play on a private production test world (engine v38), Dec 8-9, 2026: kept.'), 'tested')
        self.assertEqual(classify('Not tested yet: whether it resets.'), 'untested')
        self.assertEqual(classify('Error `game-state.limit.npc` at publish.'), 'validator')
        self.assertEqual(classify('Patch notes: alpha Oct 21, prod Oct 26, 2026.'), 'patch')
        self.assertEqual(classify('The official agent guide lists it.'), 'official')
        self.assertEqual(classify('Use your own ids.', 'tested'), 'tested')
        self.assertIsNone(classify('Use your own ids.'))
        self.assertEqual(max(dates_in('Dec 8-9, 2026 and 2026-10-27')), '2026-12-09')
        self.assertEqual(engine_in('v37 then engine v38'), 'v38')

    def test_ledger_freshness_and_bible(self):
        import bible
        from reference import EVIDENCE
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        site.ref.trigger_pages(site.specs)
        site.ref.evidence_page()
        site.ref.write_ledger()
        ledger = outputs['api/claims.json']
        self.assertTrue(ledger['claims'])
        for c in ledger['claims']:
            self.assertIn(c['evidence'], EVIDENCE)
            self.assertTrue({'page', 'text', 'evidence', 'date', 'branch', 'engine', 'retest_due'} <= set(c))
        old = site.ref.claim(None, 'x', 'test', 'Live play, prod, engine v30, 2026-01-02: fine.', 'tested', 'prod')
        self.assertTrue(old['retest_due'])
        pages = [p for p in outputs if re.fullmatch(r'(prod|beta|alpha)/(conditions|effects)/[a-z-]+\.html', p)]
        self.assertTrue(pages)
        sample = outputs[pages[0]]
        self.assertIn('class="freshness"', sample)
        self.assertIn('badge ev', sample)
        self.assertIn('data-copy-link', sample)
        self.assertIn('How we verify', outputs['evidence.html'])
        from reference import RETEST_TITLE
        self.assertNotRegex(''.join(v for v in outputs.values() if isinstance(v, str)), r'<span class="[^"]*"(?! title="' + re.escape(RETEST_TITLE) + r'")[^>]*>Retest due')  # every pill explains itself
        if ledger['retest_due']:
            self.assertIn('Claims due for a retest by branch', outputs['evidence.html'])
        bible.write_bibles(site)
        for b in ('prod', 'beta', 'alpha'):
            full, lite = outputs['api/' + b + '/voyage-bible.md'], outputs['api/' + b + '/voyage-bible-lite.md']
            self.assertTrue(full.startswith('# Voyage creation bible: ' + b))
            for part in ('## 1. Start here', '## 3. Records', '## 5. Trigger conditions', '## 6. Trigger effects', '## 8. Validator messages'):
                self.assertIn(part, full)
            self.assertRegex(full, r'\[validator 20\d\d-\d\d-\d\d\]')
            self.assertIn('[official]', full)
            self.assertLessEqual(len(lite), 60000)
            self.assertNotRegex(full + lite, r'\]\((?:\.\./|https?://)')  # links reduced to labels: the file stands alone
            self.assertIn('<a id="f-effects-location-image-value"></a>', full)  # one anchor per field


def schema_errors(schema, value, root=None, path='$'):
    """A small JSON Schema check (type, const, enum, required, properties, additionalProperties, items, anyOf, $ref): enough for our schema."""
    root = root or schema
    if '$ref' in schema:
        node = root
        for part in schema['$ref'][2:].split('/'):
            node = node[part]
        return schema_errors(node, value, root, path)
    types = {'object': dict, 'array': list, 'string': str, 'boolean': bool, 'null': type(None)}
    allowed = schema.get('type')
    if allowed:
        ok = any((isinstance(value, (int, float)) and not isinstance(value, bool)) if t in ('number', 'integer') else isinstance(value, types[t])
                 for t in (allowed if isinstance(allowed, list) else [allowed]))
        if not ok:
            return [path + ': expected ' + str(allowed)]
    if 'const' in schema and value != schema['const']:
        return [path + ': not ' + str(schema['const'])]
    if 'enum' in schema and value not in schema['enum']:
        return [path + ': ' + repr(value) + ' not in enum']
    if 'anyOf' in schema and not any(not schema_errors(s, value, root, path) for s in schema['anyOf']):
        return [path + ': matches no anyOf branch']
    errors = []
    if isinstance(value, dict):
        errors += [path + '.' + k + ': required' for k in schema.get('required', []) if k not in value]
        for k, v in value.items():
            sub = schema.get('properties', {}).get(k, schema.get('additionalProperties'))
            if isinstance(sub, dict):
                errors += schema_errors(sub, v, root, path + '.' + k)
    if isinstance(value, list) and isinstance(schema.get('items'), dict):
        for i, v in enumerate(value):
            errors += schema_errors(schema['items'], v, root, path + '[%d]' % i)
    return errors


class CheckerTableTests(unittest.TestCase):
    def test_every_checker_rule_is_in_the_table_with_its_level(self):
        from build_site import checker_rule_links, CHECKER_RULES
        links = checker_rule_links()
        self.assertTrue(links)
        self.assertEqual(set(links), {r[0] for r in CHECKER_RULES})  # a new rule in checker.js needs a row here
        self.assertIn('Recommendation', {r[2] for r in CHECKER_RULES})
        site = Site()
        outputs = {}
        site.write = lambda path, value: outputs.__setitem__(path, value)
        site.checker_page()
        page = outputs['checker.html']
        self.assertIn('<strong>Recommendation</strong>', page)
        for url, _ in links.values():
            self.assertIn('href="' + url.replace('&', '&amp;') + '"', page)


class AgentFileTests(unittest.TestCase):
    """The one-line setup, the agent loop, the per-branch schema and voices, per-item machine files."""

    @classmethod
    def setUpClass(cls):
        import agent_files
        import bible
        from build_site import SITE_URL, HOSTS, BUILT
        cls.site = Site()
        cls.outputs = {}
        cls.site.write = lambda path, value: cls.outputs.__setitem__(path, value)
        cls.counts = agent_files.write_all(cls.site, bible.Writer, SITE_URL, HOSTS, BUILT)

    def test_setup_file_keeps_the_key_out_of_chat(self):
        text = self.outputs['agent-setup.md']
        for needed in ('.voyage-key', 'CLAUDE.md', 'AGENTS.md', 'GEMINI.md', 'voyage-bible.md', 'If-Match', 'POST /validate', 'never in chat'):
            self.assertIn(needed, text)
        self.assertNotIn('sk-voyage', text.lower())

    def test_loop_has_seven_steps_in_order(self):
        import agent_files
        lines = agent_files.loop_lines('prod')
        self.assertEqual(len(lines), 7)
        order = ['bible', 'GET /worlds', 'Edit', 'POST /validate', 'Fix every error', 'PUT /worlds', 'GET the world again']
        for line, word in zip(lines, order):
            self.assertIn(word, line)

    def test_starter_world_passes_each_branch_schema(self):
        for b in ('prod', 'beta', 'alpha'):
            schema = self.outputs['api/' + b + '/schema.json']
            self.assertIn('$defs', schema)
            starter = (ROOT / 'docs/api' / b / 'examples/starter-world.json')
            if not starter.exists():
                continue
            world = {'shortId': 'AbCd1234', 'title': 'Starter', 'initialGameState': json.loads(starter.read_text(encoding='utf-8'))['initialGameState']}
            self.assertEqual(schema_errors(schema, world), [], b)

    def test_schema_takes_types_and_enums_from_the_validator(self):
        schema = self.outputs['api/prod/schema.json']
        quest = schema['$defs']['components']['Quest']
        self.assertIn('status', quest['required'])
        self.assertIn('completed', quest['properties']['status']['enum'])
        bad = {'shortId': 'x', 'title': 'x', 'initialGameState': {'entities': {'ques0001': {'id': 'ques0001', 'components': {'Quest': {'status': 'finished'}}}}}}
        self.assertTrue(any('enum' in e for e in schema_errors(schema, bad)))
        trigger = {'shortId': 'x', 'title': 'x', 'initialGameState': {'entities': {'trig0001': {'id': 'trig0001', 'components': {'TriggerDefinition': {
            'name': 't', 'conditions': [{'type': 'day', 'operator': 'equals', 'value': 'three'}], 'effects': []}}}}}}
        self.assertTrue(schema_errors(schema, trigger))

    def test_voices_marked_heard_or_survey(self):
        voices = self.outputs.get('api/prod/voices.json')
        if voices is None:
            self.skipTest('no voice tag article')
        self.assertGreaterEqual(voices['count'], 50)
        self.assertEqual({t['evidence'] for t in voices['tags']}, {'heard in play', 'survey only'})

    def test_per_item_markdown_and_article_json(self):
        md = [p for p in self.outputs if re.fullmatch(r'api/prod/(records|settings|conditions|effects)/[\w-]+\.md', p)]
        self.assertGreater(len(md), 50)
        self.assertTrue(self.outputs['api/prod/effects/location-image.md'].startswith('# Trigger effect `location-image` (prod)'))
        art = next(p for p in self.outputs if re.fullmatch(r'api/prod/articles/[\w-]+\.json', p))
        self.assertTrue({'title', 'verified', 'evidence', 'body'} <= set(self.outputs[art]))
        self.assertTrue(all(e['kind'] for e in self.outputs[art]['evidence']))


# Tests for the 2026-12-09 review fixes live in their own modules; importing them here runs them with `python -m unittest test_wiki`.
from test_review_pages import *  # noqa: E402,F401,F403
from test_review_agent import *  # noqa: E402,F401,F403
from test_review_checker import *  # noqa: E402,F401,F403
