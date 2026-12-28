"""Read the validator's TypeScript-like entry shapes into plain field lists.

A shape line looks like
  ({ operator: ("set" | "toggle") } & Partial<{ value: boolean }>) & { type: "write-boolean", key: string })
parse_shape() returns {"type": "write-boolean", "fields": [{"name", "kind", "options", "optional"}, ...]} or None when
the line was cut short ("...") or names no type. kind is one of enum, string, number, boolean, any.
"""
import re

NAME = re.compile(r'([A-Za-z_][A-Za-z0-9_]*)\??:\s*')


def _read_type(text, i):
    """The type expression starting at text[i], up to a top-level ',' or '}'."""
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c in '(<[{':
            depth += 1
        elif c in ')>]}':
            if depth == 0:
                break
            depth -= 1
        elif c == ',' and depth == 0:
            break
        elif c == '"':
            j = text.index('"', j + 1)
        j += 1
    return text[i:j].strip(), j


def _kind(expr):
    expr = expr.strip()
    while expr.startswith('(') and expr.endswith(')') and _balanced(expr[1:-1]):
        expr = expr[1:-1].strip()
    parts = [p.strip() for p in _split_union(expr)]
    if parts and all(re.fullmatch(r'"[^"]*"', p) for p in parts):
        return 'enum', [p.strip('"') for p in parts]
    simple = set(parts) - {'<function1>'}
    if simple == {'number'}:
        return 'number', []
    if simple == {'boolean'}:
        return 'boolean', []
    if simple == {'string'}:
        return 'string', []
    return 'any', []


def _balanced(text):
    depth = 0
    for c in text:
        if c in '(<':
            depth += 1
        elif c in ')>':
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def _split_union(expr):
    out, depth, cur, quote = [], 0, '', False
    for c in expr:
        if c == '"':
            quote = not quote
        if not quote:
            if c in '(<':
                depth += 1
            elif c in ')>':
                depth -= 1
            elif c == '|' and depth == 0:
                out.append(cur)
                cur = ''
                continue
        cur += c
    out.append(cur)
    return out


def parse_shape(line):
    if not line or line.rstrip().endswith('...'):
        return None
    optional = set()
    for block in re.finditer(r'Partial<\{', line):
        k, depth = block.end(), 1
        while k < len(line) and depth:
            depth += {'{': 1, '}': -1}.get(line[k], 0)
            k += 1
        optional.update(m.group(1) for m in NAME.finditer(line[block.end():k - 1]))
    fields, seen, t = [], set(), None
    pos = 0
    while True:
        m = NAME.search(line, pos)
        if not m:
            break
        expr, end = _read_type(line, m.end())
        pos = max(end, m.end() + 1)
        name = m.group(1)
        if name == 'type':
            lit = re.fullmatch(r'"([a-z-]+)"', expr)
            if lit:
                t = lit.group(1)
            continue
        if name in seen or name in ('Partial', 'Array'):
            continue
        seen.add(name)
        kind, options = _kind(expr)
        fields.append({'name': name, 'kind': kind, 'options': options, 'optional': name in optional})
    if not t:
        return None
    order = {'npc': 0, 'item': 0, 'key': 0, 'questId': 0, 'eventId': 0, 'entity': 0, 'resource': 0, 'location': 0,
             'operator': 1, 'operation': 1, 'value': 2}
    fields.sort(key=lambda f: (f['optional'], order.get(f['name'], 3)))
    return {'type': t, 'fields': fields}


