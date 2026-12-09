'use strict';
// The only network operation is a same-origin fetch of the static search index.
document.documentElement.classList.add('js');
const preferences = {
  get(key) { try { return localStorage.getItem('voyage-wiki-' + key); } catch (_) { return null; } },
  set(key, value) { try { localStorage.setItem('voyage-wiki-' + key, value); } catch (_) { /* storage is optional */ } }
};
if (preferences.get('theme') === 'light') document.documentElement.dataset.theme = 'light';
// The browser chrome follows the reader's theme (the meta tag starts dark, the default).
const syncThemeColor = () => {
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.content = document.documentElement.dataset.theme === 'light' ? '#ffffff' : '#000000';
};
syncThemeColor();

document.addEventListener('DOMContentLoaded', () => {
  const root = document.documentElement;
  // document.baseURI is the page address, except on the 404 page, whose <base> points at the site root.
  const base = new URL(document.body.dataset.root, document.baseURI);
  if (document.querySelector('base')) {
    // With a <base>, "#id" links would lead to the home page; keep them on this page.
    document.querySelectorAll('a[href^="#"]').forEach(a => { a.href = location.pathname + location.search + a.getAttribute('href'); });
  }
  const explicitBranch = document.body.dataset.branch;
  const navigation = document.querySelector('.sidebar > details');
  const narrow = window.matchMedia('(max-width: 980px)');
  navigation.open = true;
  const scrim = document.querySelector('.scrim');
  const navButtons = [...document.querySelectorAll('[aria-controls="site-nav"]')];
  const drawerClose = document.querySelector('.drawer-close');
  // While the drawer is open, everything behind it is inert, so focus and screen readers stay in the drawer.
  const behind = [document.querySelector('.topbar'), document.getElementById('main'), document.querySelector('.dock')].filter(Boolean);
  let opener = null;
  const setNav = open => {
    const wasOpen = root.classList.contains('nav-open');
    root.classList.toggle('nav-open', open);
    scrim.hidden = !open;
    navButtons.forEach(b => b.setAttribute('aria-expanded', String(open)));
    behind.forEach(el => { el.inert = open; });
    if (open) {
      opener = document.activeElement;
      (document.querySelector('.sidebar [aria-current=page]') || drawerClose || document.querySelector('.sidebar a'))?.focus({preventScroll: true});
    } else if (wasOpen && opener && opener.isConnected && narrow.matches) {
      opener.focus({preventScroll: true});
      opener = null;
    }
  };
  navButtons.forEach(b => b.addEventListener('click', () => setNav(!root.classList.contains('nav-open'))));
  drawerClose?.addEventListener('click', () => setNav(false));
  scrim.addEventListener('click', () => setNav(false));
  narrow.addEventListener('change', () => setNav(false));
  document.querySelector('.sidebar [aria-current=page]')?.scrollIntoView({block: 'center'});
  const dockBranch = document.querySelector('.dock-branch');
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (root.classList.contains('nav-open')) setNav(false);
    if (dockBranch?.open) { dockBranch.open = false; dockBranch.querySelector('summary')?.focus(); }
  });
  document.addEventListener('click', event => { if (dockBranch?.open && !event.target.closest('.dock-branch')) dockBranch.open = false; });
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
    const title = branch.charAt(0).toUpperCase() + branch.slice(1);
    document.querySelectorAll('[data-branch-label]').forEach(link => { link.textContent = link.dataset.branchLabel.replace('{Branch}', title).replace('{branch}', branch); });
    document.querySelectorAll('[data-branch-aria]').forEach(node => node.setAttribute('aria-label', 'Branch: ' + branch));
  }
  // Sidebar groups: the group with the current page is open; others follow what the reader opened last.
  const navGroups = [...document.querySelectorAll('.nav-group')];
  let openGroups = null;
  try { openGroups = JSON.parse(preferences.get('nav') || 'null'); } catch (_) { openGroups = null; }
  navGroups.forEach(group => {
    const key = group.dataset.navGroup;
    if (!group.classList.contains('has-current') && Array.isArray(openGroups)) group.open = openGroups.includes(key);
    group.addEventListener('toggle', () => {
      preferences.set('nav', JSON.stringify(navGroups.filter(g => g.open).map(g => g.dataset.navGroup)));
    });
  });
  const currentLink = document.querySelector('.sidebar [aria-current=page]');
  if (currentLink && window.matchMedia('(min-width: 981px)').matches) currentLink.scrollIntoView({block: 'nearest'});
  // Changelog: show only the lines marked for creators.
  const creatorButton = document.querySelector('[data-creator-filter]');
  if (creatorButton) {
    creatorButton.hidden = false;
    const apply = on => {
      document.body.classList.toggle('creators-only', on);
      creatorButton.setAttribute('aria-pressed', String(on));
      creatorButton.textContent = on ? 'Show every change' : 'Show creator changes only';
    };
    apply(preferences.get('creators') === '1');
    creatorButton.addEventListener('click', () => {
      const on = !document.body.classList.contains('creators-only');
      preferences.set('creators', on ? '1' : '0');
      apply(on);
    });
  }
  // Validator messages: filter the sections by code or message text.
  const messageFilter = document.getElementById('message-filter');
  if (messageFilter) {
    const sections = [...document.querySelectorAll('.message[data-search]')];
    const count = document.querySelector('[data-filter-count]');
    const empty = document.querySelector('[data-filter-empty]');
    // A pasted message carries the reader's own ids and names: drop quoted text, the allowed-id list and tokens with digits.
    const normalize = text => text.toLowerCase().split(/allowed ids/)[0].replace(/"[^"]*"/g, ' ').replace(/[^a-z0-9.\- ]+/g, ' ')
      .split(/\s+/).map(w => w.replace(/^[.-]+|[.-]+$/g, '')).filter(w => w.length > 1 && !/\d/.test(w));
    const run = () => {
      const words = normalize(messageFilter.value);
      let shown = 0;
      sections.forEach(section => {
        const hit = words.every(w => section.dataset.search.includes(w));
        section.hidden = !hit;
        if (hit) shown += 1;
      });
      count.textContent = words.length ? shown + ' of ' + sections.length + ' match' : '';
      empty.hidden = shown > 0;
    };
    messageFilter.addEventListener('input', run);
  }
  const theme = document.querySelector('.theme-toggle');
  const themeLabel = () => theme.setAttribute('aria-label', root.dataset.theme === 'light' ? 'Switch to dark theme' : 'Switch to light theme');
  themeLabel();
  theme.addEventListener('click', () => {
    if (root.dataset.theme === 'light') delete root.dataset.theme;
    else root.dataset.theme = 'light';
    preferences.set('theme', root.dataset.theme || 'dark');
    themeLabel();
    syncThemeColor();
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
  // Field rows: the # link goes to the row (as a normal link) and also copies its address.
  document.addEventListener('click', async event => {
    const anchor = event.target.closest('a[data-copy-link]');
    if (!anchor) return;
    try {
      await copy(new URL(anchor.getAttribute('href'), location.href).href);
      announce('Link to this field copied');
    } catch (_) { /* the link itself still updates the address bar */ }
  });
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
      const escapeRe = w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      // A term scores in a title only where a word starts ("quest" matches "Quest status", not "Request").
      const wordStart = term => new RegExp('(^|[^a-z0-9])' + escapeRe(term));
      const queryAtWord = wordStart(query);
      const termRes = terms.map(wordStart);
      const scored = data.map(entry => {
        const title = entry.title.toLowerCase();
        const haystack = (title + ' ' + entry.text).toLowerCase();
        if (!terms.every(term => haystack.includes(term))) return null;
        return {entry, score: (title === query ? 100 : title.startsWith(query) ? 60 : queryAtWord.test(title) ? 40 : 0) +
          termRes.filter(re => re.test(title)).length * 10 + (entry.branch === branch ? 12 : entry.branch ? 0 : 6)};
      }).filter(Boolean).sort((a, b) => b.score - a.score || a.entry.title.localeCompare(b.entry.title));
      // The same page on three branches is one result: keep the best (the reader's branch scores highest) and name the others.
      const seen = new Map();
      for (const result of scored) {
        const key = result.entry.kind + '|' + result.entry.title + '|' + (result.entry.branch ? result.entry.url.replace(/^(prod|beta|alpha)\//, '') : result.entry.url);
        if (seen.has(key)) { if (result.entry.branch) seen.get(key).others.push(result.entry.branch); continue; }
        seen.set(key, {entry: result.entry, others: []});
      }
      matches = [...seen.values()].slice(0, 12).map(item => Object.assign({}, item.entry, {others: item.others}));
      list.replaceChildren();
      matches.forEach((entry, i) => {
        const link = document.createElement('a');
        link.id = 'search-result-' + i;
        link.role = 'option';
        link.setAttribute('aria-selected', 'false');
        link.href = new URL(entry.url, base).href;
        link.textContent = entry.title;
        const detail = document.createElement('small');
        detail.textContent = (entry.branch || 'Community') + ' · ' + entry.kind + (entry.others && entry.others.length ? ' · also on ' + entry.others.join(', ') : '');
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
  const openSearch = () => { root.classList.add('search-open'); setNav(false); window.scrollTo({top: 0}); input.focus(); };
  document.querySelectorAll('[data-focus-search]').forEach(b => b.addEventListener('click', event => { event.preventDefault(); openSearch(); }));
  document.querySelectorAll('.search-toggle, .dock-search').forEach(b => b.addEventListener('click', () => {
    if (root.classList.contains('search-open') && document.activeElement === input) root.classList.remove('search-open');
    else openSearch();
  }));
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

// On this page: mark the section being read, and light a difference marker from its row in the rail (and back).
document.addEventListener('DOMContentLoaded', () => {
  const tocLinks = [...document.querySelectorAll('.rail nav a[href^="#"]')];
  const targets = tocLinks.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter(Boolean);
  if (targets.length && 'IntersectionObserver' in window) {
    const visible = new Set();
    const observer = new IntersectionObserver(entries => {
      entries.forEach(e => e.isIntersecting ? visible.add(e.target) : visible.delete(e.target));
      const first = targets.find(t => visible.has(t));
      if (first) tocLinks.forEach(a => a.classList.toggle('current', a.hash === '#' + first.id));
    }, {rootMargin: '-80px 0px -60% 0px'});
    targets.forEach(t => observer.observe(t));
  }
  function light(n, on) {
    document.querySelectorAll('.rev[data-rev="' + n + '"]').forEach(m => m.classList.toggle('lit', on));
    document.querySelectorAll('[data-rev-row="' + n + '"]').forEach(m => m.classList.toggle('lit', on));
  }
  document.querySelectorAll('[data-rev-row]').forEach(row => {
    const n = row.dataset.revRow;
    ['mouseenter', 'focus'].forEach(e => row.addEventListener(e, () => light(n, true)));
    ['mouseleave', 'blur'].forEach(e => row.addEventListener(e, () => light(n, false)));
    row.addEventListener('click', () => {
      const mark = document.querySelector('.column .rev[data-rev="' + n + '"]');
      const box = mark && mark.closest('details');
      if (box) box.open = true;
    });
  });
  document.querySelectorAll('.column .rev[data-rev]').forEach(mark => {
    const n = mark.dataset.rev;
    const host = mark.closest('summary') || mark;
    host.addEventListener('mouseenter', () => light(n, true));
    host.addEventListener('mouseleave', () => light(n, false));
  });
});

// A link to a post inside a closed month group opens the group first.
function openHashTarget() {
  if (!location.hash) return;
  let target = null;
  try { target = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (_) { return; }
  const box = target && target.closest('details');
  if (box && !box.open) { box.open = true; target.scrollIntoView(); }
}
document.addEventListener('DOMContentLoaded', openHashTarget);
window.addEventListener('hashchange', openHashTarget);

// Changelog search: loads this page's branch changelog files (same origin) on first use and matches every word.
document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('[data-changelog-search]');
  if (!form) return;
  form.hidden = false;
  const input = form.querySelector('input');
  const status = form.querySelector('.changelog-search-status');
  const list = form.querySelector('.changelog-results');
  const sources = JSON.parse(form.dataset.changelogSearch);
  const tag = { prod: 'Prod', beta: 'Beta', alpha: 'Alpha' };
  const anchor = id => 'r-' + String(id).toLowerCase().replace(/[^\w-]+/g, '-').replace(/^-+|-+$/g, '');
  const plain = line => line.replace(/^\s*(?:-#|[-*•]|#{1,6})\s*/, '').replace(/[*_`|]+/g, '').replace(/<a?:(\w+):\d+>/g, ':$1:').trim();
  let posts = null;
  let loading = null;
  const load = () => loading || (loading = Promise.all(sources.map(s => fetch(s.json).then(r => r.json()).then(book => ({ s, book }))))
    .then(books => {
      const byId = new Map();
      books.forEach(({ s, book }) => (book.entries || []).forEach(e => {
        const known = byId.get(e.id);
        if (known) { known.branches.push(s.branch); return; }
        byId.set(e.id, { e, branches: [s.branch], page: s.page, text: (e.title + '\n' + e.body).toLowerCase() });
      }));
      posts = [...byId.values()].sort((a, b) => b.e.posted.localeCompare(a.e.posted));
    }));
  const escapeRe = w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  function highlight(node, text, words) {
    const re = new RegExp('(' + words.map(escapeRe).join('|') + ')', 'gi');
    text.split(re).forEach((part, i) => {
      if (!part) return;
      if (i % 2) { const m = document.createElement('mark'); m.textContent = part; node.append(m); } else node.append(part);
    });
  }
  function render() {
    const words = input.value.toLowerCase().split(/\s+/).filter(w => w.length > 1);
    list.replaceChildren();
    if (!words.length) { status.textContent = ''; return; }
    const hits = posts.filter(p => words.every(w => p.text.includes(w)));
    status.textContent = hits.length ? hits.length + (hits.length === 1 ? ' post matches' : ' posts match') + (hits.length > 40 ? '; showing the newest 40' : '') : 'No post mentions all of those words.';
    hits.slice(0, 40).forEach(p => {
      const li = document.createElement('li');
      const head = document.createElement('a');
      head.href = p.page + '#' + anchor(p.e.id);
      p.branches.forEach(b => { const t = document.createElement('span'); t.className = 'rel-tag rel-' + b; t.textContent = '[' + tag[b] + ']'; head.append(t, ' '); });
      head.append(p.e.title.replace(/^\[(?:prod|production|beta|alpha)\]\s*/i, ''));
      const meta = document.createElement('p');
      meta.className = 'small muted';
      meta.textContent = p.e.posted.slice(0, 10);
      li.append(head, meta);
      const lines = p.e.body.split('\n').map(plain).filter(l => l && words.some(w => l.toLowerCase().includes(w))).slice(0, 3);
      if (lines.length) {
        const ul = document.createElement('ul');
        lines.forEach(l => { const item = document.createElement('li'); highlight(item, l.length > 260 ? l.slice(0, 257) + '…' : l, words); ul.append(item); });
        li.append(ul);
      }
      list.append(li);
    });
  }
  let timer = 0;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      if (posts) { render(); return; }
      status.textContent = 'Loading the patch notes…';
      load().then(render).catch(() => { status.textContent = 'The patch notes could not be loaded. Use your browser’s Find command instead.'; loading = null; });
    }, 140);
  });
  form.addEventListener('submit', e => e.preventDefault());
});

// API page: an operation's contract or a schema's full definition loads from this branch's openapi.json only when its
// disclosure opens, so the page stays light on phones. Without JavaScript the disclosure links to the file.
(() => {
  const boxes = document.querySelectorAll('details[data-openapi]');
  if (!boxes.length) return;
  const specs = {};
  const load = src => specs[src] || (specs[src] = fetch(src).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }));
  boxes.forEach(box => box.addEventListener('toggle', () => {
    if (!box.open || box.dataset.loaded) return;
    box.dataset.loaded = '1';
    const out = box.querySelector('.contract-body');
    out.textContent = 'Loading…';
    load(box.dataset.openapi).then(spec => {
      let value = spec;
      for (const part of JSON.parse(box.dataset.pointer)) value = value == null ? value : value[part];
      const pre = document.createElement('pre');
      pre.className = 'contract';
      pre.tabIndex = 0;
      const code = document.createElement('code');
      code.textContent = JSON.stringify(value, null, 2);
      pre.append(code);
      out.replaceChildren(pre);
    }).catch(() => { out.textContent = 'The contract could not be loaded. Open the OpenAPI file linked above instead.'; delete box.dataset.loaded; });
  }));
})();
