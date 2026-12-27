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


def omitted_by_starter(starter, name):
    """Fields that some validated starter record of this type leaves out, as a test function. The validator accepted that
    record at draft and publish, so such a field is not required on its own (Quest.destination, when questLocation is set)."""
    records = [e['components'][name] for e in ((starter or {}).get('entities') or {}).values()
               if isinstance((e.get('components') or {}).get(name), dict)]
    return lambda field: any(field not in r for r in records)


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


# ---------------------------------------------------------------- the Template rule (one statement everywhere)
def template_probe(branch):
    """sources/<branch>/examples/template.json from tools/probe_template.py, or None."""
    p = ROOT / 'sources' / branch / 'examples' / 'template.json'
    return read_json(p) if p.exists() else None


def template_required(branch='prod'):
    """Record types the validator rejected without "Template": {} on this branch (unowned-entity)."""
    probe = template_probe(branch) or {}
    return list(probe.get('required') or [])


def template_rule(branch='prod', fmt='md'):
    """The one Template statement used by every page and machine file. fmt: 'md' (backticks) or 'text'."""
    probe = template_probe(branch)
    q = (lambda s: '`' + s + '`') if fmt == 'md' else (lambda s: s)
    if not probe:
        return 'Add ' + q('"Template": {}') + ' to every world-definition record you create.'
    req, ok = probe.get('required') or [], probe.get('not_required') or []
    return ('Add ' + q('"Template": {}') + ' to every world-definition record you create. The validator rejects ' + ', '.join(req[:-1]) + ' and ' + req[-1] +
            ' without it (' + q('game-state.invariant.unowned-entity') + ', draft and publish, ' + branch + ', ' + str(probe.get('date')) + '). ' +
            ', '.join(ok[:-1]) + ' and ' + ok[-1] + ' passed without it, but the blank world and the starter world carry it on all of them.'
            if req and ok else 'Add ' + q('"Template": {}') + ' to every world-definition record you create.')


# ---------------------------------------------------------------- example worlds (build_feature_examples.py and the Example worlds page)
def apply_settings(igs, settings):
    """Example settings onto a blank world's initialGameState: a dict merges into the blank world's dict, anything else replaces."""
    for key, value in (settings or {}).items():
        if isinstance(value, dict) and isinstance(igs.get(key), dict):
            igs[key].update(json.loads(json.dumps(value)))
        else:
            igs[key] = json.loads(json.dumps(value))
    return igs


