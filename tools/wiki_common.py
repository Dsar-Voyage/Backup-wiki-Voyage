"""Offline source readers shared by the wiki tools (Python 3.9, stdlib only)."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRANCHES = ('prod', 'beta', 'alpha')
SITE_NAME = 'Voyage Community Wiki'
REPO_URL = 'https://github.com/Dsar-Voyage/Backup-wiki-Voyage'
METHODS = ('get', 'post', 'put', 'patch', 'delete', 'options', 'head', 'trace')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def public_text(value):
    # Documentation sometimes includes a key-format example. Never publish that
    # prefix (or a credential accidentally included in an otherwise public input).
    return re.sub(r'sk-voyage[^\s\"\'<>`\\]*', '[redacted API key]', str(value), flags=re.I)


def public_data(value):
    if isinstance(value, str):
        return public_text(value)
    if isinstance(value, dict):
        return {public_text(k): public_data(v) for k, v in value.items()}
    if isinstance(value, list):
        return [public_data(v) for v in value]
    return value


def json_text(value):
    return json.dumps(public_data(value), ensure_ascii=False, indent=2) + '\n'


def slug(value):
    return re.sub(r'[^\w-]+', '-', str(value).lower(), flags=re.UNICODE).strip('-') or 'section'


def guide_sections(text):
    """Split headings outside fences, retaining hierarchy and duplicate headings."""
    result, current, fence = [], None, None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            if fence is None:
                fence = marker[1][0]
            elif marker[1][0] == fence:
                fence = None
        heading = None if fence else re.match(r'^(#{1,6})\s+(.+?)\s*#*$', line)
        if heading:
            current = {'title': heading[2], 'level': len(heading[1]), 'lines': []}
            result.append(current)
        elif current:
            current['lines'].append(line)
    counts = {}
    for item in result:
        base = slug(item['title'])
        counts[base] = counts.get(base, 0) + 1
        item['id'] = base + ('-' + str(counts[base]) if counts[base] > 1 else '')
        item['text'] = '\n'.join(item.pop('lines')).strip()
    return result


def components_from_guide(text):
    found = {}
    for line in text.splitlines():
        cells = [x.strip().replace('`', '') for x in line.strip().strip('|').split('|')]
        if len(cells) == 4 and cells[3].lower() == 'yes':
            name = cells[0]
            if re.fullmatch(r'[A-Za-z][A-Za-z0-9]*', name):
                found[name] = {'name': name, 'old_list': cells[1],
                               'world_definition': cells[2].lower() == 'yes', 'creator_editable': True}
    if not found:
        raise ValueError('No creator-editable component table found in guide')
    return found


def resolve_ref(spec, obj):
    seen = set()
    while isinstance(obj, dict) and '$ref' in obj and obj['$ref'].startswith('#/'):
        ref = obj['$ref']
        if ref in seen:
            break
        seen.add(ref)
        node = spec
        for part in ref[2:].split('/'):
            node = node[part.replace('~1', '/').replace('~0', '~')]
        obj = dict(node, **{k: v for k, v in obj.items() if k != '$ref'})
    return obj


def schema_refs(value):
    refs = set()
    if isinstance(value, dict):
        if '$ref' in value:
            refs.add(value['$ref'])
        for child in value.values():
            refs.update(schema_refs(child))
    elif isinstance(value, list):
        for child in value:
            refs.update(schema_refs(child))
    return sorted(refs)


def operations(spec):
    result = {}
    for path, raw_item in sorted(spec.get('paths', {}).items()):
        item = resolve_ref(spec, raw_item)
        for method in METHODS:
            if method not in item:
                continue
            op = dict(item[method])
            # Operation parameters override matching path-level parameters.
            params = {}
            for raw in item.get('parameters', []) + op.get('parameters', []):
                param = resolve_ref(spec, raw)
                params[(param.get('in'), param.get('name'))] = param
            op['parameters'] = [params[k] for k in sorted(params)]
            if 'requestBody' in op:
                op['requestBody'] = resolve_ref(spec, op['requestBody'])
            op['responses'] = {k: resolve_ref(spec, v) for k, v in op.get('responses', {}).items()}
            for inherited in ('servers', 'security'):
                if inherited not in op:
                    op[inherited] = item.get(inherited, spec.get(inherited, []))
            result[method.upper() + ' ' + path] = op
    return result


def load_branch(branch):
    src = ROOT / 'sources' / branch
    guide = (src / 'agent-guide.md').read_text(encoding='utf-8-sig')
    world = read_json(ROOT / 'skeleton' / branch / 'world.json')
    state = world['initialGameState']
    spec = read_json(src / 'openapi.json')
    return {'branch': branch, 'world': world, 'state': state, 'spec': spec,
            'version': read_json(ROOT / 'skeleton' / branch / 'version.json'),
            'guide': guide, 'sections': guide_sections(guide),
            'components': components_from_guide(guide),
            'settings': {k: v for k, v in state.items() if k != 'entities'},
            'probes': {p.stem: read_json(p) for p in sorted((src / 'probes').glob('*.json'))},
            'validation': {stage: read_json(src / ('validate_blank_' + stage + '.json')).get('data', {})
                           for stage in ('draft', 'publish')},
            'operations': operations(spec),
            'survey': read_json(ROOT / 'data' / 'fields' / (branch + '.json')) if (ROOT / 'data' / 'fields' / (branch + '.json')).exists() else None,
            'starter': read_json(src / 'examples' / 'starter.json') if (src / 'examples' / 'starter.json').exists() else None,
            'links': (read_json(src / 'examples' / 'links.json') if (src / 'examples' / 'links.json').exists() else {}).get('links', []),
            'vocab': (read_json(src / 'examples' / 'vocab.json') if (src / 'examples' / 'vocab.json').exists() else {}).get('lists', []),
            'last_checked': read_json(src / 'fetched.json').get('fetched_at') if (src / 'fetched.json').exists() else None}


def version_summary(branch):
    return {'document': {k: branch['state'].get(k) for k in ('heroesVersion', 'compatibilityRevision')},
            'savedVersion': branch['version'].get('savedVersion'),
            'pendingVersionUpgrade': branch['version'].get('pendingVersionUpgrade'),
            'apiVersion': branch['spec'].get('info', {}).get('version'), 'last_checked': branch['last_checked']}


def input_manifest():
    """Explicit public allowlist. Never traverse the repository or local/."""
    paths = [ROOT / 'data' / 'fields' / (b + '.json') for b in BRANCHES if (ROOT / 'data' / 'fields' / (b + '.json')).exists()]
    for branch in BRANCHES:
        paths += [p for p in (ROOT / 'sources' / branch / 'examples' / n for n in ('starter.json', 'links.json', 'vocab.json', 'features.json', 'conditions.json', 'effects.json')) if p.exists()]
        paths += [ROOT / 'sources' / branch / name for name in
                  ('openapi.json', 'agent-guide.md', 'validate_blank_draft.json', 'validate_blank_publish.json')]
        paths += list((ROOT / 'sources' / branch / 'probes').glob('*.json'))
        paths += [ROOT / 'skeleton' / branch / name for name in ('world.json', 'version.json')]
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}


def issue_list(probe, kind='errors'):
    issues = probe.get(kind) or []
    return issues if isinstance(issues, list) else [issues]


def required_issues(probe, component, baseline, split_companions=False):
    """Missing-property errors vs everything else. With split_companions, alpha v39 '<Component> requires X.' invariants
    (a companion component the entity must also carry) are returned as a third list instead of as required fields."""
    baseline_keys = {json.dumps(x, sort_keys=True) for x in issue_list(baseline)}
    required, other, companions = [], [], []
    for item in issue_list(probe):
        if json.dumps(item, sort_keys=True) in baseline_keys:
            continue
        path, message = str(item.get('path', '')), str(item.get('message', ''))
        if re.match(r'^' + re.escape(component) + r' requires [A-Z]\w*\.$', message):  # alpha v39 companion components
            (companions if split_companions else other).append(item)
            continue
        if ('.components.' + component + '.') in path and 'undefined' in message:
            required.append(item)
        else:
            other.append(item)
    return (required, other, companions) if split_companions else (required, other)
