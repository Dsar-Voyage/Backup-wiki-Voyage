"""Field history: a dated log of what changed in Voyage's official sources, per branch.

Each run takes a fingerprint of every branch's official inputs (the Creator API description, the creator-editable
component table in the agent guide, and the blank world's settings and document version), compares it with the
fingerprint stored at the last run, and appends a dated entry for anything added or removed. Only names are kept
(endpoints, schema fields, component names, the components each record type uses, setting keys); no descriptions or
authored text. A new area in the fingerprint is stored without an entry the first time (nothing to compare with).

Older entries come from dated copies of the official Creator API description that were saved before this wiki
existed (--backfill). Their fetch host was not recorded, so they are labelled as API description copies rather than
as one branch.

Usage:
  python -X utf8 tools/schema_history.py                 # daily: compare each branch with its stored fingerprint
  python -X utf8 tools/schema_history.py --backfill DATE=PATH [DATE=PATH ...]
Output: data/history.json
"""
import datetime
import json
import sys
from pathlib import Path

from wiki_common import ROOT, BRANCHES, read_json, components_from_guide, guide_component_lists, operations, resolve_ref

OUT = ROOT / 'data' / 'history.json'
METHODS = {'get', 'post', 'put', 'patch', 'delete'}


def schema_fields(spec):
    """Schema name -> sorted field paths, two levels deep (nested objects and list items through $ref)."""
    result = {}
    schemas = (spec.get('components') or {}).get('schemas') or {}

    def walk(node, prefix, depth, out, seen):
        node = resolve_ref(spec, node) if isinstance(node, dict) else node
        if not isinstance(node, dict) or depth > 2:
            return
        for combo in ('allOf', 'oneOf', 'anyOf'):
            for part in node.get(combo) or []:
                walk(part, prefix, depth, out, seen)
        if node.get('type') == 'array' and isinstance(node.get('items'), dict):
            walk(node['items'], prefix + '[]' if prefix else prefix, depth, out, seen)
        for key, child in (node.get('properties') or {}).items():
            path = prefix + '.' + key if prefix else key
            out.add(path)
            ref = child.get('$ref') if isinstance(child, dict) else None
            if ref in seen:
                continue
            walk(child, path, depth + 1, out, seen | ({ref} if ref else set()))

    for name, schema in schemas.items():
        out = set()
        walk(schema, '', 1, out, {'#/components/schemas/' + name})
        result[name] = sorted(out)
    return result


def type_components(guide):
    """The guide's "Components each type uses" list as names: "GameMode: Name (required)"."""
    return sorted('%s: %s (%s)' % (t, c, kind) for t, lists in guide_component_lists(guide).items()
                  for kind in ('required', 'optional') for c in lists[kind])


def fingerprint(spec, guide=None, world=None):
    fp = {'apiVersion': (spec.get('info') or {}).get('version'),
          'endpoints': sorted(operations(spec)),
          'schemas': schema_fields(spec)}
    if guide is not None:
        fp['components'] = sorted(components_from_guide(guide))
        fp['type_components'] = type_components(guide)
    if world is not None:
        state = world['initialGameState']
        fp['settings'] = sorted(k for k in state if k not in ('entities', 'heroesVersion', 'compatibilityRevision'))
        fp['document'] = 'V%s rev %s' % (state.get('heroesVersion'), state.get('compatibilityRevision'))
    return fp


def flat(fp):
    """Area -> set of names, for diffing."""
    areas = {'Endpoints': set(fp.get('endpoints') or [])}
    areas['Schemas'] = set(fp.get('schemas') or {})
    areas['Schema fields'] = {name + '.' + f for name, fields in (fp.get('schemas') or {}).items() for f in fields}
    if 'components' in fp:
        areas['Components'] = set(fp['components'])
    if 'type_components' in fp:
        areas['Components each record type uses'] = set(fp['type_components'])
    if 'settings' in fp:
        areas['World settings'] = set(fp['settings'])
    return areas


