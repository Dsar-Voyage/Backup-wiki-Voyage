/* Compare two world files: which records were added, removed or changed, and which fields changed.
   Both files are read in the browser; nothing leaves this page. */
(() => {
  'use strict';
  const dataNode = document.getElementById('compare-data');
  if (!dataNode) return;
  const DATA = JSON.parse(dataNode.textContent);
  const form = document.querySelector('[data-compare]');
  const out = document.getElementById('compare-results');
  const sides = {old: null, new: null};
  const names = {old: '', new: ''};

  const isObject = v => v !== null && typeof v === 'object' && !Array.isArray(v);
  const esc = t => String(t).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const code = t => '<code>' + esc(t) + '</code>';
  const plural = (n, w, many) => n.toLocaleString('en-US') + ' ' + (n === 1 ? w : (many || w + 's'));
  const OLD_SECTIONS = ['npcs', 'locations', 'regions', 'triggers', 'traits', 'storyStarts', 'quests', 'parties', 'items', 'factions', 'gameModes'];

  // ---- reading a world file ------------------------------------------------
  function normalize(raw) {
    let doc;
    try { doc = JSON.parse(raw); } catch (e) { throw new Error('not valid JSON (' + e.message + ')'); }
    if (!isObject(doc)) throw new Error('not a JSON object');
    let world = doc;
    if (isObject(world.data)) world = world.data;   // Creator API download: {data: {world: ...}}
    if (isObject(world.world)) world = world.world; // PUT body: {world: ...}
    const state = isObject(world.initialGameState) ? world.initialGameState : world;
    const records = new Map();
    const settings = {};
    let layout;
    if (isObject(state.entities)) {
      layout = 'entities';
      for (const [id, entity] of Object.entries(state.entities)) {
        const comps = isObject(entity) && isObject(entity.components) ? entity.components : {};
        const kinds = Object.keys(comps);
        const main = kinds.find(k => DATA.components.includes(k)) || kinds[0] || 'Entity';
        const named = Object.values(comps).find(c => isObject(c) && (typeof c.name === 'string' || typeof c.title === 'string'));
        records.set(id, {id, kind: main, label: named ? (named.name || named.title) : '', data: entity});
      }
    } else {
      const found = OLD_SECTIONS.filter(k => isObject(state[k]));
      if (!found.length) throw new Error('missing an entities table or record sections (is this a world file?)');
      layout = 'sections';
      for (const section of found) {
        for (const [key, value] of Object.entries(state[section])) {
          records.set(section + '/' + key, {id: key, kind: section, label: isObject(value) ? (value.name || value.title || '') : '', data: value});
        }
      }
    }
    for (const [k, v] of Object.entries(state)) {
      if (k !== 'entities' && !(layout === 'sections' && OLD_SECTIONS.includes(k))) settings['initialGameState.' + k] = v;
    }
    if (state !== world) for (const [k, v] of Object.entries(world)) if (k !== 'initialGameState') settings[k] = v;
    return {records, settings, layout};
  }

  // ---- differences -----------------------------------------------------------
  const same = (a, b) => a === b || JSON.stringify(a) === JSON.stringify(b);
  function diff(a, b, path, outList, depth) {
    if (same(a, b)) return;
    if (isObject(a) && isObject(b) && depth < 5) {
      for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) diff(a[k], b[k], path ? path + '.' + k : k, outList, depth + 1);
      return;
    }
    outList.push({path, before: a, after: b});
  }
  function describe(v) {
    if (v === undefined) return '<span class="muted">not set</span>';
    if (v === null) return code('null');
    if (typeof v === 'string') return v.length > 120 ? 'text, ' + plural(v.length, 'character') : code(JSON.stringify(v));
    if (Array.isArray(v)) return 'list of ' + plural(v.length, 'item');
    if (isObject(v)) return 'object with ' + plural(Object.keys(v).length, 'key');
    return code(String(v));
  }
  function change(c) {
    let note = '';
    if (typeof c.before === 'string' && typeof c.after === 'string' && (c.before.length > 120 || c.after.length > 120)) {
      const d = c.after.length - c.before.length;
      note = ' <span class="muted">(' + (d === 0 ? 'same length, text edited' : (d > 0 ? '+' : '−') + plural(Math.abs(d), 'character')) + ')</span>';
    } else if (Array.isArray(c.before) && Array.isArray(c.after)) {
      const d = c.after.length - c.before.length;
      note = d ? ' <span class="muted">(' + (d > 0 ? '+' : '−') + plural(Math.abs(d), 'item') + ')</span>' : ' <span class="muted">(items changed)</span>';
    }
    return '<li>' + code(c.path) + ': ' + describe(c.before) + ' → ' + describe(c.after) + note + '</li>';
  }

  function compare(a, b) {
    const added = [], removed = [], changed = [];
    for (const [key, rec] of b.records) if (!a.records.has(key)) added.push(rec);
    for (const [key, rec] of a.records) {
      if (!b.records.has(key)) { removed.push(rec); continue; }
      const list = [];
      diff(rec.data, b.records.get(key).data, '', list, 0);
      if (list.length) changed.push({rec: b.records.get(key), list});
    }
    const settings = [];
    for (const k of new Set([...Object.keys(a.settings), ...Object.keys(b.settings)])) diff(a.settings[k], b.settings[k], k, settings, 1);
    return {added, removed, changed, settings};
  }

  // ---- output ------------------------------------------------------------------
  const recLine = r => '<li data-kind="' + esc(r.kind) + '" data-search="' + esc((r.id + ' ' + r.label + ' ' + r.kind).toLowerCase()) + '">' +
    '<span class="compare-kind">' + esc(r.kind) + '</span> ' + (r.label ? '<strong>' + esc(r.label) + '</strong> ' : '') + code(r.id);
  function render(result, a, b) {
    const {added, removed, changed, settings} = result;
    const kinds = [...new Set([...added, ...removed, ...changed.map(c => c.rec)].map(r => r.kind))].sort();
    const quiet = !added.length && !removed.length && !changed.length && !settings.length;
    let html = '<div class="checker-summary ' + (removed.length ? 'checker-warning' : '') + '" role="status"><p><strong>' +
      (quiet ? 'The two files hold the same world data.' :
        [plural(added.length, 'record') + ' added', plural(removed.length, 'record') + ' removed', plural(changed.length, 'record') + ' changed',
         plural(settings.length, 'setting change')].join(' · ')) + '</strong></p><p class="small muted">Old: ' + esc(names.old) + ' (' + plural(a.records.size, 'record') + ') · New: ' +
      esc(names.new) + ' (' + plural(b.records.size, 'record') + ')' + (a.layout !== b.layout ? ' · The files use different layouts, so every record may show as removed and added.' : '') + '</p></div>';
    if (!quiet && kinds.length > 1) {
      html += '<div class="checker-row compare-filter"><label for="compare-kind">Show records of type</label><select id="compare-kind"><option value="">All types</option>' +
        kinds.map(k => '<option>' + esc(k) + '</option>').join('') + '</select><input id="compare-q" type="search" placeholder="Filter by name or id" aria-label="Filter by name or id"></div>';
    }
    if (removed.length) {
      html += '<section class="compare-group compare-removed"><h2 id="removed">Removed records <span class="month-count">' + removed.length + '</span></h2>' +
        '<p class="small muted">Check that each removal was intended. A missing record also breaks every link and trigger that pointed at it.</p><ul class="compare-list">' +
        removed.map(r => recLine(r) + '</li>').join('') + '</ul></section>';
    }
    if (added.length) {
      html += '<section class="compare-group"><h2 id="added">Added records <span class="month-count">' + added.length + '</span></h2><ul class="compare-list">' +
        added.map(r => recLine(r) + '</li>').join('') + '</ul></section>';
    }
    if (changed.length) {
      html += '<section class="compare-group"><h2 id="changed">Changed records <span class="month-count">' + changed.length + '</span></h2><ul class="compare-list">' +
        changed.map(c => recLine(c.rec) + ' <span class="muted small">' + plural(c.list.length, 'field') + '</span><details><summary>Show changes</summary><ul class="compare-fields">' +
          c.list.slice(0, 200).map(change).join('') + (c.list.length > 200 ? '<li class="muted">…and ' + (c.list.length - 200) + ' more</li>' : '') + '</ul></details></li>').join('') + '</ul></section>';
    }
    if (settings.length) {
      html += '<section class="compare-group"><h2 id="settings-changes">Setting changes <span class="month-count">' + settings.length + '</span></h2><ul class="compare-fields">' +
        settings.slice(0, 300).map(change).join('') + '</ul></section>';
    }
    out.innerHTML = html;
    out.hidden = false;
    const kindSel = document.getElementById('compare-kind');
    const q = document.getElementById('compare-q');
    const apply = () => {
      const k = kindSel ? kindSel.value : '';
      const words = (q ? q.value : '').toLowerCase().split(/\s+/).filter(Boolean);
      out.querySelectorAll('.compare-list>li').forEach(li => {
        li.hidden = (k && li.dataset.kind !== k) || !words.every(w => li.dataset.search.includes(w));
      });
    };
    if (kindSel) kindSel.addEventListener('change', apply);
    if (q) q.addEventListener('input', apply);
    out.focus({preventScroll: true});
    out.scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start'});
  }

  // Pasted JSON wins over a chosen file for that side; choosing a file clears the paste box.
  const pasteBox = side => document.getElementById('compare-' + side + '-text');
  function source(side) {
    const box = pasteBox(side);
    if (box && box.value.trim()) {
      names[side] = side === 'old' ? 'the pasted older copy' : 'the pasted newer copy';
      return box.value;
    }
    return sides[side];
  }

  function run() {
    try {
      const oldText = source('old');
      const newText = source('new');
      if (!oldText || !newText) throw new Error('choose or paste both files first');
      let a, b;
      try { a = normalize(oldText); } catch (e) { throw new Error('the older file is ' + e.message); }
      try { b = normalize(newText); } catch (e) { throw new Error('the newer file is ' + e.message); }
      render(compare(a, b), a, b);
    } catch (e) {
      out.innerHTML = '<div class="checker-summary checker-error" role="status"><p><strong>Could not compare: ' + esc(e.message) + '.</strong></p></div>';
      out.hidden = false;
    }
  }

  function bind(side) {
    const input = document.getElementById('compare-' + side);
    const zone = input.closest('.checker-drop');
    const status = zone.querySelector('.compare-file');
    const take = file => {
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        sides[side] = String(reader.result); names[side] = file.name; status.textContent = file.name; zone.classList.add('is-loaded');
        const box = pasteBox(side);
        if (box) box.value = '';
      };
      reader.readAsText(file);
    };
    input.addEventListener('change', () => take(input.files[0]));
    zone.addEventListener('dragover', e => { e.preventDefault(); zone.classList.add('is-over'); });
    zone.addEventListener('dragleave', () => zone.classList.remove('is-over'));
    zone.addEventListener('drop', e => { e.preventDefault(); zone.classList.remove('is-over'); take(e.dataTransfer.files[0]); });
  }
  bind('old');
  bind('new');
  form.addEventListener('submit', e => { e.preventDefault(); run(); });

  document.querySelector('[data-compare-sample]').addEventListener('click', () => {
    // The starter world against an edited copy: one record removed, one added, fields changed.
    const before = {initialGameState: {entities: DATA.sample}};
    const after = JSON.parse(JSON.stringify(before));
    const ents = after.initialGameState.entities;
    const ids = Object.keys(ents);
    const npc = ids.find(id => ents[id].components && ents[id].components.NPC);
    const region = ids.find(id => ents[id].components && ents[id].components.Region);
    const trait = ids.find(id => ents[id].components && ents[id].components.Trait);
    if (trait) delete ents[trait];
    if (region) ents[region].components.Region.x = 3;
    if (npc) ents[npc].components.NPC.basicInfo = String(ents[npc].components.NPC.basicInfo || '') + ' She has kept the harbor ledger since the storm and trusts no one who arrives by sea.';
    ents.trat0099 = {id: 'trat0099', components: {Trait: {name: 'Storm-Touched', description: 'You survived the harbor storm.'}}};
    ['old', 'new'].forEach(side => { const box = pasteBox(side); if (box) box.value = ''; });
    sides.old = JSON.stringify(before); names.old = 'starter world';
    sides.new = JSON.stringify(after); names.new = 'edited copy';
    form.querySelectorAll('.compare-file').forEach((s, i) => { s.textContent = i ? 'edited copy (sample)' : 'starter world (sample)'; });
    run();
  });
  window.voyageCompare = {normalize, compare};
})();
