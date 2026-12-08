/* World checker: reads a Voyage world file in the browser and reports problems the
   wiki has evidence for. Nothing is uploaded; the file never leaves this page. */
(() => {
  'use strict';
  const dataNode = document.getElementById('checker-data');
  if (!dataNode) return;
  const DATA = JSON.parse(dataNode.textContent);
  const form = document.querySelector('[data-checker]');
  const fileInput = document.getElementById('checker-file');
  const textInput = document.getElementById('checker-text');
  const branchSelect = document.getElementById('checker-branch');
  const drop = document.querySelector('.checker-drop');
  const out = document.getElementById('checker-results');
  const root = document.body.dataset.root || './';

  const SEVERITY = {error: 0, warning: 1, info: 2};
  const PORTRAIT_PREFIX = 'https://images.aidungeon.com/user_content/';
  const LABEL = {error: 'Error', warning: 'Warning', info: 'Note'};

  // ---- helpers -----------------------------------------------------------
  const isObject = value => value !== null && typeof value === 'object' && !Array.isArray(value);
  const escapeHtml = text => String(text).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const code = text => '<code>' + escapeHtml(text) + '</code>';
  const plural = (n, word, many) => n + ' ' + (n === 1 ? word : (many || word + 's'));

  function countNodes(value) {
    // Arrays and objects, the unit the script-kills measurements counted.
    let n = 0;
    const stack = [value];
    while (stack.length) {
      const item = stack.pop();
      if (item && typeof item === 'object') {
        n += 1;
        for (const child of Array.isArray(item) ? item : Object.values(item)) stack.push(child);
      }
    }
    return n;
  }

  // Values at a links.json path: "a.b" plain keys, "0" = every list item, "{id}" = every map key.
  function valuesAt(component, path) {
    let current = [component];
    for (const part of path.split('.')) {
      const next = [];
      for (const item of current) {
        if (item === null || item === undefined) continue;
        if (part === '{id}') {
          if (isObject(item)) next.push(...Object.keys(item));
        } else if (/^\d+$/.test(part)) {
          if (Array.isArray(item)) next.push(...item);
        } else if (isObject(item) && part in item) {
          next.push(item[part]);
        }
      }
      current = next;
    }
    const ids = [];
    for (const value of current) {
      if (typeof value === 'string' && value) ids.push(value);
      else if (Array.isArray(value)) value.forEach(v => { if (typeof v === 'string' && v) ids.push(v); });
    }
    return ids;
  }

  // Finds `return` statements that are not inside any function. Comments and string literals are
  // removed first. A heuristic: it reads the code, it does not run it.
  // Blanks comments, strings, template text and regex literals, keeping newlines so line numbers hold.
  function codeOnly(source) {
    let out = '';
    let i = 0;
    let last = '';  // last significant character outside literals
    let lastWord = '';
    const n = source.length;
    const blank = text => text.replace(/[^\n]/g, ' ');
    while (i < n) {
      const ch = source[i];
      const next = source[i + 1];
      if (ch === '/' && next === '/') {
        let j = source.indexOf('\n', i);
        if (j < 0) j = n;
        out += blank(source.slice(i, j));
        i = j;
      } else if (ch === '/' && next === '*') {
        let j = source.indexOf('*/', i + 2);
        j = j < 0 ? n : j + 2;
        out += blank(source.slice(i, j));
        i = j;
      } else if (ch === '"' || ch === "'" || ch === '`') {
        let j = i + 1;
        while (j < n && source[j] !== ch) {
          if (source[j] === '\\') j += 1;
          else if (ch !== '`' && source[j] === '\n') break;
          j += 1;
        }
        j = Math.min(n, j + 1);
        out += '""' + blank(source.slice(i + 2, j));
        i = j;
        last = '"';
      } else if (ch === '/' && (last === '' || /[(,=:[!&|?{};+\-*%~^<>]/.test(last) || /^(return|typeof|case|do|else|in|of|void|yield|await)$/.test(lastWord))) {
        let j = i + 1;
        let inClass = false;
        while (j < n && source[j] !== '\n') {
          const c = source[j];
          if (c === '\\') j += 1;
          else if (c === '[') inClass = true;
          else if (c === ']') inClass = false;
          else if (c === '/' && !inClass) break;
          j += 1;
        }
        j += 1;
        while (j < n && /[a-z]/i.test(source[j])) j += 1;
        out += '/r/' + blank(source.slice(i + 3, j));
        i = j;
        last = '/';
        lastWord = '';
      } else {
        out += ch;
        if (/\S/.test(ch)) {
          last = ch;
          if (/[\w$]/.test(ch)) {
            let k = i;
            while (k > 0 && /[\w$]/.test(source[k - 1])) k -= 1;
            lastWord = source.slice(k, i + 1);
          } else {
            lastWord = '';
          }
        }
        i += 1;
      }
    }
    return out;
  }

  function strayReturns(source) {
    const text = codeOnly(source);
    const stack = [];
    const found = [];
    const blockWords = /\b(if|for|while|switch|catch|with)\s*$/;
    for (let i = 0; i < text.length; i += 1) {
      const ch = text[i];
      if (ch === '{') {
        const before = text.slice(Math.max(0, i - 400), i).replace(/\s+$/, '');
        let kind = 'block';
        if (/=>$/.test(before)) kind = 'function';
        else if (/\)$/.test(before)) {
          let depth = 0;
          let j = before.length - 1;
          for (; j >= 0; j -= 1) {
            if (before[j] === ')') depth += 1;
            else if (before[j] === '(') { depth -= 1; if (depth === 0) break; }
          }
          const head = before.slice(0, Math.max(0, j)).replace(/\s+$/, '');
          kind = blockWords.test(head) ? 'block' : 'function';
        } else if (/\bclass\b[^{;]*$/.test(before)) kind = 'function';
        stack.push(kind);
      } else if (ch === '}') {
        stack.pop();
      } else if (ch === 'r' && text.startsWith('return', i) && !/[\w$.]/.test(text[i - 1] || '') && !/[\w$]/.test(text[i + 6] || '')) {
        if (!stack.includes('function')) {
          found.push(text.slice(0, i).split('\n').length);
        }
      }
    }
    return found;
  }

  // ---- the checks ----------------------------------------------------------
  function check(raw, branchKey) {
    const branch = DATA.branches[branchKey];
    const findings = [];
    const add = (severity, rule, title, detail, items) => findings.push({severity, rule, title, detail, items: items || []});
    let doc;
    try {
      doc = JSON.parse(raw);
    } catch (error) {
      add('error', 'json', 'The file is not valid JSON', escapeHtml(error.message) + '. Voyage reads world files as JSON, so nothing else can be checked until it parses.');
      return {findings, stats: null};
    }
    if (!isObject(doc)) {
      add('error', 'json', 'The file is not a world document', 'Expected a JSON object at the top level.');
      return {findings, stats: null};
    }
    // A Creator API download wraps the world as {data: {world: {...}}}; a world PUT body is {world: {...}}.
    let world = doc;
    if (isObject(world.data)) world = world.data;
    if (isObject(world.world)) world = world.world;
    const state = isObject(world.initialGameState) ? world.initialGameState : world;
    const where = state === world ? '' : 'initialGameState.';
    if (!isObject(state.entities)) {
      const old = ['npcs', 'locations', 'regions', 'triggers', 'traits', 'storyStarts', 'quests', 'parties'].filter(k => k in state);
      add('error', 'layout', 'No ' + code(where + 'entities') + ' table',
        old.length
          ? 'This file uses the older section layout (' + old.map(code).join(', ') + '). Current branches keep every record in one entities table. Saving an old-layout backup has published a world with empty collections; convert it first.'
          : 'Current world files keep every record in ' + code(where + 'entities') + '. Check that this is a world file and not a save or an API response wrapper.');
      return {findings, stats: null};
    }
    const entities = state.entities;
    const ids = new Set(Object.keys(entities));
    const byComponent = {};
    let mismatched = 0;
    for (const [id, entity] of Object.entries(entities)) {
      if (!isObject(entity) || !isObject(entity.components)) continue;
      if (entity.id !== undefined && entity.id !== id) mismatched += 1;
      for (const name of Object.keys(entity.components)) (byComponent[name] = byComponent[name] || []).push(id);
    }
    const nameOf = id => {
      const c = (entities[id] || {}).components || {};
      for (const value of Object.values(c)) if (isObject(value) && typeof value.name === 'string' && value.name) return value.name;
      return id;
    };
    const label = id => code(id) + (nameOf(id) !== id ? ' ' + escapeHtml(nameOf(id)) : '');

    // Version and branch.
    const version = state.heroesVersion;
    if (typeof version === 'number' && version > branch.heroesVersion) {
      add('warning', 'version', 'Saved for a newer branch',
        'This file says V' + escapeHtml(version) + ', but ' + escapeHtml(branchKey) + ' reads V' + branch.heroesVersion +
        '. A file downloaded from a newer branch can carry a layout the older one does not accept. Download it again from the branch you save to.');
    } else if (typeof version === 'number' && version < branch.heroesVersion) {
      add('info', 'version', 'Older document version',
        'This file says V' + escapeHtml(version) + '; ' + escapeHtml(branchKey) + ' is on V' + branch.heroesVersion + '. The server upgrades older documents when they load, so check the record pages for fields that changed.');
    }
    if (mismatched) {
      add('warning', 'entities', plural(mismatched, 'record') + ' with an id that differs from its key',
        'Each record in ' + code('entities') + ' is stored under its own id. A different ' + code('id') + ' inside the record makes links ambiguous.');
    }

    // Unknown components.
    const known = new Set(branch.components.concat(branch.extraComponents));
    const unknown = Object.keys(byComponent).filter(name => !known.has(name)).sort();
    if (unknown.length) {
      add('info', 'components', plural(unknown.length, 'component') + ' this branch’s probes do not cover',
        'These names are not in the wiki’s record list for ' + escapeHtml(branchKey) + '. They may be valid; check them against the Creator API contract.',
        unknown.map(name => code(name) + ' on ' + plural(byComponent[name].length, 'record')));
    }

    // Required fields, from the validator's empty-record probes. Trigger conditions and effects are
    // reported by the trigger check below instead.
    const kindOf = value => Array.isArray(value) ? 'array' : typeof value;
    for (const [component, fields] of Object.entries(branch.required || {})) {
      const problems = [];
      for (const id of byComponent[component] || []) {
        const record = entities[id].components[component];
        if (!isObject(record)) continue;
        const missing = [];
        const wrong = [];
        for (const f of fields) {
          if (component === 'TriggerDefinition' && (f.field === 'conditions' || f.field === 'effects')) continue;
          const value = record[f.field];
          if (value === undefined || value === null) missing.push(code(f.field));
          else if (f.kind === 'enum' && f.options.length && !f.options.includes(value)) wrong.push(code(f.field) + ' must be one of ' + f.options.map(o => code(o)).join(', '));
          else if (['string', 'number', 'array'].includes(f.kind) && kindOf(value) !== f.kind) wrong.push(code(f.field) + ' must be ' + (f.kind === 'array' ? 'a list' : 'a ' + f.kind));
        }
        if (missing.length || wrong.length) {
          problems.push(label(id) + ': ' + [missing.length ? 'missing ' + missing.join(', ') : '', wrong.join('; ')].filter(Boolean).join('; '));
        }
      }
      if (problems.length) add('error', 'required', plural(problems.length, component + ' record', component + ' records') + ' with missing or mistyped required fields',
        'The validator rejects a ' + code(component) + ' without these fields (“Expecting … but instead got: undefined”).', problems);
    }

    // Item tiers.
    const items = state.itemSettings;
    const tiers = isObject(items) ? items.tiers : undefined;
    if (!isObject(tiers)) {
      add('error', 'item-tiers', 'Item tiers are missing',
        'The validator rejects a world without ' + code('itemSettings.tiers') + ' with “Item tiers must be an object”.');
    } else {
      const n = Object.keys(tiers).length;
      if (n < 1 || n > 10) add('error', 'item-tiers', 'Wrong number of item tiers', 'Found ' + n + '. The validator expects between 1 and 10 item tiers.');
    }

    // Record links.
    for (const link of branch.links) {
      const owners = byComponent[link.component] || [];
      const broken = [];
      for (const owner of owners) {
        for (const target of valuesAt(entities[owner].components[link.component], link.field)) {
          if (!ids.has(target)) broken.push(label(owner) + ' → ' + code(target));
        }
      }
      if (!broken.length) continue;
      const severity = link.severity || 'info';
      const what = severity === 'error' ? 'The validator rejects these at draft and publish.'
        : severity === 'warning' ? 'The validator warns about these but still saves the world.'
          : 'The validator did not flag a missing target here in testing, so it may save without a word.';
      add(severity, 'links', plural(broken.length, 'broken link') + ' in ' + code(link.component + '.' + link.field.replace('.0.', '[].').replace('.{id}', '{}')),
        'These point at ids that are not in the entities table. ' + what, broken);
    }

    // Areas with no Location (v38 layout).
    if (branch.layout === 'v38-components' && byComponent.Area) {
      const owned = new Set();
      for (const id of byComponent.Location || []) {
        const areas = entities[id].components.Location.areas;
        if (isObject(areas)) Object.keys(areas).forEach(a => owned.add(a));
      }
      const loose = byComponent.Area.filter(id => !owned.has(id));
      if (loose.length) add('error', 'areas', plural(loose.length, 'area') + ' with no Location',
        'An Area must be listed in a Location’s ' + code('areas') + '. The validator says “Area … has no Location”.', loose.map(label));
    }

    // Triggers.
    const triggers = byComponent.TriggerDefinition || [];
    const malformed = [];
    const manyEffects = [];
    const manyConditions = [];
    const returns = [];
    const longTriggers = [];
    const selfSkips = [];
    let triggerNodes = 0;
    for (const id of triggers) {
      const t = entities[id].components.TriggerDefinition;
      triggerNodes += countNodes(t);
      if (!isObject(t)) continue;
      if (!Array.isArray(t.conditions) || !Array.isArray(t.effects)) malformed.push(label(id));
      if (Array.isArray(t.effects) && t.effects.length > 10) manyEffects.push(label(id) + ' has ' + t.effects.length);
      if (Array.isArray(t.conditions) && t.conditions.length > 5) manyConditions.push(label(id) + ' has ' + t.conditions.length);
      const size = JSON.stringify(t).length;
      if (size > 10000) longTriggers.push(label(id) + ': about ' + size.toLocaleString('en-US') + ' characters');
      for (const [key, value] of Object.entries(t)) {
        if (/script/i.test(key) && typeof value === 'string' && value.trim()) {
          const lines = strayReturns(value);
          if (lines.length) returns.push(label(id) + ' · ' + code(key) + ' line ' + lines.slice(0, 3).join(', ') + (lines.length > 3 ? '…' : ''));
          if (t.recurring !== true && /\bskip\s*=\s*true\b/.test(codeOnly(value))) selfSkips.push(label(id) + ' · ' + code(key));
        }
      }
    }
    // npc-portrait effects anywhere in the world (triggers, quest triggers, event effects).
    const portraitLinks = [];
    for (const id of ids) {
      const stack = [entities[id].components];
      while (stack.length) {
        const item = stack.pop();
        if (!item || typeof item !== 'object') continue;
        if (!Array.isArray(item) && item.type === 'npc-portrait') {
          const value = item.value;
          if (typeof value !== 'string' || !value.startsWith(PORTRAIT_PREFIX)) {
            portraitLinks.push(label(id) + ': ' + (typeof value === 'string' ? code(value.length > 70 ? value.slice(0, 70) + '…' : value) : 'no link'));
          } else if (value.length > 512) {
            portraitLinks.push(label(id) + ': link is ' + value.length + ' characters');
          }
        }
        for (const child of Array.isArray(item) ? item : Object.values(item)) if (child && typeof child === 'object') stack.push(child);
      }
    }
    if (malformed.length) add('error', 'triggers', plural(malformed.length, 'trigger') + ' missing conditions or effects',
      'The validator rejects a trigger without both lists (“missing conditions or effects”). Empty lists are allowed.', malformed);
    if (returns.length) add('error', 'scripts', plural(returns.length, 'script') + ' with a top-level ' + code('return'),
      'Scripts run at the top level, where a bare ' + code('return') + ' is a syntax error. The script never runs and Studio shows no error. Wrap the body in ' + code('(function () { … })();') + '. This check reads the code without running it, so confirm each hit.', returns);
    if (manyEffects.length) add('warning', 'triggers', plural(manyEffects.length, 'trigger') + ' with more than 10 effects',
      'One trigger applies at most 10 effects in a turn, including effects its script pushes. The rest are dropped or slip to a later tick.', manyEffects);
    if (manyConditions.length) add('warning', 'triggers', plural(manyConditions.length, 'trigger') + ' with more than 5 conditions',
      'Triggers take up to 5 typed conditions.', manyConditions);
    if (longTriggers.length) add('warning', 'trigger-length', plural(longTriggers.length, 'trigger') + ' over 10,000 characters',
      'Triggers have a 10,000-character limit that the validator checks only at publish, so a long trigger can pass draft validation and fail when you publish. This check measures each trigger record as JSON; validate with ' + code('{"stage": "publish"}') + ' to confirm.', longTriggers);
    if (selfSkips.length) add('warning', 'one-shot', plural(selfSkips.length, 'one-shot trigger') + ' whose script sets ' + code('skip = true'),
      'A non-recurring trigger whose script skipped itself was never counted as fired, so it ran every turn for the rest of the game. Make it recurring with a done flag set in the same run. This check reads the code without running it, so confirm each hit.', selfSkips);
    if (portraitLinks.length) add('error', 'portrait-url', plural(portraitLinks.length, 'portrait swap') + ' with a link the validator rejects',
      'An ' + code('npc-portrait') + ' effect needs a full link that starts with ' + code(PORTRAIT_PREFIX) + ', up to 512 characters. Short ' + code('uploads/…') + ' links and other hosts failed validation at draft and publish (' + code('trigger-npc-portrait-url') + ').', portraitLinks);
    if (triggers.length) {
      const storage = state.storage !== undefined ? countNodes(state.storage) : 0;
      const total = triggerNodes + storage;
      add(total > 4500 ? 'warning' : 'info', 'budget', 'Trigger size: about ' + total.toLocaleString('en-US') + ' arrays and objects',
        'Measured worlds kept script kills near 0.1 per turn at about 4,500 trigger arrays and objects; many small storage rows raised them sharply. ' +
        plural(triggers.length, 'trigger') + (storage ? ', plus ' + storage.toLocaleString('en-US') + ' in storage' : '') + '.');
    }

    // Traits.
    const longNarrative = [];
    const overLimit = [];
    for (const id of byComponent.Trait || []) {
      const t = entities[id].components.Trait;
      if (!isObject(t)) continue;
      const narrative = typeof t.traitNarrativeEffects === 'string' ? t.traitNarrativeEffects.length : 0;
      const description = typeof t.description === 'string' ? t.description.length : 0;
      if (description + narrative > 6000) overLimit.push(label(id) + ': ' + (description + narrative).toLocaleString('en-US') + ' characters');
      else if (narrative > 1000) longNarrative.push(label(id) + ': ' + narrative.toLocaleString('en-US') + ' characters');
    }
    if (overLimit.length) add('error', 'traits', plural(overLimit.length, 'trait') + ' over the 6,000-character limit',
      'The validator limits description plus narrative effects to 6,000 characters.', overLimit);
    if (longNarrative.length) add('warning', 'traits', plural(longNarrative.length, 'trait') + ' with narrative effects over 1,000 characters',
      'The narrator reads only the first 1,000 characters of a trait’s narrative effects. Put the rules it must follow first.', longNarrative);

    const stats = {records: ids.size, components: Object.keys(byComponent).length, triggers: triggers.length,
      version: typeof version === 'number' ? 'V' + version + (state.compatibilityRevision !== undefined ? ' · rev ' + state.compatibilityRevision : '') : 'unknown'};
    return {findings, stats};
  }

  // ---- rendering -----------------------------------------------------------
  function render(result, branchKey, source) {
    const findings = result.findings.sort((a, b) => SEVERITY[a.severity] - SEVERITY[b.severity]);
    const counts = {error: 0, warning: 0, info: 0};
    findings.forEach(f => { counts[f.severity] += 1; });
    let summary;
    if (counts.error) summary = plural(counts.error, 'error') + (counts.warning ? ' and ' + plural(counts.warning, 'warning') : '') + '. Fix the errors before you save.';
    else if (counts.warning) summary = 'No errors found. ' + plural(counts.warning, 'warning') + ' to review.';
    else summary = 'No problems found by these checks.';
    const tone = counts.error ? 'error' : counts.warning ? 'warning' : 'ok';
    const stats = result.stats
      ? '<dl class="checker-stats"><div><dt>Records</dt><dd>' + result.stats.records.toLocaleString('en-US') + '</dd></div><div><dt>Component types</dt><dd>' +
        result.stats.components + '</dd></div><div><dt>Triggers</dt><dd>' + result.stats.triggers.toLocaleString('en-US') + '</dd></div><div><dt>Document</dt><dd>' +
        escapeHtml(result.stats.version) + '</dd></div></dl>'
      : '';
    const items = findings.map(f => {
      const why = DATA.rules[f.rule];
      const list = f.items.length
        ? '<details class="checker-items"' + (f.items.length <= 6 ? ' open' : '') + '><summary>' + plural(f.items.length, 'item') + '</summary><ul>' +
          f.items.slice(0, 200).map(i => '<li>' + i + '</li>').join('') + (f.items.length > 200 ? '<li class="muted">and ' + (f.items.length - 200) + ' more</li>' : '') + '</ul></details>'
        : '';
      return '<li class="finding finding-' + f.severity + '"><span class="finding-tag">' + LABEL[f.severity] + '</span><div class="finding-body"><h3>' + f.title + '</h3><p>' + f.detail +
        (why ? ' <a href="' + escapeHtml(root + why.url) + '">' + escapeHtml(why.label) + '</a>' : '') + '</p>' + list + '</div></li>';
    }).join('');
    out.innerHTML = '<div class="checker-summary checker-' + tone + '" role="status"><p><strong>' + escapeHtml(summary) + '</strong> Checked ' + escapeHtml(source) + ' against ' +
      escapeHtml(branchKey) + '.</p>' + stats + '</div>' + (items ? '<ol class="findings">' + items + '</ol>' : '') +
      '<p class="small muted">These checks cover only what the wiki has evidence for. The official validator ' + code('POST /validate') + ' has the final word.</p>';
    out.hidden = false;
    out.focus({preventScroll: true});
    out.scrollIntoView({behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start'});
  }

  function run(text, source) {
    const branchKey = branchSelect.value;
    render(check(text, branchKey), branchKey, source);
  }

  function readFile(file) {
    if (!file) return;
    if (file.size > 80 * 1024 * 1024) {
      out.hidden = false;
      out.innerHTML = '<div class="checker-summary checker-error" role="status"><p><strong>That file is over 80 MB.</strong> World files are usually a few MB.</p></div>';
      return;
    }
    const reader = new FileReader();
    reader.onload = () => run(String(reader.result), file.name);
    reader.readAsText(file);
  }

  const preferred = document.documentElement.dataset.branch;
  try {
    const saved = localStorage.getItem('voyage-wiki-branch');
    if (saved && DATA.branches[saved]) branchSelect.value = saved;
    else if (preferred && DATA.branches[preferred]) branchSelect.value = preferred;
  } catch (_) { /* storage blocked */ }

  fileInput.addEventListener('change', () => readFile(fileInput.files[0]));
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (textInput.value.trim()) run(textInput.value, 'the pasted text');
    else if (fileInput.files[0]) readFile(fileInput.files[0]);
    else textInput.focus();
  });
  ['dragenter', 'dragover'].forEach(type => drop.addEventListener(type, event => { event.preventDefault(); drop.classList.add('is-over'); }));
  ['dragleave', 'drop'].forEach(type => drop.addEventListener(type, () => drop.classList.remove('is-over')));
  drop.addEventListener('drop', event => {
    event.preventDefault();
    const file = event.dataTransfer && event.dataTransfer.files[0];
    if (file) readFile(file);
  });
  document.querySelector('[data-checker-sample]').addEventListener('click', () => {
    textInput.value = JSON.stringify(DATA.sample, null, 2);
    run(textInput.value, 'the sample world');
  });

  window.voyageChecker = {check, strayReturns};
})();
