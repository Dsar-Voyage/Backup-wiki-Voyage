"""Compare checked-in Voyage branch snapshots. No network or dependencies."""
import difflib
import json
from wiki_common import ROOT, BRANCHES, load_branch, version_summary, input_manifest, json_text, issue_list


def changes(before, after, parts=()):
    """Lossless leaf changes; presence flags distinguish missing from JSON null."""
    if json.dumps(before, sort_keys=True) == json.dumps(after, sort_keys=True):
        return []
    if isinstance(before, dict) and isinstance(after, dict):
        out = []
        for key in sorted(set(before) | set(after)):
            path = parts + (key,)
            if key not in before or key not in after:
                out.append(change(path, before.get(key), after.get(key), key in before, key in after))
            else:
                out.extend(changes(before[key], after[key], path))
        return out
    # Lists are kept together so ordering changes and empty lists remain clear.
    return [change(parts, before, after)]


def change(parts, before, after, before_exists=True, after_exists=True):
    return {'path': '$' + ''.join('.' + p for p in parts), 'parts': list(parts),
            'kind': 'added' if not before_exists else 'removed' if not after_exists else 'changed',
            'before_exists': before_exists, 'after_exists': after_exists, 'before': before, 'after': after}


def named_diff(before, after, detail=False):
    result = {'added': [], 'removed': [], 'changed': []}
    for name in sorted(set(before) | set(after)):
        if name not in before:
            result['added'].append({'name': name, 'after': after[name]})
        elif name not in after:
            result['removed'].append({'name': name, 'before': before[name]})
        elif changes(before[name], after[name]):
            item = {'name': name, 'changes': changes(before[name], after[name])}
            if detail:
                item.update(before=before[name], after=after[name])
            result['changed'].append(item)
    return result


def guide_diff(a, b, left, right):
    old = {s['id']: s for s in a}
    new = {s['id']: s for s in b}
    result = []
    for key in dict.fromkeys(list(old) + list(new)):
        x, y = old.get(key), new.get(key)
        if x == y:
            continue
        full = list(difflib.unified_diff((x or {}).get('text', '').splitlines(),
                    (y or {}).get('text', '').splitlines(), fromfile=left, tofile=right, n=2, lineterm=''))
        # Short excerpts only: the full official guide is never mirrored.
        limit = 32
        excerpt = [line[:260] + (' …' if len(line) > 260 else '') for line in full[:limit]]
        result.append({'section': (y or x)['title'], 'id': key,
                       'kind': 'added' if x is None else 'removed' if y is None else 'changed',
                       'hunk': '\n'.join(excerpt),
                       'truncated': len(full) > limit or any(len(line) > 260 for line in full)})
    return result


def compare(left, right):
    a, b = load_branch(left), load_branch(right)
    probes = []
    for name in sorted(set(a['probes']) | set(b['probes'])):
        result = {'component': name}
        for kind in ('errors', 'warnings'):
            aa = {json.dumps(x, sort_keys=True): x for x in issue_list(a['probes'].get(name, {}), kind)}
            bb = {json.dumps(x, sort_keys=True): x for x in issue_list(b['probes'].get(name, {}), kind)}
            result[kind] = {'only_before': [aa[k] for k in sorted(aa.keys() - bb.keys())],
                            'only_after': [bb[k] for k in sorted(bb.keys() - aa.keys())]}
        if any(result[k]['only_before'] or result[k]['only_after'] for k in ('errors', 'warnings')):
            probes.append(result)
    return {'from': left, 'to': right, 'versions': {left: version_summary(a), right: version_summary(b)},
            'openapi': {'paths': {'added': sorted(b['spec']['paths'].keys() - a['spec']['paths'].keys()),
                                  'removed': sorted(a['spec']['paths'].keys() - b['spec']['paths'].keys())},
                        'operations': named_diff(a['operations'], b['operations']),
                        'schemas': named_diff(a['spec'].get('components', {}).get('schemas', {}),
                                              b['spec'].get('components', {}).get('schemas', {})),
                        'metadata': changes({k: v for k, v in a['spec'].items() if k not in ('paths', 'components')},
                                            {k: v for k, v in b['spec'].items() if k not in ('paths', 'components')}),
                        'other_components': changes({k: v for k, v in a['spec'].get('components', {}).items() if k != 'schemas'},
                                                    {k: v for k, v in b['spec'].get('components', {}).items() if k != 'schemas'})},
            'guide': guide_diff(a['sections'], b['sections'], left, right), 'probes': probes,
            'component_catalog': named_diff(a['components'], b['components']),
            'skeleton': changes(a['settings'], b['settings'], ('initialGameState',)),
            'starter_records': changes(a['state']['entities'], b['state']['entities'], ('initialGameState', 'entities')),
            'world_metadata': changes({k: v for k, v in a['world'].items() if k != 'initialGameState'},
                                      {k: v for k, v in b['world'].items() if k != 'initialGameState'}),
            'validation': changes(a['validation'], b['validation'])}


def main():
    data = {'format_version': 1, 'source_sha256': input_manifest(),
            'pairs': {a + '->' + b: compare(a, b) for a, b in (('prod', 'beta'), ('prod', 'alpha'), ('beta', 'alpha'))}}
    target = ROOT / 'data/diff.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json_text(data), encoding='utf-8')
    for name, pair in data['pairs'].items():
        print('%s: %d setting changes, %d probe differences, %d guide sections' %
              (name, len(pair['skeleton']), len(pair['probes']), len(pair['guide'])))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
