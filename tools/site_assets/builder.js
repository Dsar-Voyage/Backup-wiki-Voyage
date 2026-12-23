/* Trigger builder: pick condition and effect types, fill in their fields, and copy out one TriggerDefinition record.
   Field lists and starting values come from the validator probes (api/builder.json). Runs only in the browser. */
(() => {
  'use strict';
  const form = document.querySelector('[data-builder]');
  const dataNode = document.getElementById('builder-data');
  if (!form || !dataNode) return;
  const DATA = JSON.parse(dataNode.textContent);
  const root = document.body.dataset.root || './';
  const MAX = {conditions: 5, effects: 10};
  const branchSelect = document.getElementById('builder-branch');
  const idInput = document.getElementById('builder-id');
  const nameInput = document.getElementById('builder-name');
  const recurring = document.getElementById('builder-recurring');
  const phase = document.getElementById('builder-phase');
  const script = document.getElementById('builder-script');
  const scriptNotes = form.querySelector('[data-script-notes]');
  const output = document.getElementById('builder-output');
  const warnings = document.querySelector('[data-builder-warnings]');
  const lists = {conditions: form.querySelector('[data-list="conditions"]'), effects: form.querySelector('[data-list="effects"]')};
  const picks = {conditions: form.querySelector('[data-pick="conditions"]'), effects: form.querySelector('[data-pick="effects"]')};
  const addButtons = {conditions: form.querySelector('[data-add="conditions"]'), effects: form.querySelector('[data-add="effects"]')};
  let counter = 0;
  let loadedExtra = {};  // trigger-level fields of a pasted trigger the builder has no box for, kept as pasted
  let pastedPhase = '';  // a pasted phase other than planning, written back as pasted while the box says default

  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const spec = () => DATA.branches[branchSelect.value] || DATA.branches.prod;

  function fillPicks() {
    for (const kind of ['conditions', 'effects']) {
      const current = picks[kind].value;
      picks[kind].innerHTML = Object.keys(spec()[kind]).map(t => '<option value="' + esc(t) + '">' + esc(t) + '</option>').join('');
      if (spec()[kind][current]) picks[kind].value = current;
    }
  }

  function control(field, value, uid) {
    const id = uid + '-' + field.name;
    const label = '<label for="' + id + '"><code>' + esc(field.name) + '</code>' + (field.optional ? ' <span class="muted">optional</span>' : '') + '</label>';
    let input;
    if (field.kind === 'enum' || field.kind === 'boolean') {
      const options = field.kind === 'boolean' ? ['true', 'false'] : field.options;
      const blank = field.optional ? '<option value="">(leave out)</option>' : '';
      input = '<select id="' + id + '" data-field="' + esc(field.name) + '" data-kind="' + field.kind + '">' + blank +
        options.map(o => '<option' + (String(value) === o ? ' selected' : '') + '>' + esc(o) + '</option>').join('') + '</select>';
    } else {
      const json = value !== undefined && value !== null && typeof value === 'object';
      const type = field.kind === 'number' && !json ? 'number' : 'text';
      const shown = value === undefined ? '' : (typeof value === 'string' ? value : JSON.stringify(value));
      input = '<input id="' + id + '" type="' + type + '" data-field="' + esc(field.name) + '" data-kind="' + field.kind + '"' + (json ? ' data-json' : '') +
        ' value="' + esc(shown) + '" spellcheck="false"' + (field.optional ? ' placeholder="(leave out)"' : '') + (type === 'number' ? ' step="any"' : '') + '>';
    }
    return '<div class="builder-field">' + label + input + '</div>';
  }

  function renderFields(card, values) {
    const kind = card.dataset.kind;
    const variants = spec()[kind][card.dataset.type] || [];
    const variant = variants[Number(card.querySelector('[data-variant]') ? card.querySelector('[data-variant]').value : 0)] || variants[0];
    const example = values || (variant && variant.example) || {};
    card.querySelector('.builder-fields').innerHTML = variant
      ? variant.fields.map(f => control(f, example[f.name], card.dataset.uid)).join('') || '<p class="small muted">No fields.</p>'
      : '<p class="small muted">Not accepted on this branch.</p>';
    // A pasted entry can hold fields the validator's shape does not list (such as embeddingId). Keep them as they were.
    if (values) {
      const known = new Set(['type'].concat(variant ? variant.fields.map(f => f.name) : []));
      const extra = {};
      for (const [k, v] of Object.entries(values)) if (!known.has(k)) extra[k] = v;
      if (Object.keys(extra).length) card.dataset.extra = JSON.stringify(extra);
      else delete card.dataset.extra;
    }
    if (card.dataset.extra) {
      card.querySelector('.builder-fields').insertAdjacentHTML('beforeend', '<p class="small muted builder-kept">Kept as pasted (no box for them): ' +
        Object.keys(JSON.parse(card.dataset.extra)).map(k => '<code>' + esc(k) + '</code>').join(', ') + '</p>');
    }
  }

  function addEntry(kind, type, values) {
    if (lists[kind].children.length >= MAX[kind]) return false;
    const variants = spec()[kind][type];
    if (!variants) return false;
    counter += 1;
    const card = document.createElement('div');
    card.className = 'builder-entry';
    card.dataset.kind = kind;
    card.dataset.type = type;
    card.dataset.uid = 'b' + counter;
    const variantSelect = variants.length > 1
      ? '<select data-variant aria-label="Shape">' + variants.map((v, i) => '<option value="' + i + '">' +
          esc(v.fields.filter(f => f.kind === 'enum' && f.options.length).map(f => f.name + ': ' + f.options.join('/')).join(', ') || 'shape ' + (i + 1)) + '</option>').join('') + '</select>'
      : '';
    card.innerHTML = '<div class="builder-entry-head"><code>' + esc(type) + '</code>' + variantSelect +
      '<button type="button" class="button-link ghost builder-remove" aria-label="Remove ' + esc(type) + '">Remove</button></div><div class="builder-fields"></div>';
    lists[kind].appendChild(card);
    if (values && variants.length > 1) {
      // Pick the shape whose fields hold every field the entry has, preferring one whose enum options fit its values.
      const keys = Object.keys(values).filter(k => k !== 'type');
      const fits = v => keys.every(k => v.fields.some(f => f.name === k && (f.kind !== 'enum' || f.options.includes(String(values[k])))));
      const index = Math.max(0, variants.findIndex(fits));
      card.querySelector('[data-variant]').value = String(index);
    }
    renderFields(card, values);
    update();
    return true;
  }

  function clearEntries() {
    lists.conditions.innerHTML = '';
    lists.effects.innerHTML = '';
  }

  // A pasted record can be {id, components: {TriggerDefinition}}, an entities entry {"trig0101": {...}},
  // {TriggerDefinition: {...}} or the TriggerDefinition itself.
  function findTrigger(value) {
    if (!value || typeof value !== 'object' || Array.isArray(value)) return null;
    if (Array.isArray(value.conditions) || Array.isArray(value.effects)) return {def: value};
    if (value.TriggerDefinition) return {def: value.TriggerDefinition, id: value.id};
    if (value.components && value.components.TriggerDefinition) {
      const c = value.components;
      // Since compatibility revision 24 the name sits in the Name component; the form reads it from def.name.
      const def = c.Name && typeof c.Name.name === 'string' ? Object.assign({}, c.TriggerDefinition, {name: c.Name.name}) : c.TriggerDefinition;
      return {def, id: value.id};
    }
    const keys = Object.keys(value);
    if (keys.length === 1) {
      const inner = findTrigger(value[keys[0]]);
      if (inner) return {def: inner.def, id: inner.id || keys[0]};
    }
    return null;
  }

  function loadTrigger(def, id) {
    clearEntries();
    const skipped = [];
    const kept = [];
    const added = [];
    if (id) idInput.value = id;
    nameInput.value = typeof def.name === 'string' ? def.name : '';
    recurring.checked = def.recurring === true;
    phase.value = def.phase === 'planning' ? 'planning' : '';
    // Any other pasted phase ("default", or a value this page has no option for) is written back as pasted.
    pastedPhase = typeof def.phase === 'string' && def.phase !== 'planning' ? def.phase : '';
    if (pastedPhase && pastedPhase !== 'default') kept.push('the phase "' + pastedPhase + '"');
    script.value = typeof def.script === 'string' ? def.script : '';
    for (const kind of ['conditions', 'effects']) {
      for (const entry of Array.isArray(def[kind]) ? def[kind] : []) {
        const ok = entry && typeof entry.type === 'string' && addEntry(kind, entry.type, entry);
        if (!ok) { skipped.push((entry && entry.type) || '?'); continue; }
        const card = lists[kind].lastElementChild;
        if (card.dataset.extra) kept.push(entry.type + ' (' + Object.keys(JSON.parse(card.dataset.extra)).join(', ') + ')');
        // A required choice the entry did not have gets the box's first option: say so.
        card.querySelectorAll('[data-field]').forEach(input => {
          const name = input.dataset.field;
          const value = readValue(input);
          if (!(name in entry) && value !== undefined) added.push(entry.type + ' ' + name + ' = ' + JSON.stringify(value));
          else if (name in entry && JSON.stringify(value) !== JSON.stringify(entry[name])) {
            added.push(entry.type + ' ' + name + ' = ' + JSON.stringify(value) + ' (was ' + JSON.stringify(entry[name]) + ')');
          }
        });
      }
    }
    const known = new Set(['name', 'recurring', 'phase', 'script', 'conditions', 'effects']);
    loadedExtra = {};
    for (const [k, v] of Object.entries(def)) if (!known.has(k)) loadedExtra[k] = v;
    if (Object.keys(loadedExtra).length) kept.push('the trigger’s ' + Object.keys(loadedExtra).join(', '));
    update();
    return {skipped, kept, added};
  }

  function readValue(input) {
    const raw = input.value;
    if (raw === '') return undefined;
    const kind = input.dataset.kind;
    // A pasted object or list stays an object or list (it was shown as JSON).
    if ('json' in input.dataset) { try { return JSON.parse(raw); } catch (_) { return raw; } }
    if (kind === 'number') return Number(raw);
    if (kind === 'boolean') return raw === 'true';
    if (kind === 'any') {
      if (/^(true|false|null|-?\d+(\.\d+)?([eE][-+]?\d+)?|\[[\s\S]*\]|\{[\s\S]*\})$/.test(raw.trim())) { try { return JSON.parse(raw); } catch (_) { return raw; } }
    }
    return raw;
  }

  function entryOf(card) {
    const entry = {type: card.dataset.type};
    card.querySelectorAll('[data-field]').forEach(input => {
      const value = readValue(input);
      if (value !== undefined) entry[input.dataset.field] = value;
    });
    if (card.dataset.extra) { try { Object.assign(entry, JSON.parse(card.dataset.extra)); } catch (_) { /* ignore */ } }
    return entry;
  }

  function entries(kind) {
    return [...lists[kind].children].map(entryOf);
  }

  function update() {
    const conditions = entries('conditions');
    const effects = entries('effects');
    const def = Object.assign({}, loadedExtra, {recurring: recurring.checked});
    delete def.name;
    if (phase.value) def.phase = phase.value;
    else if (pastedPhase) def.phase = pastedPhase;
    def.conditions = conditions;
    def.effects = effects;
    if (script.value.trim()) def.script = script.value;
    const id = idInput.value.trim() || 'trig0101';
    // "Template": {} marks a world definition; every downloaded trigger carries it (see the Template rule on the record pages).
    output.textContent = JSON.stringify({[id]: {id, components: {TriggerDefinition: def, Name: {name: nameInput.value}, Template: {}}}}, null, 2);
    for (const kind of ['conditions', 'effects']) {
      const full = lists[kind].children.length >= MAX[kind];
      addButtons[kind].disabled = full;
      addButtons[kind].textContent = full ? 'Limit reached' : (kind === 'conditions' ? 'Add condition' : 'Add effect');
    }
    const notes = [];
    if (!/^[A-Za-z0-9_-]{8}$/.test(id)) {
      notes.push('The record id is not eight ASCII letters, digits, underscores or hyphens, so Voyage will give the record a generated id that differs in every world. <a href="' +
        root + DATA.recipes.ids + '">Recipe 10</a>');
    }
    if (!conditions.length) notes.push('Add at least one condition, or the trigger has nothing to wait for.');
    if (!effects.length && !script.value.trim()) notes.push('The trigger has no effects and no script, so it does nothing.');
    if (effects.length && script.value.trim()) {
      notes.push('Typed effects still apply when the script is skipped or throws. If the script decides whether anything happens, leave the typed effects empty and push them from the script. <a href="' +
        root + DATA.recipes.push + '">Recipe 2</a>');
    }
    if (conditions.some(c => c.type === 'action' || c.type === 'action-text')) {
      notes.push('An <code>action</code> or <code>action-text</code> condition puts the trigger in the planning phase, so its story effects reach the narrator the same turn. <a href="' +
        root + DATA.recipes.phases + '">Trigger phases</a>');
    }
    if (effects.some(e => e.type === 'music-track-set')) notes.push('<code>music-track-set</code> needs a music family that exists in your world’s audio settings, or the validator rejects it.');
    const idish = [...conditions, ...effects].flatMap(e => Object.entries(e)).filter(([k, v]) => typeof v === 'string' && /^(npc00001|item0001|ques0001|evnt0001|loc00001|area0002|regn0001|realm001|strt0001|trat0001|abil0001)$/.test(v));
    if (idish.length) notes.push('Replace the example ids (' + [...new Set(idish.map(([, v]) => v))].map(v => '<code>' + esc(v) + '</code>').join(', ') + ') with your own records’ ids.');
    warnings.innerHTML = notes.map(n => '<li>' + n + '</li>').join('');

    const check = window.VoyageScriptCheck;
    if (check && script.value.trim()) {
      const found = check.findings(script.value, {recurring: recurring.checked});
      scriptNotes.innerHTML = found.length
        ? found.map(f => '<strong>' + esc(f.severity === 'info' ? 'Note' : f.severity[0].toUpperCase() + f.severity.slice(1)) + ':</strong> ' + f.title +
            ' (<a href="' + root + f.link + '">recipe</a>)').join('<br>')
        : 'No problems found in the script.';
    } else {
      scriptNotes.textContent = '';
    }
  }

  form.addEventListener('click', event => {
    const add = event.target.closest('[data-add]');
    if (add) { addEntry(add.dataset.add, picks[add.dataset.add].value); return; }
    const remove = event.target.closest('.builder-remove');
    if (remove) { remove.closest('.builder-entry').remove(); update(); }
  });
  form.addEventListener('change', event => {
    if (event.target.id === 'builder-preset' || event.target.id === 'builder-paste') return;
    if (event.target.matches('[data-variant]')) renderFields(event.target.closest('.builder-entry'));
    if (event.target === branchSelect) {
      fillPicks();
      // Keep what the reader typed; fields the new branch's shape lacks are carried as pasted.
      document.querySelectorAll('.builder-entry').forEach(card => renderFields(card, entryOf(card)));
    }
    update();
  });
  form.addEventListener('input', event => { if (event.target.id !== 'builder-paste') update(); });
  form.addEventListener('submit', event => event.preventDefault());

  const presetSelect = document.getElementById('builder-preset');
  const pasteBox = document.getElementById('builder-paste');
  const loadNote = form.querySelector('[data-load-note]');
  const presets = Object.fromEntries((DATA.presets || []).map(p => [p.id, p]));

  function sampleTrigger() {
    clearEntries();
    loadedExtra = {};
    pastedPhase = '';
    idInput.value = 'trig0101';
    nameInput.value = 'Festival opens';
    recurring.checked = false;
    phase.value = '';
    script.value = '';
    addEntry('conditions', spec().conditions['party-location'] ? 'party-location' : Object.keys(spec().conditions)[0]);
    addEntry('effects', spec().effects.story ? 'story' : Object.keys(spec().effects)[0]);
    addEntry('effects', spec().effects['write-boolean'] ? 'write-boolean' : Object.keys(spec().effects)[0]);
  }

  function choosePreset(key) {
    const preset = presets[key];
    loadNote.textContent = '';
    if (preset) loadTrigger(preset.trigger, preset.record);
    else sampleTrigger();
  }

  presetSelect.addEventListener('change', event => {
    event.stopPropagation();
    choosePreset(presetSelect.value);
    try { history.replaceState(null, '', presetSelect.value ? '#' + presetSelect.value : location.pathname); } catch (_) { /* ignore */ }
  });
  form.querySelector('[data-load]').addEventListener('click', () => {
    let value;
    try { value = JSON.parse(pasteBox.value); } catch (error) { loadNote.textContent = 'That is not valid JSON: ' + error.message; return; }
    const found = findTrigger(value);
    if (!found) { loadNote.textContent = 'No trigger found. Paste a record with a TriggerDefinition, or the TriggerDefinition itself.'; return; }
    const result = loadTrigger(found.def, found.id);
    presetSelect.value = 'pasted';  // "Start from" shows the pasted trigger; choosing the sample brings it back
    loadNote.textContent = 'Loaded.' +
      (result.skipped.length ? ' Left out, not accepted on this branch or over the limit: ' + result.skipped.join(', ') + '.' : '') +
      (result.kept.length ? ' Kept as pasted, with no box to edit them: ' + result.kept.join('; ') + '.' : '') +
      (result.added.length ? ' Filled in or changed to fit the validator’s shape: ' + result.added.join('; ') + '.' : '');
  });

  try {
    const saved = localStorage.getItem('voyage-wiki-branch');
    const preferred = document.documentElement.dataset.branch;
    if (saved && DATA.branches[saved]) branchSelect.value = saved;
    else if (preferred && DATA.branches[preferred]) branchSelect.value = preferred;
  } catch (_) { /* storage blocked */ }
  fillPicks();
  const start = decodeURIComponent(location.hash.slice(1));
  if (presets[start]) presetSelect.value = start;
  choosePreset(presets[start] ? start : '');
})();
