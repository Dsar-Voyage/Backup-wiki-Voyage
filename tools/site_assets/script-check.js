/* Script checker: reads one trigger script against the rules in the trigger recipes. It never runs the script.
   window.VoyageScriptCheck.findings(source, {recurring}) is shared with the trigger builder. */
(() => {
  'use strict';
  const lint = window.VoyageScriptLint;
  if (!lint) return;
  const {codeOnly, strayReturns} = lint;
  const RECIPE = {
    wrap: 'articles/trigger-recipes.html#1-wrap-every-script-in-a-function',
    cap: 'articles/trigger-recipes.html#3-stay-under-10-effects-per-trigger',
    oneshot: 'articles/trigger-recipes.html#7-a-one-shot-that-retries-until-it-is-done',
    pack: 'articles/trigger-recipes.html#9-pack-storage-into-strings',
    ids: 'articles/trigger-recipes.html#10-add-new-v38-records-through-typed-triggers',
    length: 'articles/troubleshooting.html#a-trigger-passes-draft-validation-but-publishing-fails',
  };
  const ID = /^[A-Za-z0-9_-]{8}$/;
  const ID_FIELDS = ['npc', 'item', 'questId', 'eventId', 'entity', 'location', 'area', 'trait'];

  function lineOf(text, index) { return text.slice(0, index).split('\n').length; }

  function findings(source, options) {
    const opts = options || {};
    const out = [];
    const add = (severity, title, detail, link, lines) => out.push({severity, title, detail, link, lines: lines || []});
    if (!source.trim()) return out;
    const code = codeOnly(source);

    const returns = strayReturns(source);
    if (returns.length) {
      add('error', 'A return outside any function',
        'Voyage runs the script at the top level, where a bare <code>return</code> is a syntax error, so the whole script never runs. Wrap the code in <code>(function () { … })();</code>.',
        RECIPE.wrap, returns);
    }
    const body = code.trim();
    const wrapped = /^\(?\s*(function\b|\(\s*\)\s*=>|async\b)/.test(body) || /^!function\b/.test(body);
    if (!returns.length && !wrapped) {
      add('info', 'Not wrapped in a function',
        'The script works as it is, but wrapping it lets you leave early with <code>return</code> later without breaking it.', RECIPE.wrap);
    }

    const pushes = [...code.matchAll(/\beffects\s*\.\s*push\s*\(/g)];
    if (pushes.length > 10) {
      add('warning', pushes.length + ' effects.push calls',
        'One trigger applies at most 10 effects in a turn, counting the ones its script pushes. Effects past the tenth are lost.',
        RECIPE.cap, pushes.map(m => lineOf(code, m.index)));
    }
    const loopPush = [];
    const loopRe = /\b(for|while)\s*\(|\.\s*(forEach|map)\s*\(/g;
    let m;
    while ((m = loopRe.exec(code))) {
      const start = code.indexOf('{', m.index);
      if (start < 0) continue;
      let depth = 0;
      let end = start;
      for (; end < code.length; end += 1) {
        if (code[end] === '{') depth += 1;
        else if (code[end] === '}') { depth -= 1; if (depth === 0) break; }
      }
      const inner = code.slice(start, end);
      const p = inner.search(/\beffects\s*\.\s*push\s*\(/);
      if (p >= 0) loopPush.push(lineOf(code, start + p));
    }
    if (loopPush.length) {
      add('warning', 'effects.push inside a loop',
        'A loop can push more than 10 effects; the extra ones are lost. Cap the loop (for example <code>ids.slice(0, 9)</code>) and hand the rest to a follower trigger through storage.',
        RECIPE.cap, [...new Set(loopPush)]);
    }

    const skips = [...code.matchAll(/\bskip\s*=\s*true\b/g)];
    if (skips.length && !opts.recurring) {
      add('warning', 'skip = true in a one-shot trigger',
        'A trigger that is not recurring runs once. If the script sets <code>skip = true</code> to wait for a later turn, make the trigger recurring and let the script decide when it is done.',
        RECIPE.oneshot, skips.map(x => lineOf(code, x.index)));
    }

    const literal = [...code.matchAll(/\bstorage\s*(\.\s*[A-Za-z_$][\w$]*|\[[^\]]*\])\s*=\s*[[{]/g)];
    if (literal.length) {
      add('info', 'Storage set to an array or object',
        'Script kills followed the number of objects loaded into the script isolate, storage arrays and objects included. Large worlds keep each value as one JSON string per key.',
        RECIPE.pack, literal.map(x => lineOf(code, x.index)));
    }

    const named = [];
    const pushRe = /\beffects\s*\.\s*push\s*\(\s*\{/g;
    while ((m = pushRe.exec(code))) {
      const close = code.indexOf('}', m.index);
      const raw = source.slice(m.index, close + 1);
      for (const field of ID_FIELDS) {
        const hit = raw.match(new RegExp('\\b' + field + '\\s*:\\s*["\']([^"\']+)["\']'));
        if (hit && ID.test(hit[1])) named.push(lineOf(code, m.index));
      }
    }
    if (named.length) {
      add('info', 'Pushed effects name a record id',
        'Fine for records saved under your own 8-character key. A record that got a server-generated id has a different id in every world, and text inside scripts is not converted on save.',
        RECIPE.ids, [...new Set(named)]);
    }

    if (source.length > 10000) {
      add('warning', 'Over 10,000 characters',
        'A trigger over 10,000 characters can pass draft validation and fail at publish. This script alone is ' + source.length.toLocaleString('en-US') + ' characters.',
        RECIPE.length);
    }
    return out;
  }

  window.VoyageScriptCheck = {findings, RECIPE};

  const form = document.querySelector('[data-script-check]');
  if (!form) return;
  const root = document.body.dataset.root || './';
  const text = document.getElementById('script-text');
  const recurring = document.getElementById('script-recurring');
  const out = document.getElementById('script-results');
  const LABEL = {error: 'Error', warning: 'Warning', info: 'Note'};
  const ORDER = {error: 0, warning: 1, info: 2};
  const SAMPLE = [
    '// Sample with problems: a bare return, a loop that can push past 10 effects,',
    '// and skip = true in a one-shot trigger.',
    'if (storage.festivalOpened) return;',
    'var guests = JSON.parse(storage.guests || "[]");',
    'guests.forEach(function (id) {',
    '  effects.push({ type: "npc-placement", npc: id, operation: "moveHere" });',
    '});',
    'storage.festivalState = { opened: true, day: 3 };',
    'if (guests.length === 0) skip = true;',
    'effects.push({ type: "story", instruction: "Lanterns rise over the harbor." });',
  ].join('\n');

  function render() {
    const list = findings(text.value, {recurring: recurring.checked}).sort((a, b) => ORDER[a.severity] - ORDER[b.severity]);
    const counts = {error: 0, warning: 0, info: 0};
    list.forEach(f => { counts[f.severity] += 1; });
    const tone = counts.error ? 'error' : counts.warning ? 'warning' : 'ok';
    const summary = !text.value.trim() ? 'Paste a script first.'
      : counts.error ? 'This script will not run as it is.'
      : counts.warning ? 'The script runs, with warnings.'
      : list.length ? 'No problems found; see the notes.' : 'No problems found.';
    const items = list.map(f => '<li class="finding finding-' + f.severity + '"><span class="finding-tag">' + LABEL[f.severity] + '</span><div class="finding-body"><h3>' +
      f.title + '</h3><p>' + f.detail + ' <a href="' + root + f.link + '">Read the recipe</a></p>' +
      (f.lines.length ? '<p class="small muted">Line ' + f.lines.slice(0, 12).join(', ') + (f.lines.length > 12 ? '…' : '') + '</p>' : '') + '</div></li>').join('');
    out.innerHTML = '<div class="checker-summary checker-' + tone + '" role="status"><p><strong>' + summary + '</strong> ' +
      (text.value.trim() ? text.value.length.toLocaleString('en-US') + ' characters, ' + text.value.split('\n').length + ' lines.' : '') + '</p></div>' +
      (items ? '<ol class="findings">' + items + '</ol>' : '') +
      '<p class="small muted">The script was read, not run. The official validator and a test game have the final word.</p>';
    out.hidden = false;
    out.focus({preventScroll: true});
  }

  form.addEventListener('submit', event => { event.preventDefault(); render(); });
  document.querySelector('[data-script-sample]').addEventListener('click', () => { text.value = SAMPLE; recurring.checked = false; render(); });
})();
