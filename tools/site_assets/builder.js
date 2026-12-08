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
      const type = field.kind === 'number' ? 'number' : 'text';
      const shown = value === undefined ? '' : (typeof value === 'string' ? value : JSON.stringify(value));
      input = '<input id="' + id + '" type="' + type + '" data-field="' + esc(field.name) + '" data-kind="' + field.kind + '" value="' + esc(shown) + '" spellcheck="false"' +
        (field.optional ? ' placeholder="(leave out)"' : '') + (field.kind === 'number' ? ' step="any"' : '') + '>';
    }
    return '<div class="builder-field">' + label + input + '</div>';
  }

  function renderFields(card) {
    const kind = card.dataset.kind;
    const variants = spec()[kind][card.dataset.type] || [];
    const variant = variants[Number(card.querySelector('[data-variant]') ? card.querySelector('[data-variant]').value : 0)] || variants[0];
    const example = (variant && variant.example) || {};
    card.querySelector('.builder-fields').innerHTML = variant
      ? variant.fields.map(f => control(f, example[f.name], card.dataset.uid)).join('') || '<p class="small muted">No fields.</p>'
      : '<p class="small muted">Not accepted on this branch.</p>';
  }

  function addEntry(kind, type) {
    if (lists[kind].children.length >= MAX[kind]) return;
    const variants = spec()[kind][type];
    if (!variants) return;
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
    renderFields(card);
    update();
  }

  function readValue(input) {
    const raw = input.value;
    if (raw === '') return undefined;
    const kind = input.dataset.kind;
    if (kind === 'number') return Number(raw);
    if (kind === 'boolean') return raw === 'true';
    if (kind === 'any') {
      if (/^(true|false|-?\d+(\.\d+)?|\[.*\])$/.test(raw.trim())) { try { return JSON.parse(raw); } catch (_) { return raw; } }
    }
    return raw;
  }

  function entries(kind) {
    return [...lists[kind].children].map(card => {
      const entry = {type: card.dataset.type};
      card.querySelectorAll('[data-field]').forEach(input => {
        const value = readValue(input);
        if (value !== undefined) entry[input.dataset.field] = value;
      });
      return entry;
    });
  }

  function update() {
    const conditions = entries('conditions');
    const effects = entries('effects');
    const def = {name: nameInput.value, recurring: recurring.checked};
    if (phase.value) def.phase = phase.value;
    def.conditions = conditions;
    def.effects = effects;
    if (script.value.trim()) def.script = script.value;
    const id = idInput.value.trim() || 'trig0101';
    output.textContent = JSON.stringify({[id]: {id, components: {TriggerDefinition: def}}}, null, 2);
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
    if (event.target.matches('[data-variant]')) renderFields(event.target.closest('.builder-entry'));
    if (event.target === branchSelect) {
      fillPicks();
      document.querySelectorAll('.builder-entry').forEach(renderFields);
    }
    update();
  });
  form.addEventListener('input', update);
  form.addEventListener('submit', event => event.preventDefault());

  fillPicks();
  addEntry('conditions', spec().conditions['party-location'] ? 'party-location' : Object.keys(spec().conditions)[0]);
  addEntry('effects', spec().effects.story ? 'story' : Object.keys(spec().effects)[0]);
  addEntry('effects', spec().effects['write-boolean'] ? 'write-boolean' : Object.keys(spec().effects)[0]);
})();