# Example values. Ids are the starter world's records (sources/<branch>/examples/starter.json); keys, resources,
# skills and attributes are placeholders for a world's own names.
PORTRAIT_LINK = 'https://images.aidungeon.com/user_content/your-upload.png'
FIELD_EXAMPLES = {
    'npc': 'npc00001', 'item': 'item0001', 'questId': 'ques0001', 'eventId': 'evnt0001', 'entity': 'loc00001',
    'key': 'festivalOpened', 'resource': 'stamina', 'skill': 'athletics', 'attribute': 'strength',
    'location': 'loc00001', 'area': 'area0002', 'region': 'regn0001', 'objectiveId': 'obj1', 'trackId': 'Calm',
    'query': 'The party reaches the docks.', 'instruction': 'Bells ring across the harbor as the festival opens.',
    'text': 'Find the harbor master.', 'variantKey': 'night',
}
EXAMPLES = {
    'conditions': {
        'action': {'query': 'The player asks about the festival.'},
        'story-text': ('contains', 'festival'), 'action-text': ('contains', 'festival'), 'story-start': ('equals', 'strt0001'),
        'read-boolean': ('equals', True), 'read-number': ('greaterThanOrEqual', 3), 'read-string': ('equals', 'harbor'),
        'read-array': ('contains', 'harbor'), 'day': ('greaterThanOrEqual', 3), 'time-of-day': ('equals', 'evening'),
        'game-tick': ('greaterThan', 10), 'party-location': ('equals', 'loc00001'), 'party-area': ('equals', 'area0002'),
        'party-region': ('equals', 'regn0001'), 'party-realm': ('equals', 'realm001'), 'npc-location': ('equals', 'loc00001'),
        'npc-area': ('equals', 'area0002'), 'npc-in-party': ('equals', True), 'npc-in-combat': ('equals', True),
        'npc-health': ('lessThan', 20), 'npc-health-percent': ('lessThan', 50), 'npc-relationship': ('greaterThanOrEqual', 50),
        'player-level': ('greaterThanOrEqual', 5), 'player-item': ('greaterThanOrEqual', 1), 'player-resource': ('greaterThanOrEqual', 10),
        'player-traits': ('contains', 'trat0001'), 'quest-status': ('equals', 'accepted'), 'quests-completed': ('contains', 'ques0001'),
        'narrative-event-status': ('equals', 'active'), 'known-entity': ('equals', True),
        'action-success-level': ('equals', 'great success'), 'skill-value': ('greaterThanOrEqual', 2),
        'npc-relationship-stage': ('equals', 'Friendly'), 'npc-realm': ('equals', 'realm001'),
        'npc-region': ('equals', 'regn0001'), 'npc-type': ('equals', 'ntyp0001'),
    },
    'effects': {
        'write-boolean': ('set', True), 'write-number': ('add', 1), 'write-string': ('set', 'harbor'), 'write-array': ('add', 'harbor'),
        'day': ('add', 1), 'time-of-day': ('set', 'evening'), 'party-location': ('set', 'loc00001'), 'party-area': ('set', 'area0002'),
        'party-region': ('set', 'regn0001'), 'party-realm': ('set', 'realm001'), 'npc-health': ('subtract', 10),
        'npc-relationship': ('add', 5), 'npc-in-party': ('set', True), 'npc-portrait': ('set', PORTRAIT_LINK),
        'known-entity': ('set', True), 'location-hidden': ('set', False), 'location-image': ('set', PORTRAIT_LINK),
        'quest-init': ('set', 'ques0001'), 'quest-accept': ('set', 'ques0001'), 'quest-plan': ('set', 'ques0001'),
        'player-level': ('add', 1), 'player-experience': ('add', 100), 'player-skill': ('add', 1), 'player-attribute': ('add', 1),
        'player-resource': ('add', 5), 'player-traits': ('add', 'trat0001'), 'player-abilities': ('add', 'abil0001'),
        'item-add': {'quantity': 1}, 'location-move': {'location': 'loc00001', 'operator': 'add', 'x': 1},
    },
}


# Shapes the validator cuts short even in its full answer. Each completion is used only when it starts with the
# cut line and every proof entry validates (or fails) as listed, checked live on each run of probe_triggers.py.
OPS6 = '("equals" | "notEquals" | "greaterThan" | "lessThan" | "greaterThanOrEqual" | "lessThanOrEqual")'
COMPLETIONS = {
    ('effects', 'location-move'): (
        '({ type: "location-move", location: string, operator: ("set" | "add") } & Partial<{ x: number, y: number, '
        'region: string }> & ({ x: number } | { y: number } | { region: string }))',
        [({'type': 'location-move', 'location': 'loc00001', 'operator': 'add', 'x': 1}, True),
         ({'type': 'location-move', 'location': 'loc00001', 'operator': 'set', 'y': 2}, True),
         ({'type': 'location-move', 'location': 'loc00001', 'operator': 'set', 'region': 'regn0001'}, True),
         ({'type': 'location-move', 'location': 'loc00001', 'operator': 'set'}, False),
         ({'type': 'location-move', 'location': 'loc00001', 'operator': 'subtract', 'x': 1}, False),
         ({'type': 'location-move', 'location': 'loc00001', 'operator': 'add', 'x': 'one'}, False)],
        'Needs at least one of <code>x</code>, <code>y</code> or <code>region</code>; <code>subtract</code> is not accepted.'),
    ('conditions', 'action-success-level'): (
        '({ type: "action-success-level", operator: %s } & Partial<{ value: string }>)' % OPS6,
        [({'type': 'action-success-level', 'operator': 'equals', 'value': 'great success'}, True),
         ({'type': 'action-success-level', 'operator': 'equals'}, True),
         ({'type': 'action-success-level', 'operator': 'equals', 'value': 3}, False),
         ({'type': 'action-success-level', 'value': 'great success'}, False)],
        'The value is a success tier <em>name</em>, matched without regard to case; a missing or unknown name only warns.'),
}


def example_entry(kind, t, shape):
    """A filled-in entry for one parsed shape, using EXAMPLES and FIELD_EXAMPLES; optional fields are left out."""
    ex = EXAMPLES.get(kind, {}).get(t)
    entry = {'type': t}
    for f in shape['fields']:
        name = f['name']
        if isinstance(ex, dict) and name in ex:
            entry[name] = ex[name]
            continue
        if f['optional'] and not (name in ('operator', 'value') and isinstance(ex, tuple)):
            continue
        if name in ('operator', 'operation') and isinstance(ex, tuple) and ex[0] in f['options']:
            entry[name] = ex[0]
        elif name == 'value' and isinstance(ex, tuple):
            entry[name] = ex[1]
        elif f['kind'] == 'enum':
            entry[name] = f['options'][0]
        elif f['kind'] == 'number':
            entry[name] = 1
        elif f['kind'] == 'boolean':
            entry[name] = True
        else:
            entry[name] = FIELD_EXAMPLES.get(name, 'x')
    return entry
