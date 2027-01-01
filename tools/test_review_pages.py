"""Tests for the 2026-12-09 review fixes on the HTML side: the Markdown :::details and [[pill]] syntax,
the one Template statement, record-page tidying, example snippets and the first-world download."""
import json
import re
import unittest

from wiki_common import ROOT, BRANCHES, template_rule, template_required, example_document, article_example
from wiki_markdown import Markdown
from reference import tidy, split_alpha

DOCS = ROOT / 'docs'


class MarkdownSyntaxTests(unittest.TestCase):
    def test_details_block_renders_collapsed_and_escaped(self):
        out = Markdown().render(':::details On alpha: the **same** places\nText with <b>tags</b> and `code`.\n\n- one\n- two\n:::\nAfter.')
        self.assertTrue(out.startswith('<details class="disclosure"><summary>On alpha: the <strong>same</strong> places</summary>'))
        self.assertIn('&lt;b&gt;tags&lt;/b&gt;', out)  # no raw HTML inside
        self.assertIn('<code>code</code>', out)
        self.assertIn('<ul><li>', out)
        self.assertIn('</details>\n<p>After.</p>', out)

    def test_unclosed_details_runs_to_the_end(self):
        out = Markdown().render(':::details Summary\nbody')
        self.assertIn('<summary>Summary</summary><p>body</p></details>', out)

    def test_pill_syntax_maps_kind_to_badge_class(self):
        md = Markdown()
        self.assertEqual(md.inline('[[Validator · prod · 2026-12-09]]'), '<span class="badge ev verified">Validator · prod · 2026-12-09</span>')
        self.assertEqual(md.inline('[[Official docs]]'), '<span class="badge ev">Official docs</span>')
        self.assertIn('class="badge ev warn"', md.inline('[[Not yet tested · isDefault]]'))
        self.assertIn('class="badge ev warn"', md.inline('[[Patch note — not yet tested · Alpha, Aug 19]]'))

    def test_unknown_pill_and_code_span_stay_text(self):
        md = Markdown()
        self.assertNotIn('badge', md.inline('[[Something else]]'))
        self.assertEqual(md.inline('`[[Validator]]`'), '<code>[[Validator]]</code>')
        self.assertNotIn('<script', md.inline('[[Validator <script>x</script>]]'))


class TemplateRuleTests(unittest.TestCase):
    def test_rule_names_the_probed_types(self):
        for b in BRANCHES:
            req = template_required(b)
            self.assertTrue({'Quest', 'Trait', 'QuestTrigger'} <= set(req), b)
            self.assertNotIn('StoryStart', req)
            rule = template_rule(b)
            for t in req:
                self.assertIn(t, rule)
            self.assertIn('unowned-entity', rule)

    def test_no_page_says_the_server_adds_template(self):
        if not DOCS.exists():
            self.skipTest('no build')
        hits = [p.relative_to(DOCS).as_posix() for p in DOCS.rglob('*.html') if re.search(r'server adds\s*(?:<code>)?\s*Template', p.read_text(encoding='utf-8'))]
        self.assertEqual(hits, [])

    def test_messages_page_gives_template_as_first_fix(self):
        if not (DOCS / 'api' / 'messages.json').exists():
            self.skipTest('no build')
        text = (DOCS / 'messages.html').read_text(encoding='utf-8')
        part = text.split('id="game-state-invariant-unowned-entity"', 1)[1][:3000]
        self.assertIn('Template', part)


class RecordTidyTests(unittest.TestCase):
    def test_dangling_lead_in_and_empty_heading_are_dropped(self):
        self.assertEqual(tidy('Surveyed fields (10 records) and validator facts:\n\n### Empty').strip(), '')
        self.assertEqual(tidy('### Empty\n\n### Next\n\n- keep me').strip(), '### Next\n\n- keep me')
        self.assertEqual(tidy('Intro:\n\n- a\n- b'), 'Intro:\n\n- a\n- b')

    def test_alpha_lines_split_out(self):
        shared, alpha = split_alpha('- Same on prod, beta and alpha.\n- On alpha, `Transform.parentId` holds the parent.\n- A plain line.')
        self.assertIn('Same on prod', shared)
        self.assertIn('A plain line', shared)
        self.assertIn('parentId', alpha)
        self.assertNotIn('parentId', shared)

    def test_record_page_has_one_required_wording_and_seen_column(self):
        page = DOCS / 'prod' / 'records' / 'NPC.html'
        if not page.exists():
            self.skipTest('no build')
        text = page.read_text(encoding='utf-8')
        table = text.split('id="fields"', 1)[1].split('</table>', 1)[0]
        self.assertIn('>Seen in<', table)
        self.assertNotRegex(table, r'optional \(seen in|not required by the probe|in practice yes')
        self.assertNotRegex(table, r'\[\d[\d,]*(?: / \d[\d,]*)?\]')  # bracketed survey counts moved to Seen in
        self.assertNotIn('Replaces the old', text.split('<main', 1)[-1].split('id="what-it-is"', 1)[0])


class ExampleTests(unittest.TestCase):
    def test_first_world_document_from_the_article(self):
        for b in BRANCHES:
            found = article_example('first-world', b)
            self.assertIsNotNone(found, b)
            state = json.loads((ROOT / 'skeleton' / b / 'world.json').read_text(encoding='utf-8'))['initialGameState']
            igs = example_document(state, {}, dict(found, base='blank'))
            self.assertIn('fwTrig01', igs['entities'])
            self.assertEqual(igs['entities']['fwTrig01']['id'], 'fwTrig01')
            self.assertIn('Template', igs['entities']['fwTrig01']['components'])

    def test_branch_blocks_replace_only_their_branch(self):
        npc = {b: article_example('first-world', b)['records']['fwNpc001'] for b in BRANCHES}
        self.assertNotIn('Placement', npc['prod'])
        self.assertIn('Placement', npc['beta'])
        self.assertIn('Placement', npc['alpha'])

    def test_first_world_download_published_and_valid(self):
        for b in BRANCHES:
            feats = json.loads((ROOT / 'sources' / b / 'examples' / 'features.json').read_text(encoding='utf-8'))['features']
            fw = next((f for f in feats if f['slug'] == 'first-world'), None)
            self.assertIsNotNone(fw, b)
            self.assertTrue(fw['validation']['draft']['valid'] and fw['validation']['publish']['valid'], b)
            if DOCS.exists():
                self.assertTrue((DOCS / 'api' / b / 'examples' / 'first-world-world.json').exists(), b)

    def test_example_snippets_are_full_entities(self):
        page = DOCS / 'examples.html'
        if not page.exists():
            self.skipTest('no build')
        text = page.read_text(encoding='utf-8')
        self.assertIn('&quot;components&quot;: {', text)
        self.assertIn('&quot;id&quot;: &quot;exmp0001&quot;', text)


class MachineMarkdownTests(unittest.TestCase):
    def test_details_and_pills_become_plain_markdown(self):
        from wiki_common import machine_md
        out = machine_md(':::details On alpha\nBody [[Validator]].\n:::\n```\n[[kept]]\n:::\n```')
        self.assertEqual(out, '**On alpha**\nBody [Validator].\n```\n[[kept]]\n:::\n```')

    def test_no_raw_syntax_in_machine_files(self):
        if not DOCS.exists():
            self.skipTest('no build')
        for p in list((DOCS / 'api').rglob('*.md')):
            text = re.sub(r'```.*?```', '', p.read_text(encoding='utf-8'), flags=re.S)
            self.assertNotRegex(text, r'(?m)^:::', p.as_posix())


if __name__ == '__main__':
    unittest.main()
