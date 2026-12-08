'use strict';
// The only network operation is a same-origin fetch of the static search index.
document.documentElement.classList.add('js');
const preferences = {
  get(key) { try { return localStorage.getItem('voyage-wiki-' + key); } catch (_) { return null; } },
  set(key, value) { try { localStorage.setItem('voyage-wiki-' + key, value); } catch (_) { /* storage is optional */ } }
};
const initialTheme = preferences.get('theme');
if (initialTheme === 'light' || initialTheme === 'dark') document.documentElement.dataset.theme = initialTheme;

document.addEventListener('DOMContentLoaded', () => {
  const root = document.documentElement;
  const base = new URL(document.body.dataset.root, location.href);
  const explicitBranch = document.body.dataset.branch;
  const navigation = document.querySelector('.sidebar > details');
  const narrow = window.matchMedia('(max-width: 980px)');
  navigation.open = !narrow.matches;
  narrow.addEventListener('change', event => { navigation.open = !event.matches; });
  const remembered = preferences.get('branch');
  const branch = explicitBranch || (['prod', 'beta', 'alpha'].includes(remembered) ? remembered : 'prod');
  root.dataset.branch = branch;
  if (explicitBranch) preferences.set('branch', explicitBranch);
  document.querySelectorAll('[data-branch-choice]').forEach(link => {
    if (link.dataset.branchChoice === branch) link.setAttribute('aria-current', 'true');
    else link.removeAttribute('aria-current');
    link.addEventListener('click', () => preferences.set('branch', link.dataset.branchChoice));
  });
  if (!explicitBranch) {
    document.querySelectorAll('[data-branch-links]').forEach(link => {
      const targets = JSON.parse(link.dataset.branchLinks);
      link.href = new URL(targets[branch] || targets.prod, base).href;
    });
    document.querySelectorAll('[data-current-branch]').forEach(label => { label.textContent = branch; });
  }
  const theme = document.querySelector('.theme-toggle');
  const themeLabel = () => {
    const choice = root.dataset.theme || 'auto';
    theme.textContent = 'Theme: ' + choice;
    theme.setAttribute('aria-label', 'Theme: ' + choice + '. Activate to use ' + ({auto: 'light', light: 'dark', dark: 'system default'}[choice]));
  };
  themeLabel();
  theme.addEventListener('click', () => {
    const next = {auto: 'light', light: 'dark', dark: 'auto'}[root.dataset.theme || 'auto'];
    if (next === 'auto') delete root.dataset.theme;
    else root.dataset.theme = next;
    preferences.set('theme', next);
    themeLabel();
  });

  const toast = document.querySelector('.toast');
  let toastTimer;
  const announce = message => {
    toast.textContent = message;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 3000);
  };
  async function copy(text) {
    if (navigator.clipboard && window.isSecureContext) {
      try { await navigator.clipboard.writeText(text); return; } catch (_) { /* use selection fallback */ }
    }
    const previous = document.activeElement;
    const field = document.createElement('textarea');
    field.value = text;
    field.style.cssText = 'position:fixed;left:-9999px;top:0';
    document.body.append(field);
    field.select();
    const ok = document.execCommand('copy');
    field.remove();
    previous?.focus();
    if (!ok) throw new Error('Clipboard unavailable');
  }
  const treeData = new Map();
  document.addEventListener('click', async event => {
    const button = event.target.closest('.copy-node, .copy-code');
    if (!button) return;
    event.preventDefault();
    event.stopPropagation();
    try {
      let value;
      if (button.matches('.copy-code')) value = button.closest('.code-block').querySelector('pre code').textContent;
      else {
        const id = button.dataset.tree;
        if (!treeData.has(id)) treeData.set(id, JSON.parse(document.getElementById(id).textContent));
        let node = treeData.get(id);
        for (const part of JSON.parse(button.dataset.path)) node = node[part];
        value = JSON.stringify(node, null, 2);
      }
      await copy(value);
      announce('Copied to clipboard');
    } catch (_) { announce('Copy unavailable. Select the text to copy it.'); }
  });

  const input = document.getElementById('site-search');
  const list = document.getElementById('search-results');
  const live = document.getElementById('search-status');
  let indexPromise, active = -1, matches = [], timer, request = 0;
  const close = () => {
    list.hidden = true;
    input.setAttribute('aria-expanded', 'false');
    input.removeAttribute('aria-activedescendant');
    active = -1;
  };
  const load = () => {
    if (!indexPromise) indexPromise = fetch(new URL('search-index.json', base)).then(response => {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    }).catch(error => { indexPromise = null; throw error; });
    return indexPromise;
  };
  function select(position) {
    active = position;
    const items = [...list.querySelectorAll('[role=option]')];
    items.forEach((node, i) => node.setAttribute('aria-selected', String(i === active)));
    if (items[active]) {
      input.setAttribute('aria-activedescendant', items[active].id);
      items[active].scrollIntoView({block: 'nearest'});
    }
  }
  async function search() {
    const ticket = ++request;
    const query = input.value.trim().toLowerCase();
    if (!query) { close(); return; }
    try {
      const data = await load();
      if (ticket !== request) return;
      const terms = query.split(/\s+/);
      matches = data.map(entry => {
        const title = entry.title.toLowerCase();
        const haystack = (title + ' ' + entry.text).toLowerCase();
        if (!terms.every(term => haystack.includes(term))) return null;
        return {entry, score: (title === query ? 80 : title.includes(query) ? 35 : 0) +
          terms.filter(term => title.includes(term)).length * 8 + (entry.branch === branch ? 12 : 0)};
      }).filter(Boolean).sort((a, b) => b.score - a.score || a.entry.title.localeCompare(b.entry.title)).slice(0, 12).map(result => result.entry);
      list.replaceChildren();
      matches.forEach((entry, i) => {
        const link = document.createElement('a');
        link.id = 'search-result-' + i;
        link.role = 'option';
        link.setAttribute('aria-selected', 'false');
        link.href = new URL(entry.url, base).href;
        link.textContent = entry.title;
        const detail = document.createElement('small');
        detail.textContent = (entry.branch || 'Community') + ' · ' + entry.kind;
        link.append(detail);
        list.append(link);
      });
      if (!matches.length) {
        const empty = document.createElement('p');
        empty.className = 'search-status';
        empty.textContent = 'No results. Try a component, field, or endpoint path.';
        list.append(empty);
      }
      live.textContent = matches.length + ' results';
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
      input.removeAttribute('aria-activedescendant');
      active = -1;
    } catch (_) {
      if (ticket !== request) return;
      matches = [];
      live.textContent = 'Search unavailable. Use the sidebar or search directory. For local search, serve docs over HTTP.';
      list.replaceChildren();
      const notice = document.createElement('a');
      notice.href = new URL('search.html', base).href;
      notice.textContent = 'Open the search directory';
      list.append(notice);
      list.hidden = false;
      input.setAttribute('aria-expanded', 'true');
    }
  }
  input.addEventListener('input', () => { ++request; matches = []; close(); clearTimeout(timer); timer = setTimeout(search, 100); });
  input.addEventListener('focus', () => { if (input.value.trim()) search(); });
  input.addEventListener('keydown', event => {
    if (event.key === 'Escape') { ++request; clearTimeout(timer); close(); return; }
    if (event.key === 'Enter') {
      event.preventDefault();
      if (!list.hidden && matches.length) location.href = new URL(matches[Math.max(0, active)].url, base).href;
    }
    if (['ArrowDown', 'ArrowUp'].includes(event.key) && !list.hidden && matches.length) {
      event.preventDefault();
      select(active < 0 ? (event.key === 'ArrowDown' ? 0 : matches.length - 1) :
        (active + (event.key === 'ArrowDown' ? 1 : -1) + matches.length) % matches.length);
    }
  });
  document.addEventListener('keydown', event => {
    if (event.key === '/' && !event.ctrlKey && !event.metaKey && !event.altKey &&
        !event.target.closest('input,textarea,select,[contenteditable=true]')) {
      event.preventDefault(); input.focus();
    }
  });
  document.addEventListener('click', event => { if (!event.target.closest('.search')) { ++request; clearTimeout(timer); close(); } });
  input.addEventListener('blur', () => setTimeout(() => { if (!document.activeElement.closest('.search')) { ++request; clearTimeout(timer); close(); } }, 150));
});
