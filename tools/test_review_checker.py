"""World checker rules added after the 2026-12-09 reviews: records without components, Template on the types the
validator requires it on, NPC value types, and the location bound. Runs tools/site_assets/checker.js in node with a DOM
stub on checker data built by Site.checker_page() from this checkout, so it needs no built docs/. Skips without node."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from wiki_common import ROOT, template_required

ASSETS = ROOT / 'tools' / 'site_assets'
NODE = shutil.which('node')

# Loads scriptlint.js and checker.js the way checker.html does, then checks one world per argument.
HARNESS = r"""
const fs = require('fs'), vm = require('vm');
const [assets, dataFile, branch, ...worlds] = process.argv.slice(2);
const el = () => ({addEventListener(){}, classList: {add(){}, remove(){}}, value: 'prod', files: [], focus(){}, scrollIntoView(){}, hidden: true, innerHTML: ''});
const nodes = {'checker-data': {textContent: fs.readFileSync(dataFile, 'utf8')}, 'checker-branch': el(), 'checker-file': el(), 'checker-text': el(), 'checker-results': el()};
const window = {matchMedia: () => ({matches: true})};
const document = {getElementById: id => nodes[id] || null, querySelector: () => el(), body: {dataset: {root: './'}}, documentElement: {dataset: {branch: 'prod'}}};
const ctx = {window, document, localStorage: {getItem: () => null}, console};
vm.createContext(ctx);
for (const f of ['scriptlint.js', 'checker.js']) vm.runInContext(fs.readFileSync(assets + '/' + f, 'utf8'), ctx);
const strip = s => String(s).replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const out = worlds.map(w => window.voyageChecker.check(fs.readFileSync(w, 'utf8'), branch).findings
  .map(f => ({severity: f.severity, rule: f.rule, title: strip(f.title), detail: strip(f.detail), items: f.items.map(strip)})));