# Record types whose name and text moved out of the type component into shared components (v39, Voyage 2.67:
# prod rev 9 and beta on 2026-12-15; alpha also NPCType and StoryStart, and since alpha rev 14 on 2026-12-16 GameMode and
# Quest: "GameMode requires Name." / "GameMode requires Description." / "Quest requires Name." plus "Unknown field 'name'"
# and "Unknown field 'description'" warnings on the old fields; Arc only gained an optional Name, it had no name field to
# move). Evidence: the agent guides' "Components each
# type uses" lists, the blank worlds (Skill, Resource, StoryStart on alpha) and POST /validate ("<Type> requires Name.",
# "Unknown field 'label'", "Expecting { items: Array<{ item: string, quantity: number }> } at ...StartingItems",
# "Expecting Partial<{ vulnerabilities, resistances, immunities }> at ...DamageAffinities").
# role: ((old field on the role component, new component, field on the new component), ...)
NAMED_MOVES = {
    'WorldLore': (('name', 'Name', 'name'), ('text', 'Description', 'text')),
    'WorldVoice': (('label', 'Name', 'name'),),
    'TraitCategory': (('name', 'Name', 'name'), ('description', 'Description', 'text')),
    'NarrativeEvent': (('title', 'Name', 'name'),),
    'Resource': (('name', 'Name', 'name'), ('description', 'Description', 'text')),
    'Skill': (('name', 'Name', 'name'), ('description', 'Description', 'text'), ('startingItems', 'StartingItems', 'items')),
    'NPCType': (('name', 'Name', 'name'), ('description', 'Description', 'text'), ('vulnerabilities', 'DamageAffinities', 'vulnerabilities'),
                ('resistances', 'DamageAffinities', 'resistances'), ('immunities', 'DamageAffinities', 'immunities')),
    'StoryStart': (('name', 'Name', 'name'), ('description', 'Description', 'text'), ('startingItems', 'StartingItems', 'items')),
    'GameMode': (('name', 'Name', 'name'), ('description', 'Description', 'text')),
    'Quest': (('name', 'Name', 'name'),),
    # alpha 2026-12-17 (agent guide: "`Ability`: required `Name`, `Description`"; "`Trait`: required `Name`, `Description`;
    # optional `StartingItems`, `DamageAffinities`")
    'Ability': (('name', 'Name', 'name'), ('description', 'Description', 'text')),
    'Trait': (('name', 'Name', 'name'), ('description', 'Description', 'text'), ('startingItems', 'StartingItems', 'items')),
    # alpha 2026-12-19, revision 24 (agent guide: "`QuestTrigger`: required `Name`", "`TriggerDefinition`: required `Name`";
    # validator: "TriggerDefinition requires Name.")
    'TriggerDefinition': (('name', 'Name', 'name'),),
    'QuestTrigger': (('name', 'Name', 'name'),),
    # alpha 2026-12-21, revision 28 (agent guide: "`ItemDefinition`: required `Name`, `Description`; optional `Image`, `ItemImage`,
    # `ItemBonuses`, `Equipment`"; validator: "ItemDefinition requires Name." / "... requires Description."; Alpha notes, December 21)
    'ItemDefinition': (('name', 'Name', 'name'), ('description', 'Description', 'text'), ('bonuses', 'ItemBonuses', 'bonuses'),
                       ('slot', 'Equipment', 'slot'), ('imageUrl', 'Image', 'url'), ('mediaContent', 'ItemImage', 'mediaContent')),
    # alpha 2026-12-22, revision 30 (agent guide: "`NPC`: required `Name`, `Level`, `Placement`, `Health`, `NPCScaling`,
    # `DetailGeneration`; optional ..."; validator: "Move the NPC display name from components.NPC.name to components.Name.name."
    # and "Unknown field 'basicInfo'" warnings; Alpha notes, December 22). Every move was read off the same worlds fetched
    # from production and from alpha (1,088 NPCs), so old and new values could be matched field by field.
    'NPC': (('name', 'Name', 'name'), ('basicInfo', 'Description', 'text'), ('hiddenInfo', 'Secrets', 'text'),
            ('visualDescription', 'Appearance', 'text'), ('faction', 'NPC', 'factionId'),
            ('currentLocation', 'Placement', 'currentLocation'), ('currentArea', 'Placement', 'currentArea'),
            ('level', 'Level', 'level'), ('tier', 'NPCScaling', 'tier'), ('healthMultiplier', 'NPCScaling', 'healthMultiplier'),
            ('hpMax', 'Health', 'hpMax'), ('hpCurrent', 'Health', 'hpCurrent'), ('detailType', 'DetailGeneration', 'detailType'),
            ('abilities', 'SimpleAbilities', 'abilities'), ('initialRelationship', 'RelationshipDefaults', 'initialRelationship'),
            ('voiceTag', 'Voice', 'voiceTag'), ('worldVoiceId', 'Voice', 'worldVoiceId'), ('initialKnown', 'Discovery', 'initialKnown'),
            ('portraitUrl', 'Image', 'url'), ('portraits', 'Portrait', 'portraits'), ('portraitFocusX', 'Portrait', 'portraitFocusX'),
            ('portraitFocusY', 'Portrait', 'portraitFocusY'), ('portraitZoom', 'Portrait', 'portraitZoom'),
            ('successBonus', 'CombatModifiers', 'successBonus'), ('damageModifier', 'CombatModifiers', 'damageModifier'),
            ('damageReductionModifier', 'CombatModifiers', 'damageReductionModifier'),
            ('vulnerabilities', 'DamageAffinities', 'vulnerabilities'), ('resistances', 'DamageAffinities', 'resistances'),
            ('immunities', 'DamageAffinities', 'immunities')),
}


def split_named(entities, roles):
    """A copy of {id: {id, components}} (or {id: components}) with each listed role's name and text fields moved to the
    shared components in NAMED_MOVES. Empty lists are dropped instead of moved (the blank worlds carry no empty
    StartingItems or DamageAffinities). Roles not listed, and fields already moved, are left alone."""
    out = json.loads(json.dumps(entities or {}))
    for ent in out.values():
        comps = ent.get('components', ent) if isinstance(ent, dict) else None
        if not isinstance(comps, dict):
            continue
        for role in roles or ():
            body = comps.get(role)
            if not isinstance(body, dict):
                continue
            for old, comp, new in NAMED_MOVES.get(role, ()):
                if old not in body:
                    continue
                value = body.pop(old)
                if value == [] and comp not in ('Name', 'Description'):
                    continue
                comps.setdefault(comp, {})[new] = value
    return out


