"""Value types and ranges the World checker tests: what does the validator say about a wrong value? POST /validate only
(read-only), all three branches. Nothing is saved.

Base = the blank world + the starter records (the same document tools/probe_template.py starts from). Each case changes
one field of one starter record and validates at the draft and publish stages:
  - NPC `personality` as a string, a list of strings, a list with a number;
  - NPC `tier` with a surveyed value, an unknown value and a number;
  - NPC `initialRelationship` at 100, -100, 101, -101 and as a string;
  - Location coordinates at the region bound (50 from the center with the blank world's regionSize 100), past it,
    and past it with a larger regionSize (v38: Location.x / Location.y; v39: Transform.position).
Output: sources/<branch>/examples/field_types.json (read by build_site.checker_page for the checker's type rules).

Usage: VOYAGE_KEY_FILE=<key file> python -X utf8 tools/probe_field_types.py
"""
import json, os, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from fetch_sources import BRANCHES, call  # noqa
from wiki_common import NAMED_MOVES  # noqa

KEY = Path(os.environ['VOYAGE_KEY_FILE']).read_text().strip()
PROBE = ('blank world + starter records; one field of one starter record changed per case; POST /validate draft and publish')


def npc_components(igs):
    return next(e['components'] for e in igs['entities'].values() if 'NPC' in (e.get('components') or {}))


def set_npc(field, value):
    """The field where the branch keeps it: on NPC, or on the component NAMED_MOVES names once the starter's NPC has a
    Name component (alpha revision 30: NPC.tier -> NPCScaling.tier)."""
    def change(igs):
        comps = npc_components(igs)
        moved = {old: (comp, new) for old, comp, new in NAMED_MOVES['NPC']} if 'Name' in comps else {}
        comp, name = moved.get(field, ('NPC', field))
        comps.setdefault(comp, {})[name] = value
    return change


def set_location(axis, value, region_size=None):
    """v38: Location.<axis>; v39: Transform.position.<axis> (the location's Transform, parented to its region)."""
    def change(igs):
        loc = next(e['components'] for e in igs['entities'].values() if 'Location' in (e.get('components') or {}))
        if isinstance(loc.get('Transform'), dict):
            loc['Transform']['position'][axis] = value
        else:
            loc['Location'][axis] = value
        if region_size is not None:
            igs['locationSettings']['regionSize'] = region_size
    return change


CASES = [
    ('npc-personality-string', 'NPC personality = "gruff"', set_npc('personality', 'gruff')),
    ('npc-personality-list', 'NPC personality = ["gruff", "kind"]', set_npc('personality', ['gruff', 'kind'])),
    ('npc-personality-number-item', 'NPC personality = ["gruff", 3]', set_npc('personality', ['gruff', 3])),
    ('npc-tier-known', 'NPC tier = "elite"', set_npc('tier', 'elite')),
    ('npc-tier-unknown', 'NPC tier = "legendary"', set_npc('tier', 'legendary')),
    ('npc-tier-number', 'NPC tier = 3', set_npc('tier', 3)),
    ('npc-relationship-100', 'NPC initialRelationship = 100', set_npc('initialRelationship', 100)),
    ('npc-relationship-minus-100', 'NPC initialRelationship = -100', set_npc('initialRelationship', -100)),
    ('npc-relationship-101', 'NPC initialRelationship = 101', set_npc('initialRelationship', 101)),
    ('npc-relationship-minus-101', 'NPC initialRelationship = -101', set_npc('initialRelationship', -101)),
    ('npc-relationship-string', 'NPC initialRelationship = "40"', set_npc('initialRelationship', '40')),
    ('location-x-50', 'Location x = 50 (regionSize 100)', set_location('x', 50)),
    ('location-x-51', 'Location x = 51 (regionSize 100)', set_location('x', 51)),
    ('location-y-minus-51', 'Location y = -51 (regionSize 100)', set_location('y', -51)),
    ('location-x-60-size-200', 'Location x = 60 with regionSize 200', set_location('x', 60, 200)),
]


def validate(base, igs, stage):
    res = json.loads(call(base + '/validate', KEY, {'stage': stage, 'world': {'shortId': 'BLANK-SKELETON', 'initialGameState': igs}}))
    d = res.get('data', res)
    keep = lambda items: [{'code': e.get('code'), 'message': e.get('message'), 'path': e.get('path')} for e in (items or []) if isinstance(e, dict)]
    return {'valid': d.get('valid'), 'errors': keep(d.get('errors')), 'warnings': keep(d.get('warnings'))}


def main():
    day = time.strftime('%Y-%m-%d')
    for b, base in BRANCHES.items():
        world = json.loads((ROOT / 'skeleton' / b / 'world.json').read_text(encoding='utf-8'))
        starter = json.loads((ROOT / 'sources' / b / 'examples' / 'starter.json').read_text(encoding='utf-8'))
        igs = world['initialGameState']
        igs['entities'].update(json.loads(json.dumps(starter['entities'])))
        out = {'probe': PROBE, 'date': day, 'branch': b, 'baseline': {}, 'cases': {}}
        for stage in ('draft', 'publish'):
            out['baseline'][stage] = validate(base, igs, stage)
            print(b, 'baseline', stage, out['baseline'][stage]['valid'], flush=True)
            if out['baseline'][stage]['valid'] is not True:
                raise SystemExit('%s baseline is not valid at %s: rebuild sources/%s/examples/starter.json first (build_examples.py); nothing written' % (b, stage, b))
        for name, change, mutate in CASES:
            g = json.loads(json.dumps(igs))
            mutate(g)
            row = out['cases'][name] = {'change': change}
            for stage in ('draft', 'publish'):
                row[stage] = validate(base, g, stage)
                print(b, name, stage, row[stage]['valid'], [e['code'] for e in row[stage]['errors'] + row[stage]['warnings']], flush=True)
                time.sleep(0.3)
        p = ROOT / 'sources' / b / 'examples' / 'field_types.json'
        p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + chr(10), encoding='utf-8')
        print('wrote', p)


if __name__ == '__main__':
    main()
