"""Which record types does the validator reject without "Template": {}? POST /validate only (read-only), all three branches.

Base = the blank world + the starter records + an Arc, Objective, QuestTrigger and NarrativeEvent from the articles'
validated examples (quests-and-arcs, narrative-events). For each type that carries Template there, drop Template from
one record of that type and validate at the draft and publish stages. Nothing is saved.
Output: sources/<branch>/examples/template.json (read by the build for the one Template rule every page states).

Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/probe_template.py
"""
import json, os, re, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from fetch_sources import BRANCHES, call  # noqa
from wiki_common import named_roles, split_named  # noqa

KEY = Path(os.environ['VOYAGE_KEY_FILE']).read_text().strip()


def blocks(path):
    text = (ROOT / path).read_text(encoding='utf-8')
    for m in re.finditer(r'```json\n(.*?)\n```', text, re.S):
        try:
            yield json.loads(m.group(1))
        except ValueError:
            pass


def extras():
    out = {}
    for b in blocks('content/guides/quests-and-arcs.md'):
        if isinstance(b, dict) and 'arc00001' in b:
            out.update(b)
    for b in blocks('content/guides/narrative-events.md'):
        if isinstance(b, dict) and 'evnt0001' in b:
            out.update(b)
    return out


def validate(base, igs, stage):
    res = json.loads(call(base + '/validate', KEY, {'stage': stage, 'world': {'shortId': 'BLANK-SKELETON', 'initialGameState': igs}}))
    d = res.get('data', res)
    return d


def main():
    results = {}
    ext = extras()
    for b, base in BRANCHES.items():
        world = json.loads((ROOT / 'skeleton' / b / 'world.json').read_text(encoding='utf-8'))
        starter = json.loads((ROOT / 'sources' / b / 'examples' / 'starter.json').read_text(encoding='utf-8'))
        igs = world['initialGameState']
        igs['entities'].update(json.loads(json.dumps(starter['entities'])))
        igs['entities'].update(json.loads(json.dumps(ext)))
        targets = {}
        for k, v in igs['entities'].items():
            comps = v['components']
            if 'Template' in comps:
                main_ = [c for c in comps if c not in ('Template', 'Order')]
                if main_ and main_[0] not in targets:
                    targets[main_[0]] = k
        rb = results[b] = {'targets': targets, 'baseline': {}, 'without': {}}
        if named_roles(starter):
            # the branch keeps these record types' names and text in the Name and Description components (see
            # build_examples.starter_for); the articles' examples use the older fields, so convert them the same way
            igs['entities'] = split_named(igs['entities'], named_roles(starter))
        for stage in ('draft', 'publish'):
            d = validate(base, igs, stage)
            rb['baseline'][stage] = {'valid': d.get('valid'), 'errors': len(d.get('errors') or []), 'warnings': len(d.get('warnings') or []),
                                     'codes': sorted({e.get('code') for e in (d.get('errors') or []) + (d.get('warnings') or []) if isinstance(e, dict)})}
            print(b, 'baseline', stage, rb['baseline'][stage], flush=True)
            if rb['baseline'][stage]['valid'] is not True:
                raise SystemExit('%s baseline is not valid at %s (%s): rebuild sources/%s/examples/starter.json first (build_examples.py); '
                                 'nothing written' % (b, stage, rb['baseline'][stage], b))
        for t, eid in sorted(targets.items()):
            g = json.loads(json.dumps(igs))
            del g['entities'][eid]['components']['Template']
            rb['without'][t] = {'id': eid}
            for stage in ('draft', 'publish'):
                d = validate(base, g, stage)
                errs = [e for e in (d.get('errors') or []) if isinstance(e, dict)]
                warns = [e for e in (d.get('warnings') or []) if isinstance(e, dict)]
                rb['without'][t][stage] = {'valid': d.get('valid'), 'errors': [{'code': e.get('code'), 'message': e.get('message'), 'path': e.get('path')} for e in errs],
                                           'warnings': len(warns)}
                print(b, t, stage, d.get('valid'), [e.get('code') for e in errs], flush=True)
                time.sleep(0.3)
    write_results(time.strftime('%Y-%m-%d'), results)


def write_results(day, results):
    for b, rb in results.items():
        required = sorted(t for t, r in rb['without'].items() if not r['draft']['valid'] or not r['publish']['valid'])
        out = {'probe': 'blank world + starter records (+ Arc, Objective, QuestTrigger, NarrativeEvent); Template dropped from one record per type; POST /validate draft and publish',
               'date': day, 'branch': b, 'baseline': rb['baseline'], 'required': required,
               'not_required': sorted(t for t in rb['without'] if t not in required), 'results': rb['without']}
        p = ROOT / 'sources' / b / 'examples' / 'template.json'
        p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + chr(10), encoding='utf-8')
        print('wrote', p, 'required:', ', '.join(required))


if __name__ == '__main__':
    main()