def guide_component_lists(guide):
    """The agent guide's "Components each type uses" list: {type: {'required': [...], 'optional': [...]}}. A line may start
    with "optional" (alpha revision 14: "`Arc`: optional `Name`")."""
    out = {}
    for m in re.finditer(r'^\s*- `(\w+)`: ((?:required|optional) [^\n]*)$', guide or '', re.M):
        parts = dict(re.match(r'(required|optional) (.*)', p.strip()).groups() for p in m.group(2).split(';')
                     if re.match(r'\s*(required|optional) ', p))
        out[m.group(1)] = {k: re.findall(r'`(\w+)`', parts.get(k, '')) for k in ('required', 'optional')}
    return out


def guide_named_roles(guide):
    """Record types in NAMED_MOVES that the branch's agent guide says use the Name or Description component."""
    lists = guide_component_lists(guide)
    return sorted(r for r in NAMED_MOVES if r in lists and {'Name', 'Description'} & set(lists[r]['required'] + lists[r]['optional']))


def named_roles(starter):
    """The record types the branch's starter world keeps in Name/Description (sources/<branch>/examples/starter.json)."""
    return list((starter or {}).get('named_components') or [])


def moved_fields(starter, role):
    """[(old field, component, field)] for a record type this branch's starter world keeps in shared components, else []."""
    return list(NAMED_MOVES.get(role, ())) if role in named_roles(starter) else []


def example_document(state, starter_entities, feature, named=None):
    """The exact initialGameState validated for one example: the blank world (plus the starter records unless base is "blank"),
    the example's settings and its records as {id, components} entities. named: the branch's named_roles(); the example's
    records are converted to that shape (split_named)."""
    igs = json.loads(json.dumps(state))
    igs.setdefault('entities', {})
    if feature.get('base') != 'blank':
        igs['entities'].update(json.loads(json.dumps(starter_entities or {})))
    apply_settings(igs, feature.get('settings'))
    records = split_named(feature.get('records') or {}, named) if named else (feature.get('records') or {})
    for rid, comps in records.items():
        igs['entities'][rid] = {'id': rid, 'components': json.loads(json.dumps(comps))}
    return igs


def uses_split_places(branch):
    """True when the branch's blank world is version 39 or later (the split place layout: alpha since 2026-12-09
    revision 3, beta since 2.65.0 on 2026-12-09). Read from skeleton/<branch>/world.json."""
    try:
        world = json.loads((ROOT / 'skeleton' / branch / 'world.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return branch == 'alpha'
    return (world.get('initialGameState', {}).get('heroesVersion') or 0) >= 39


def article_example(slug_name, branch):
    """The final world of an article, read from its own JSON blocks so the article and the download stay one text.
    first-world: the block under "## The final world". A collapsed block whose label names a branch before its colon
    (":::details On beta and alpha: ...") holds that branch's version of the records in it, by id."""
    paths = [p for p in (ROOT / 'content').rglob(slug_name + '.md')]
    if not paths:
        return None
    text = paths[0].read_text(encoding='utf-8-sig')
    final = text.split('## The final world', 1)
    if len(final) < 2:
        return None
    m = re.search(r'```json\n(.*?)\n```', final[1], re.S)
    world = json.loads(m.group(1))
    igs = world.get('initialGameState') or {}
    records = {rid: ent.get('components', {}) for rid, ent in (igs.get('entities') or {}).items()}
    for label, body in re.findall(r'^:::details On ([^:\n]*)[^\n]*\n(.*?)^:::$', text, re.S | re.M):
        if branch in re.findall(r'\w+', label.lower()):
            for block in re.findall(r'```json\n(.*?)\n```', body, re.S):
                for rid, ent in json.loads('{' + block + '}').items():
                    records[rid] = ent.get('components', {})
    settings = {k: v for k, v in igs.items() if k != 'entities'}
    return {'records': records, 'settings': settings, 'title': world.get('title'), 'description': world.get('description')}


def machine_md(text):
    """Plain Markdown for the machine copies (articles .md, bibles): a :::details block becomes a bold label line and its body,
    a [[pill]] becomes [pill]. Fenced code is left alone."""
    out, fence = [], False
    for line in text.split('\n'):
        if re.match(r'^\s*(```|~~~)', line):
            fence = not fence
        if not fence:
            m = re.match(r'^:::details\s+(.*)$', line)
            if m:
                out.append('**' + m.group(1).strip() + '**')
                continue
            if line.strip() == ':::':
                continue
            line = re.sub(r'(?<!`)\[\[([^\[\]`]+)\]\](?!`)', r'[\1]', line)
        out.append(line)
    return '\n'.join(out)