def diff(old, new):
    changes = []
    a, b = flat(old), flat(new)
    new_schemas = b['Schemas'] - a['Schemas']
    gone_schemas = a['Schemas'] - b['Schemas']
    for area in b:
        if area not in a:
            continue
        added, removed = sorted(b[area] - a[area]), sorted(a[area] - b[area])
        if area == 'Schema fields':
            # Fields of a schema that appeared or disappeared as a whole are listed with the schema, not one by one.
            added = [x for x in added if x.split('.', 1)[0] not in new_schemas]
            removed = [x for x in removed if x.split('.', 1)[0] not in gone_schemas]
        if added or removed:
            changes.append({'area': area, 'added': added, 'removed': removed})
    for key, label in (('apiVersion', 'API version'), ('document', 'Blank world document')):
        if key in old and key in new and old[key] != new[key]:
            changes.append({'area': label, 'from': old[key], 'to': new[key]})
    return changes


def summary(fp):
    parts = ['API %s' % fp.get('apiVersion'), '%d endpoints' % len(fp['endpoints']), '%d schemas' % len(fp['schemas'])]
    if 'components' in fp:
        parts.append('%d creator-editable components' % len(fp['components']))
    if 'settings' in fp:
        parts.append('%d world settings' % len(fp['settings']))
    if 'document' in fp:
        parts.append('blank world ' + fp['document'])
    return ', '.join(parts)


def load():
    if OUT.exists():
        return read_json(OUT)
    return {'about': 'Dated changes to Voyage\'s official sources, built by tools/schema_history.py. Names only.',
            'state': {}, 'events': []}


def save(history):
    history['events'].sort(key=lambda e: (e['date'], e.get('order', 0)), reverse=True)
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(history, ensure_ascii=False, indent=1, sort_keys=True) + '\n')


def backfill(pairs):
    history = load()
    history['events'] = [e for e in history['events'] if e.get('scope') != 'api-copy']
    chain = sorted(pairs)
    prev = None
    for order, (date, path) in enumerate(chain):
        fp = fingerprint(read_json(Path(path)))
        if prev is None:
            history['events'].append({'date': date, 'scope': 'api-copy', 'order': order, 'kind': 'baseline',
                                      'apiVersion': fp['apiVersion'], 'summary': summary(fp), 'changes': []})
        else:
            changes = diff(prev, fp)
            if changes:
                history['events'].append({'date': date, 'scope': 'api-copy', 'order': order, 'kind': 'change',
                                          'apiVersion': fp['apiVersion'], 'summary': summary(fp), 'changes': changes})
        prev = fp
    history['backfill_last'] = prev
    save(history)
    print('backfilled', len(chain), 'copies')


def daily():
    history = load()
    today = datetime.datetime.utcnow().strftime('%Y-%m-%d')
    for order, b in enumerate(BRANCHES):
        src = ROOT / 'sources' / b
        fp = fingerprint(read_json(src / 'openapi.json'), (src / 'agent-guide.md').read_text(encoding='utf-8-sig'),
                         read_json(ROOT / 'skeleton' / b / 'world.json'))
        old = history['state'].get(b)
        if old is None:
            event = {'date': today, 'scope': b, 'order': order, 'kind': 'baseline', 'apiVersion': fp['apiVersion'],
                     'summary': summary(fp), 'changes': []}
            last = history.get('backfill_last')
            if last:  # what changed since the newest saved copy of the API description
                event['since_copy'] = diff(last, {k: fp[k] for k in ('apiVersion', 'endpoints', 'schemas')})
            history['events'].append(event)
        else:
            changes = diff(old, fp)
            if changes:
                history['events'].append({'date': today, 'scope': b, 'order': order, 'kind': 'change',
                                          'apiVersion': fp['apiVersion'], 'summary': summary(fp), 'changes': changes})
        history['state'][b] = fp
    save(history)
    print('history:', len(history['events']), 'entries')


if __name__ == '__main__':
    if sys.argv[1:2] == ['--backfill']:
        backfill([tuple(a.split('=', 1)) for a in sys.argv[2:]])
    else:
        daily()