process.stdout.write(JSON.stringify(out));
"""


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def base_world(branch='prod'):
    """The blank world plus the starter records: the document the probes validated (valid, 0 warnings)."""
    world = read(ROOT / 'skeleton' / branch / 'world.json')
    world['initialGameState']['entities'].update(read(ROOT / 'sources' / branch / 'examples' / 'starter.json')['entities'])
    return world


def first_with(world, component):
    return next(k for k, e in world['initialGameState']['entities'].items() if component in e['components'])


NEW_RULES = {'entity-shape', 'template', 'template-optional', 'field-types', 'map-bounds'}


@unittest.skipUnless(NODE, 'node is not installed')
class ReviewCheckerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from build_site import Site
        site = Site()
        cls.outputs = {}
        site.write = lambda path, value: cls.outputs.__setitem__(path, value)
        site.checker_page()
        cls.data = cls.outputs['api/checker.json']
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        (cls.dir / 'harness.js').write_text(HARNESS, encoding='utf-8')
        # The page embeds public_data(payload); the checker reads that block.
        import re
        blob = re.search(r'id="checker-data">(.*?)</script>', cls.outputs['checker.html'], flags=re.S).group(1)
        (cls.dir / 'data.json').write_text(blob, encoding='utf-8')

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def run_checker(self, *worlds, branch='prod'):
        paths = []
        for i, world in enumerate(worlds):
            p = self.dir / ('world%d.json' % i)
            p.write_text(json.dumps(world), encoding='utf-8')
            paths.append(str(p))
        res = subprocess.run([NODE, str(self.dir / 'harness.js'), str(ASSETS), str(self.dir / 'data.json'), branch] + paths,
                             capture_output=True, text=True, encoding='utf-8', timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def rules(self, findings, severity=None):
        return [f['rule'] for f in findings if severity is None or f['severity'] == severity]

    # ---- data from evidence ----
    def test_trigger_length_counts_the_name_and_quest_triggers(self):
        def world(kind, size, name):
            w = base_world()
            body = {'conditions': [], 'effects': [], 'script': ''}
            body['script'] = 'x' * (size - len(json.dumps(body, separators=(',', ':'))))
            w['initialGameState']['entities']['long0001'] = {'id': 'long0001', 'components': {
                kind: body, 'Name': {'name': name}, 'Template': {}}}
            return w
        # The validator passed 9,980 + a 10-character name and failed 9,981 (publish, all branches, 2026-12-28).
        cases = [(k, n) for k in ('TriggerDefinition', 'QuestTrigger') for n in (9980, 9981)]
        results = self.run_checker(*[world(k, n, 'n' * 10) for k, n in cases])
        for (kind, size), findings in zip(cases, results):
            hits = [i for f in findings if f['rule'] == 'trigger-length' for i in f['items']]
            self.assertEqual(len(hits), size - 9980, (kind, size, hits))

    def test_data_comes_from_the_probe_files(self):
        for b in ('prod', 'beta', 'alpha'):
            branch = self.data['branches'][b]
            self.assertEqual(branch['template']['required'], template_required(b))
            probe = read(ROOT / 'sources' / b / 'examples' / 'template.json')
            self.assertEqual(branch['template']['optional'], probe['not_required'])
            ft = ROOT / 'sources' / b / 'examples' / 'field_types.json'
            if not ft.exists():
                self.assertEqual(branch['valueRules'], [])
                self.assertIsNone(branch['mapBounds'])
                continue
            cases = read(ft)['cases']
            fields = {r['field']: r for r in branch['valueRules']}
            if 'personality' in fields:
                self.assertFalse(cases['npc-personality-string']['draft']['valid'])
            if 'tier' in fields:
                self.assertIn('average', fields['tier']['options'])
                self.assertFalse(cases['npc-tier-unknown']['publish']['valid'])
            if 'initialRelationship' in fields:
                self.assertEqual((fields['initialRelationship']['min'], fields['initialRelationship']['max']), (-100, 100))
            if branch['mapBounds']:
                self.assertTrue(cases['location-x-51']['draft']['warnings'])
                self.assertFalse(cases['location-x-50']['draft']['warnings'])
        page = self.outputs['checker.html'].replace('<wbr>', '')  # table cells break long codes with <wbr>
        for rule in ('entity-shape', 'template', 'field-types', 'map-bounds'):
            self.assertIn(rule, self.data['rules'])
            self.assertIn('href="' + self.data['rules'][rule]['url'] + '"', page)
        self.assertIn('game-state.invariant.unowned-entity', page)
        self.assertIn('game-state.entity.schema', page)

    # ---- no false positives ----
    def test_blank_and_starter_worlds_raise_none_of_the_new_rules(self):
        for b in ('prod', 'beta', 'alpha'):
            blank = read(ROOT / 'skeleton' / b / 'world.json')
            for findings in self.run_checker(blank, base_world(b), branch=b):
                self.assertFalse(NEW_RULES & set(self.rules(findings)), (b, findings))
                self.assertEqual(self.rules(findings, 'error'), [], b)

    # ---- 1. records without components ----
    def test_record_without_components_is_an_error(self):
        world = base_world()
        ents = world['initialGameState']['entities']
        ents['exmp0001'] = {'TriggerDefinition': {'name': 'Pasted', 'conditions': [], 'effects': []}, 'Template': {}}
        ents['exmp0002'] = None
        ents['exmp0003'] = {'id': 'exmp0003', 'components': ['Quest']}
        findings, = self.run_checker(world)
        shape = [f for f in findings if f['rule'] == 'entity-shape']
        self.assertEqual(len(shape), 1)
        self.assertEqual(shape[0]['severity'], 'error')
        self.assertEqual(len(shape[0]['items']), 3)
        self.assertIn('TriggerDefinition, Template sit at the top level', shape[0]['items'][0])
        self.assertIn('game-state.entity.schema', shape[0]['detail'])

    # ---- 2. Template ----
    def test_required_template_types_without_template_are_errors(self):
        world = base_world()
        ents = world['initialGameState']['entities']
        for comp in ('Quest', 'Trait'):
            del ents[first_with(world, comp)]['components']['Template']
        findings, = self.run_checker(world)
        tmpl = [f for f in findings if f['rule'] == 'template']
        self.assertEqual([f['severity'] for f in tmpl], ['error'])
        self.assertEqual(len(tmpl[0]['items']), 2)
        self.assertIn('unowned-entity', tmpl[0]['detail'])
        self.assertNotIn('template-optional', self.rules(findings))

    def test_template_optional_types_get_only_a_note(self):
        world = base_world()
        ents = world['initialGameState']['entities']
        for comp in ('StoryStart', 'PremadeCharacter', 'TriggerDefinition'):
            del ents[first_with(world, comp)]['components']['Template']
        findings, = self.run_checker(world)
        self.assertNotIn('template', self.rules(findings))
        note = [f for f in findings if f['rule'] == 'template-optional']
        self.assertEqual([f['severity'] for f in note], ['info'])
        self.assertEqual(len(note[0]['items']), 3)

    def test_download_wrapper_is_still_unwrapped(self):
        world = base_world()
        del world['initialGameState']['entities'][first_with(world, 'Quest')]['components']['Template']
        findings, = self.run_checker({'data': {'world': world}})
        self.assertIn('template', self.rules(findings, 'error'))

    # ---- 3. value types ----
    def npc_world(self, **fields):
        world = base_world()
        world['initialGameState']['entities'][first_with(world, 'NPC')]['components']['NPC'].update(fields)
        return world

    def test_npc_value_types(self):
        bad = [{'personality': 'gruff and protective'}, {'personality': ['gruff', 3]}, {'tier': 'legendary'}, {'tier': 3},
               {'initialRelationship': 101}, {'initialRelationship': -101}, {'initialRelationship': '40'}]
        good = [{'personality': ['gruff', 'protective']}, {'tier': 'elite'}, {'tier': 'weak'}, {'initialRelationship': 100},
                {'initialRelationship': -100}, {'initialRelationship': 0}]
        fields = {r['field'] for r in self.data['branches']['prod']['valueRules']}
        self.assertEqual(fields, {'personality', 'tier', 'initialRelationship'})
        for change, findings in zip(bad, self.run_checker(*[self.npc_world(**c) for c in bad])):
            hits = [f for f in findings if f['rule'] == 'field-types']
            self.assertEqual([f['severity'] for f in hits], ['error'], change)
            self.assertIn(next(iter(change)), hits[0]['title'])
        for change, findings in zip(good, self.run_checker(*[self.npc_world(**c) for c in good])):
            self.assertNotIn('field-types', self.rules(findings), change)

    # ---- 4. location bounds ----
    def location_world(self, branch='prod', size=None, **coords):
        world = base_world(branch)
        loc = world['initialGameState']['entities'][first_with(world, 'Location')]['components']
        target = loc['Transform']['position'] if 'Transform' in loc else loc['Location']
        target.update(coords)
        if size is not None:
            world['initialGameState']['locationSettings']['regionSize'] = size
        return world

    def test_location_outside_the_region_warns(self):
        cases = [({'x': 60}, None, True), ({'y': -51}, None, True), ({'x': 50}, None, False), ({'x': -50, 'y': 50}, None, False),
                 ({'x': 60}, 200, False), ({'x': 101}, 200, True)]
        for branch in ('prod', 'alpha'):
            if not self.data['branches'][branch]['mapBounds']:
                continue
            results = self.run_checker(*[self.location_world(branch, size, **coords) for coords, size, _ in cases], branch=branch)
            for (coords, size, warns), findings in zip(cases, results):
                hits = [f for f in findings if f['rule'] == 'map-bounds']
                self.assertEqual([f['severity'] for f in hits], ['warning'] if warns else [], (branch, coords, size))
                if warns:
                    self.assertIn('invalid-map', hits[0]['detail'])

    # ---- 5. all traits together (game-state.limit.traits) ----
    def trait_world(self, count, size, drop_requirements=False, emoji=0, same_name=False):
        """The starter world plus generated traits, the worlds POST /validate counted on 2026-12-27."""
        world = base_world()
        ents = world['initialGameState']['entities']
        for i in range(count):
            trait = {'traitNarrativeEffects': 'a' * (size - 2 * emoji) + '\U0001F600' * emoji,
                     'skills': [], 'attributes': [], 'resources': [], 'abilities': [], 'requirements': [], 'unlockedBy': [], 'excludedBy': []}
            if drop_requirements:
                del trait['requirements']
            ents['tr%06d' % i] = {'id': 'tr%06d' % i, 'components': {'Trait': trait, 'Name': {'name': 'Same' if same_name else 'Trait %d' % i},
                                  'Description': {'text': 'Raised on the water.'}, 'Template': {}}}
        return world

    def test_trait_total_matches_the_validator_count(self):
        # Validator overruns recorded on prod, beta and alpha, 2026-12-27, for these exact worlds (starter + generated traits):
        # 350 x 5,000 -> "by 69,368"; 700 x 2,500 -> "by 138,668"; 350 x 5,000 with 500 emoji each and no requirements ->
        # "by 69,368"; 350 x 5,000 that share one name -> "by 67,484"; 180 x 5,000 -> valid at publish.
        over, wide, mixed, same, under = self.run_checker(self.trait_world(350, 5000), self.trait_world(700, 2500),
                                                          self.trait_world(350, 5000, drop_requirements=True, emoji=500),
                                                          self.trait_world(350, 5000, same_name=True), self.trait_world(180, 5000))
        for findings, n in ((over, '69,368'), (wide, '138,668'), (mixed, '69,368'), (same, '67,484')):
            hits = [f for f in findings if f['rule'] == 'trait-total']
            self.assertEqual([f['severity'] for f in hits], ['error'])
            self.assertIn(n + ' characters over the 1,750,000', hits[0]['title'])
            self.assertIn('game-state.limit.traits', hits[0]['detail'])
        self.assertNotIn('trait-total', self.rules(under))

    def test_trait_total_warns_above_95_percent(self):
        # Each generated trait counts about 5,197 characters, so 320 of them land between 95% (1,662,500) and 1,750,000.
        near, = self.run_checker(self.trait_world(320, 5000))
        hits = [f for f in near if f['rule'] == 'trait-total']
        self.assertEqual([f['severity'] for f in hits], ['warning'])
        self.assertIn('2,625,000', hits[0]['detail'])
        for b in ('prod', 'beta', 'alpha'):
            self.assertNotIn('trait-total', self.rules(self.run_checker(base_world(b), branch=b)[0]))


    def test_empty_ids_in_triggers(self):
        def world(conditions=(), effects=()):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['conditions'], trigger['effects'] = list(conditions), list(effects)
            return w
        item = {'type': 'player-item', 'operator': 'greaterThan', 'value': 0}
        place = {'type': 'party-area', 'operator': 'equals'}
        cases = [
            (world([dict(item, item='')]), 1), (world([dict(item, item='item0001')]), 0),
            (world([dict(place, value='')]), 1), (world([dict(place, value='area0002')]), 0),
            (world([dict(place, operator='contains', value='')]), 0),  # an empty text to search for is not an id
            (world([{'type': 'action-text', 'operator': 'equals', 'value': ''}]), 0),
            (world([{'type': 'read-number', 'key': '', 'operator': 'equals', 'value': 1}]), 1),
            (world([], [{'type': 'player-resource', 'resource': '', 'operator': 'add', 'value': 5}]), 1),
            (world([], [{'type': 'quest-complete', 'questId': ''}]), 1),
            # The validator passes a blank trackId (prod and alpha, 2027-01-02), so it is a warning here and not a missing-family error.
            (world([], [{'type': 'music-track-set', 'trackId': ''}]), 1),
        ]
        for i, ((_, want), findings) in enumerate(zip(cases, self.run_checker(*[w for w, _ in cases]))):
            self.assertEqual(self.rules(findings, 'warning').count('empty-refs'), want, i)
            self.assertNotIn('gameplay-music.trigger-track-missing', json.dumps(findings), i)

    def test_text_values_over_the_publish_limit(self):
        def world(conditions=(), effects=()):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['conditions'], trigger['effects'] = list(conditions), list(effects)
            return w
        text = lambda v, t='action-text', op='contains': {'type': t, 'operator': op, 'value': v}
        # Same answers as POST /validate at publish, prod and alpha, 2026-12-30.
        cases = [
            (world([text('a' * 98)]), 0), (world([text('a' * 99)]), 1),
            (world([text('"' * 49)]), 0), (world([text('"' * 50)]), 1), (world([text('\\' * 50, op='regex')]), 1),
            (world([text('\u00e9' * 98)]), 0), (world([text('\U0001F600' * 49)]), 0), (world([text('\U0001F600' * 50)]), 1),
            (world([dict(text('a' * 99, 'read-string'), key='k')]), 1),
            (world([{'type': 'action', 'query': 'a' * 1000}]), 0), (world([{'type': 'action', 'query': 'a' * 1001}]), 1),
            (world([], [{'type': 'write-string', 'key': 'k', 'operator': 'set', 'value': 'a' * 99}]), 1),
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': 'https://images.aidungeon.com/user_content/' + 'a' * 100}]), 0),
            # Place links count without the host (539 passed, 540 failed), short ones as written (510, 511). 2027-01-02.
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': ('https://images.aidungeon.com/user_content/' + 'a' * 600)[:539]}]), 0),
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': ('https://images.aidungeon.com/user_content/' + 'a' * 600)[:540]}]), 1),
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': ('uploads/abcdefgh/' + 'a' * 600)[:510]}]), 0),
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': ('uploads/abcdefgh/' + 'a' * 600)[:511]}]), 1),
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': ('https://images.aidungeon.com/user_content/abcdefgh/images/uploads/' + 'a' * 600)[:559]}]), 0),
            (world([], [{'type': 'location-image', 'location': 'loc00001', 'value': ('https://images.aidungeon.com/user_content/abcdefgh/images/uploads/' + 'a' * 600)[:560]}]), 1),
        ]
        for i, ((_, want), findings) in enumerate(zip(cases, self.run_checker(*[w for w, _ in cases]))):
            self.assertEqual(self.rules(findings, 'warning').count('publish-limits'), want, i)

    def test_npc_selectors_stage_names_and_blank_text(self):
        def world(conditions=(), effects=()):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['conditions'], trigger['effects'] = list(conditions), list(effects)
            return w
        # Same answers as POST /validate, prod and alpha, 2026-12-31.
        scene = lambda who: {'type': 'npc-in-scene', 'npc': who, 'operator': 'equals', 'value': True}
        rel = lambda who: {'type': 'npc-relationship', 'npc': who, 'operator': 'add', 'value': 5}
        portrait = lambda who: {'type': 'npc-portrait', 'npc': who, 'operator': 'set', 'value': 'https://images.aidungeon.com/user_content/a.png'}
        stage = lambda v, op='equals': {'type': 'npc-relationship-stage', 'npc': 'npc00001', 'operator': op, 'value': v}
        cases = [
            ('npc-selector', 'error', world([], [rel('allSceneNPCs'), rel('allPartyNPCs')]), 0),
            ('trigger-refs', 'warning', world([], [rel('allSceneNPCs'), rel('allPartyNPCs')]), 0),
            ('npc-selector', 'error', world([scene('anySceneNPC')], [rel('satisfyingNPCs')]), 0),
            ('npc-selector', 'error', world([], [rel('satisfyingNPCs')]), 1),
            ('npc-selector', 'error', world([scene('anySceneNPC')], [rel('anySceneNPC')]), 1),
            ('npc-selector', 'error', world([scene('allSceneNPCs')]), 1),
            ('npc-selector', 'error', world([scene('anySceneNPC')], [portrait('satisfyingNPCs')]), 1),
            ('stage-name', 'warning', world([stage('Friendly')]), 0), ('stage-name', 'warning', world([stage('friendly')]), 1),
            ('stage-name', 'warning', world([stage('Frien', 'contains')]), 1), ('stage-name', 'warning', world([stage('^(Ally|Devoted)$', 'regex')]), 0),
            ('stage-name', 'warning', world([stage('')]), 1),
            ('empty-text', 'warning', world([{'type': 'story', 'query': ' '}]), 1), ('empty-text', 'warning', world([{'type': 'action', 'query': ''}]), 1),
            ('empty-text', 'warning', world([], [{'type': 'story', 'instruction': ''}]), 1),
            ('empty-text', 'warning', world([], [{'type': 'quest-next-step-set', 'questId': 'ques0001', 'text': ' ', 'source': 'objective'}]), 1),
            ('empty-text', 'warning', world([], [{'type': 'party-next-step-set', 'text': '', 'source': 'objective'}]), 1),
            ('empty-text', 'warning', world([], [{'type': 'party-next-step-set', 'text': 'x', 'source': 'objective'}]), 0),
            ('empty-text', 'warning', world([{'type': 'story', 'query': 'x'}], [{'type': 'story', 'instruction': 'x'}]), 0),
        ]
        for i, ((rule, severity, _, want), findings) in enumerate(zip(cases, self.run_checker(*[c[2] for c in cases]))):
            self.assertEqual(self.rules(findings, severity).count(rule), want, (i, rule))

    def test_array_values_and_flags_without_a_value(self):
        def world(effect):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['effects'] = [effect]
            return w
        # Same answers as POST /validate at publish, prod and alpha, 2026-12-31.
        arr = lambda v: {'type': 'write-array', 'key': 'clues', 'operator': 'set', 'value': v}
        flag = lambda **k: dict({'type': 'write-boolean', 'key': 'done'}, **k)
        arrays = [(['a' * 48, 'b' * 46], 1), (['a' * 48, 'b' * 45], 0), (['ab'] * 50, 1), ('a' * 98, 0), ('a' * 99, 1), ([], 0)]
        for (value, want), findings in zip(arrays, self.run_checker(*[world(arr(v)) for v, _ in arrays])):
            text = json.dumps(findings)
            self.assertEqual('write-array value (as JSON' in text, bool(want), (value, text[:400]))
        flags = [(flag(operator='set'), 1), (flag(operator='set', value=False), 0), (flag(operator='toggle'), 0)]
        for (effect, want), findings in zip(flags, self.run_checker(*[world(e) for e, _ in flags])):
            self.assertEqual(self.rules(findings, 'warning').count('flag-value'), want, effect)

    def test_place_effects_and_portrait_link_length(self):
        def world(effect):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['effects'] = [effect]
            return w
        w0 = base_world()
        place, area = first_with(w0, 'Location'), first_with(w0, 'Area')
        link = lambda n: ('https://images.aidungeon.com/user_content/' + 'a' * 600)[:n]
        image = lambda **k: dict({'type': 'location-image', 'location': place, 'operator': 'set', 'value': link(80)}, **k)
        portrait = lambda n: {'type': 'npc-portrait', 'npc': first_with(w0, 'NPC'), 'operator': 'set', 'value': link(n)}
        # Same answers as POST /validate, prod and alpha, 2027-01-02.
        cases = [
            (image(), 'error', 'location-image', 0), (image(area=area), 'error', 'location-image', 0),
            (image(area=''), 'error', 'location-image', 1), (image(area='zzzz9999'), 'error', 'location-image', 1),
            (portrait(510), 'error', 'portrait-url', 0), (portrait(511), 'error', 'portrait-url', 1),
            ({'type': 'known-entity', 'entity': place, 'operator': 'set'}, 'warning', 'flag-value', 1),
            ({'type': 'known-entity', 'entity': place, 'operator': 'set', 'value': False}, 'warning', 'flag-value', 0),
            ({'type': 'location-hidden', 'location': place, 'operator': 'set'}, 'warning', 'flag-value', 1),
            ({'type': 'location-hidden', 'location': place, 'operator': 'toggle'}, 'warning', 'flag-value', 0),
            ({'type': 'music-track-set', 'trackId': ''}, 'warning', 'empty-refs', 1),
            ({'type': 'music-track-set', 'trackId': 'Calm'}, 'warning', 'empty-refs', 0),
        ]
        for (effect, severity, rule, want), findings in zip(cases, self.run_checker(*[world(c[0]) for c in cases])):
            self.assertEqual(self.rules(findings, severity).count(rule), want, effect)

    def test_counters_divided_by_zero(self):
        def world(effect):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['effects'] = [dict({'type': 'write-number', 'key': 'round'}, **effect)]
            return w
        cases = [({'operator': 'divide', 'value': 0}, 1), ({'operator': 'divide', 'value': 2}, 0), ({'operator': 'multiply', 'value': 0}, 0), ({'operator': 'set', 'value': 0}, 0)]
        for (effect, want), findings in zip(cases, self.run_checker(*[world(e) for e, _ in cases])):
            self.assertEqual(self.rules(findings, 'warning').count('divide-zero'), want, effect)

    def test_regex_patterns_that_do_not_compile(self):
        def world(pattern, operator='regex'):
            w = base_world()
            trigger = w['initialGameState']['entities'][first_with(w, 'TriggerDefinition')]['components']['TriggerDefinition']
            trigger['conditions'] = [{'type': 'action-text', 'operator': operator, 'value': pattern}]
            return w
        # The validator passed all of these (all types, prod and alpha, 2026-12-30); only patterns that cannot compile warn.
        cases = [('([', 'regex', 1), ('^(a|b)$', 'regex', 0), ('/inn/i', 'regex', 0), ('([', 'contains', 0)]
        for (pattern, op, want), findings in zip(cases, self.run_checker(*[world(p, o) for p, o, _ in cases])):
            self.assertEqual(self.rules(findings, 'warning').count('regex-pattern'), want, (pattern, op))

    def test_item_tier_rules(self):
        good = base_world()
        tiers = good['initialGameState']['itemSettings']['tiers']
        self.assertEqual([f for f in self.run_checker(good)[0] if f['rule'] == 'item-tiers'], [])
        tiers['mundane'].update(description='d' * 1500, rarityGuidance='g' * 501)
        tiers['artisan']['displayName'] = ' mundane '
        tiers['special']['color'] = tiers['legendary']['color']
        tiers['Bad Key'] = dict(tiers['legendary'], displayName='Other', color='#fff')
        found = [f for f in self.run_checker(good)[0] if f['rule'] == 'item-tiers']
        self.assertEqual(len(found), 1)
        text = ' '.join(found[0]['items'])
        for part in ('2,001 characters', 'same display name as mundane', 'color too close to special', 'the key must be', 'six-digit hex'):
            self.assertIn(part, text)


if __name__ == '__main__':
    unittest.main()
