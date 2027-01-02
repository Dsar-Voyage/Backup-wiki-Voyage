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

  const SEVERITY = {error: 0, warning: 1, recommendation: 2, info: 3};
  const PORTRAIT_PREFIX = 'https://images.aidungeon.com/user_content/';
  const OFFICIAL_IMAGE_HOST = /^https:\/\/images\.aidungeon\.com\//;
  const LABEL = {error: 'Error', warning: 'Warning', recommendation: 'Recommendation', info: 'Note'};

  // ---- rule data kept here (build_site.py does not supply it) -----------------------------------------
  // Evidence links for rules that api/checker.json's `rules` map does not list. Each points at the article that
  // holds the rule's evidence; DATA.rules wins when it has the rule.
  const RULE_LINKS = {
    'unknown-types': {url: 'conditions.html', label: 'Trigger conditions'},
    'npc-selector': {url: 'articles/trigger-recipes.html#which-npc-selector-goes-where', label: 'Read: Which NPC selector goes where'},
    'stage-name': {url: 'articles/factions-and-lore.html#relationship-triggers', label: 'Read: Relationship triggers'},
    'empty-text': {url: 'articles/trigger-phases.html#empty-ids', label: 'Read: Empty ids and empty text'},
    'success-level-story': {url: 'articles/trigger-phases.html#the-action-success-level-condition', label: 'Read: The action-success-level condition'},
    'success-level-name': {url: 'articles/skill-checks.html#reacting-to-the-tier-action-success-level', label: 'Read: Reacting to the tier'},
    'success-tier-image': {url: 'articles/skill-checks.html#tier-errors', label: 'Read: Success tier errors'},
    'location-image': {url: 'articles/places.html#changing-a-place-s-image', label: 'Read: Changing a place’s image'},
    'music': {url: 'articles/music-and-audio.html#what-the-validator-checks-on-links', label: 'Read: Music and audio'},
    'publish-limits': {url: 'articles/limits.html#text-fields', label: 'Read: Limits'},
    'trigger-refs': {url: 'articles/v38-entities.html#scripts-and-typed-references', label: 'Read: Working with the v38 entity format'},
    'event-status': {url: 'articles/narrative-events.html#reading-an-event-s-status', label: 'Read: Reading an event’s status'},
    'divide-zero': {url: 'articles/trigger-recipes.html#5-count-steps-across-turns', label: 'Recipe: step counters'},
    'flag-value': {url: 'articles/trigger-phases.html#empty-ids', label: 'Read: Empty ids and empty text'},
    'empty-refs': {url: 'articles/trigger-phases.html#empty-ids', label: 'Read: Empty ids'},
    'regex-pattern': {url: 'articles/trigger-phases.html#patterns-in-conditions', label: 'Read: Patterns in conditions'},
    'effect-cap': {url: 'articles/trigger-scripts.html#effect-cap-per-trigger', label: 'Read: Effect cap per trigger'},
    'every-turn-scripts': {url: 'articles/trigger-recipes.html#8-keep-every-turn-scripts-few', label: 'Recipe: keep every-turn scripts few'},
    'script-decides': {url: 'articles/trigger-recipes.html#2-let-the-script-decide-and-push-the-effects', label: 'Recipe: let the script decide, and push the effects'},
    'delete-storage': {url: 'articles/trigger-recipes.html#7-a-one-shot-that-retries-until-it-is-done', label: 'Recipe: a one-shot that retries until it is done'},
    'game-tick-zero': {url: 'articles/time-and-clock.html#pitfalls', label: 'Read: Time and the clock, pitfalls'},
    'trigger-names': {url: 'articles/trigger-scripts.html#trigger-names-and-fire-counts', label: 'Read: Trigger names and fire counts'},
    'budget-near': {url: 'articles/script-kills.html#what-lowered-the-kill-rate', label: 'Read: What lowered the kill rate'},
    'night-image': {url: 'articles/time-and-clock.html#example-triggers', label: 'Read: Time and the clock, example triggers'},
    'location-image-short': {url: 'articles/region-maps.html#location-and-area-art-in-play', label: 'Read: Location and area art in play'},
    'default-start': {url: 'articles/story-starts.html#the-default-start', label: 'Read: The default start'},
    'start-locations': {url: 'articles/story-starts.html#opening-variety', label: 'Read: Opening variety'},
    'end-instructions': {url: 'articles/endings-and-death.html#the-ending-effects', label: 'Read: The ending effects'},
    'feathering': {url: 'articles/region-maps.html#making-regions-join-up', label: 'Read: Making regions join up'},
    'event-stopped': {url: 'articles/narrative-events.html#what-we-saw-in-play', label: 'Read: Narrative events in play'},
    'script-names': {url: 'articles/v38-entities.html#scripts-and-typed-references', label: 'Read: Scripts and typed references'},
    'trait-total': {url: 'articles/limits.html#measure-your-trait-total', label: 'Read: Measure your trait total'},
  };

  // Condition and effect types the validator rejected when each was sent alone to POST /validate (draft) on prod,
  // beta and alpha, 2026-12-08: the rows with "accepted": false in sources/<branch>/examples/conditions.json and
  // effects.json (the same on all three branches). Only types known to fail are listed, so a new type is never flagged.
  const REJECTED = {
    condition: new Set(['arc-status', 'in-combat', 'location-hidden', 'npc-known', 'npc-level', 'npc-placement', 'npc-portrait', 'npc-tier',
      'objective-status', 'party-size', 'player-abilities', 'player-ability', 'player-attribute', 'player-experience', 'player-gender',
      'player-health', 'player-health-percent', 'player-skill', 'random', 'season', 'weather']),
    effect: new Set(['area-hidden', 'combat-start', 'game-over', 'item-tier', 'narrative-event-complete', 'narrative-event-stop', 'npc-area',
      'npc-health-percent', 'npc-in-combat', 'npc-level', 'npc-location', 'npc-relationship-stage', 'npc-tier', 'player-ability', 'player-item',
      'player-xp', 'quest-abandon', 'quest-expire', 'quest-fail', 'quest-reject', 'realm-hidden', 'region-hidden', 'story-text']),
  };
  // Fields of typed conditions and effects that hold a record id (shapes from the same probes). On v38 these take ids,
  // not names: npc-region, npc-realm and npc-type matched ids and never names in live play (Trigger phases, Dec 2026);
  // a name drew invalid-reference in the probes (Places; Factions, NPC types, lore and relationships).
  const ID_FIELDS = ['npc', 'item', 'entity', 'location', 'area', 'region', 'questId', 'eventId', 'objectiveId', 'skill'];
  // Also hold a key or id, but a value the world does not list can still be fine there; only an empty one is reported.
  const KEY_FIELDS = ['resource', 'attribute', 'key', 'trackId'];
  const ID_VALUE_TYPES = new Set(['npc-location', 'npc-area', 'npc-realm', 'npc-region', 'npc-type', 'party-location', 'party-area', 'party-realm',
    'party-region', 'story-start', 'player-traits', 'quests-completed', 'quest-accept', 'quest-init', 'quest-plan', 'player-abilities']);
  // NPC group selectors (POST /validate, prod and alpha, 2026-12-31). A selector on the wrong side is an error, and
  // npc-portrait takes none of them. A made-up selector is read as an id and only warns.
  const CONDITION_SELECTORS = new Set(['anySceneNPC', 'anyPartyNPC']);
  const EFFECT_SELECTORS = new Set(['allSceneNPCs', 'allPartyNPCs', 'satisfyingNPCs']);
  const NPC_SELECTORS = new Set([...CONDITION_SELECTORS, ...EFFECT_SELECTORS]);
  // Narrative event statuses (Narrative events: the validator accepts any value, and a misspelled one never matches).
  const EVENT_STATUSES = ['inactive', 'active', 'stopped', 'completed'];
  // Music cues the validator allows (Music and audio, probes 2026-12-08).
  const MUSIC_CUES = new Set(['character-creation', 'combat', 'travel', 'near-death', 'dying', 'dead', 'recovery']);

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

  // Script helpers live in scriptlint.js (shared with the script checker and the trigger builder).
  const {codeOnly, strayReturns} = window.VoyageScriptLint;

  // String literals in script source (quotes stripped). Reads the code; never runs it.
  function literals(source) {
    const out = [];
    const re = /(["'])((?:\\.|(?!\1)[^\\\n])*)\1/g;
    let m;
    while ((m = re.exec(source))) out.push(m[2]);
    return out;
  }
  const shorten = text => text.length > 70 ? text.slice(0, 70) + '…' : text;
  const listOf = (list, n) => list.slice(0, n || 3).join(', ') + (list.length > (n || 3) ? ' and ' + (list.length - (n || 3)) + ' more' : '');

  // Typed conditions and effects, settings, and recommendations. Each rule names its evidence in RULE_LINKS.
  function checkTyped({state, entities, ids, byComponent, branchKey, label, nameOf, add, reads}) {
    const comp = (id, name) => ((entities[id] || {}).components || {})[name];
    const scriptOf = t => Object.entries(t).filter(([k, v]) => /script/i.test(k) && typeof v === 'string' && v.trim()).map(([, v]) => v).join('\n');

    // Every list of typed conditions and effects: triggers, quest triggers, and onCompleteEffects of quests and events.
    const lists = [];
    for (const id of ids) {
      for (const kind of ['TriggerDefinition', 'QuestTrigger']) {
        const t = comp(id, kind);
        if (!isObject(t)) continue;
        lists.push({owner: id, kind, t, conditions: Array.isArray(t.conditions) ? t.conditions.filter(isObject) : [],
          effects: Array.isArray(t.effects) ? t.effects.filter(isObject) : [], script: scriptOf(t)});
      }
      for (const kind of ['Quest', 'NarrativeEvent']) {
        const t = comp(id, kind);
        if (isObject(t) && Array.isArray(t.onCompleteEffects)) lists.push({owner: id, kind, t, conditions: [], effects: t.onCompleteEffects.filter(isObject), script: ''});
      }
    }
    const allScripts = lists.map(l => l.script).filter(Boolean).join('\n');
    const where = l => label(l.owner) + (l.kind === 'Quest' || l.kind === 'NarrativeEvent' ? ' (' + code('onCompleteEffects') + ')' : '');

    // ---- errors the validator gives ----
    const unknown = [];
    const selectors = [];
    const misplaced = [];
    const mixed = [];
    for (const l of lists) {
      for (const c of l.conditions) if (REJECTED.condition.has(c.type)) unknown.push(where(l) + ': condition ' + code(c.type));
      for (const e of l.effects) if (REJECTED.effect.has(e.type)) unknown.push(where(l) + ': effect ' + code(e.type));
      for (const c of l.conditions) if (EFFECT_SELECTORS.has(c.npc)) misplaced.push(where(l) + ': condition ' + code(c.type) + ' on ' + code(c.npc));
      for (const e of l.effects) if (CONDITION_SELECTORS.has(e.npc) || (e.type === 'npc-portrait' && EFFECT_SELECTORS.has(e.npc))) misplaced.push(where(l) + ': effect ' + code(e.type) + ' on ' + code(e.npc));
      if (l.effects.some(e => e.npc === 'satisfyingNPCs' && e.type !== 'npc-portrait') && !l.conditions.some(c => c.npc === 'anySceneNPC' || c.npc === 'anyPartyNPC')) selectors.push(where(l));
      const types = new Set(l.conditions.map(c => c.type));
      if (types.has('action-success-level') && (types.has('story') || types.has('story-text'))) mixed.push(where(l));
    }
    if (unknown.length) add('error', 'unknown-types', plural(unknown.length, 'condition or effect', 'conditions or effects') + ' of a type the validator rejects',
      'Sent alone to the validator on prod, beta and alpha, these types failed: they do not exist. Season and weather have no condition, no effect fails or abandons a quest, and no effect stops an event. See also <a href="' + escapeHtml(root + 'effects.html') + '">Trigger effects</a>.',
      unknown, 'Use a listed type. Track season or weather with ' + code('write-string') + ' and ' + code('read-string') + '; read party health with ' + code('player-resource') + ' on the health resource.');
    if (selectors.length) add('error', 'npc-selector', plural(selectors.length, 'trigger') + ' targeting ' + code('satisfyingNPCs') + ' with nothing to select them',
      'The validator refuses an effect on ' + code('satisfyingNPCs') + ' unless a condition selects NPCs with ' + code('anySceneNPC') + ' or ' + code('anyPartyNPC') + ' (' + code('game-state.invariant.trigger-npc-selector') + ').',
      selectors, 'Add a condition such as ' + code('{"type": "npc-in-scene", "npc": "anySceneNPC", …}') + ', or name the NPC by id.');
    if (misplaced.length) add('error', 'npc-selector', plural(misplaced.length, 'NPC selector') + ' in a place the validator refuses',
      'Conditions take ' + code('anySceneNPC') + ' or ' + code('anyPartyNPC') + '. Effects take ' + code('allSceneNPCs') + ', ' + code('allPartyNPCs') + ' or ' + code('satisfyingNPCs') + ', except ' + code('npc-portrait') + ', which takes one NPC id only (' + code('game-state.invariant.trigger-npc-selector') + ').',
      misplaced, 'Swap in a selector from the right group, or name the NPC by id.');
    if (mixed.length) add('error', 'success-level-story', plural(mixed.length, 'trigger') + ' combining ' + code('action-success-level') + ' with a story check',
      'A trigger cannot combine ' + code('action-success-level') + ' with a ' + code('story') + ' or ' + code('story-text') + ' condition; the validator rejects it on every branch (' + code('game-state.invariant.trigger-action-success-level-story') + ').',
      mixed, 'Put the story check on a separate trigger.');

    // location-image links and areas (Places: an empty or off-site value and an area outside the location failed).
    const badImages = [];
    const shortImages = [];
    for (const l of lists) for (const e of l.effects) {
      if (e.type !== 'location-image') continue;
      const v = e.value;
      if (typeof v !== 'string' || !(OFFICIAL_IMAGE_HOST.test(v) || v.startsWith('uploads/'))) {
        badImages.push(where(l) + ': ' + (typeof v === 'string' && v ? code(shorten(v)) : 'no link'));
      } else if (v.startsWith('uploads/')) shortImages.push(where(l) + ': ' + code(shorten(v)));
      const loc = comp(e.location, 'Location');
      // v38 lists areas on the location; v39 names the location on the area. An empty area fails too (probed 2027-01-02).
      if (typeof e.area === 'string' && isObject(loc)) {
        const ar = comp(e.area, 'Area');
        const inside = isObject(loc.areas) ? e.area in loc.areas : (isObject(ar) && (typeof ar.parentLocation !== 'string' || ar.parentLocation === e.location));
        if (!inside) badImages.push(where(l) + ': ' + (e.area ? 'area ' + code(e.area) : 'an empty area') + ' is not in ' + label(e.location));
      }
    }
    if (badImages.length) add('error', 'location-image', plural(badImages.length, 'place image change', 'place image changes') + ' the validator rejects',
      'A ' + code('location-image') + ' effect needs an official Latitude image link, and its ' + code('area') + ' must be one of that location’s areas; leave ' + code('area') + ' out for the whole place. An empty or off-site link failed with ' + code('trigger-location-image-url') + ', an area elsewhere with ' + code('trigger-location-image-area') + '.',
      badImages, 'Upload the image for this world and use the full ' + code(PORTRAIT_PREFIX + '…') + ' link; pick the id of an area inside that location.');
    if (shortImages.length) add('recommendation', 'location-image-short', plural(shortImages.length, 'place image change') + ' with a short link',
      'A short ' + code('uploads/…') + ' link works in a ' + code('location-image') + ' effect: in a December 2026 prod test the game stored it as the full link and showed it. ' + code('npc-portrait') + ' rejects the short form, so full links are the safer habit.',
      shortImages, 'Use the full link that starts with ' + code(PORTRAIT_PREFIX) + '.');

    // Success tiers: imageUrl on another host is an error (Skill checks, tier errors).
    const levels = isObject(state.successLevelSettings) && Array.isArray(state.successLevelSettings.tiers) ? state.successLevelSettings.tiers.filter(isObject) : null;
    if (levels) {
      const foreign = levels.filter(t => typeof t.imageUrl === 'string' && /^https?:\/\//.test(t.imageUrl) && !OFFICIAL_IMAGE_HOST.test(t.imageUrl))
        .map(t => code(String(t.name || t.id)) + ': ' + code(shorten(t.imageUrl)));
      if (foreign.length) add('error', 'success-tier-image', plural(foreign.length, 'success tier') + ' with an image on another host',
        'A success tier’s ' + code('imageUrl') + ' may be empty, but a link on another host fails validation: “Use an official Latitude image-hosting HTTPS URL.”', foreign,
        'Upload the image to Voyage, or leave ' + code('imageUrl') + ' as ' + code('""') + '.');
      // action-success-level matches a tier by NAME, ignoring case; an id or unknown name only warns and never fires.
      const names = new Set(levels.map(t => String(t.name || '').toLowerCase()));
      const tierIds = new Map(levels.map(t => [String(t.id || ''), t.name]));
      const inactive = [];
      for (const l of lists) for (const c of l.conditions) {
        if (c.type !== 'action-success-level') continue;
        if (typeof c.value === 'string' && names.has(c.value.toLowerCase())) continue;
        inactive.push(where(l) + ': ' + (typeof c.value === 'string' ? code(c.value) + (tierIds.has(c.value) ? ' is the id of ' + code(String(tierIds.get(c.value))) : ' matches no tier name') : 'no value'));
      }
      if (inactive.length) add('warning', 'success-level-name', plural(inactive.length, code('action-success-level') + ' condition') + ' that can never match',
        'The condition matches a success tier by its name, ignoring case. An id, an old name or no value only draws the warning ' + code('inactive-success-level-condition') + ', and the condition never fires.',
        inactive, 'Use the tier’s name, such as ' + code('"great success"') + ', and update triggers when you rename a tier.');
    }

    // Music (Music and audio: validator codes gameplay-music.*).
    const music = state.gameplayMusicSettings;
    if (isObject(music) && isObject(music.tracks)) {
      const problems = [];
      const tracks = music.tracks;
      if (typeof music.characterCreationTrackId === 'string' && !(music.characterCreationTrackId in tracks)) {
        problems.push(code('characterCreationTrackId') + ' ' + code(music.characterCreationTrackId) + ' is not a family in ' + code('tracks') + ' (' + code('gameplay-music.character-creation-track-missing') + ')');
      }
      for (const [family, f] of Object.entries(tracks)) {
        if (!isObject(f)) continue;
        if (!Array.isArray(f.variants) || !f.variants.length) problems.push(code(family) + ': no variants (' + code('gameplay-music.empty-variants') + ')');
        (Array.isArray(f.variants) ? f.variants : []).forEach((v, i) => {
          if (!isObject(v)) return;
          const urls = ['url', 'narrationUrl', 'gameplayUrl'].filter(k => typeof v[k] === 'string' && v[k]);
          if (!urls.length) problems.push(code(family) + ' variant ' + (i + 1) + ': no link (' + code('gameplay-music.variant-without-url') + ')');
          for (const k of urls) if (!/^https:\/\//.test(v[k])) problems.push(code(family) + ' variant ' + (i + 1) + ' ' + code(k) + ': ' + code(shorten(v[k])) + ' is not an HTTPS link (' + code('gameplay-music.non-https-url') + ')');
        });
        const cues = Array.isArray(f.cues) ? f.cues.filter(c => !MUSIC_CUES.has(c)) : [];
        if (cues.length) problems.push(code(family) + ': unknown cue ' + cues.map(c => code(String(c))).join(', '));
      }
      for (const l of lists) for (const e of l.effects) {
        if (e.type === 'music-track-set' && typeof e.trackId === 'string' && e.trackId && !(e.trackId in tracks)) problems.push(where(l) + ': ' + code('music-track-set') + ' names ' + code(e.trackId) + ', which is not a family (' + code('gameplay-music.trigger-track-missing') + ')');
      }
      if (problems.length) add('error', 'music', plural(problems.length, 'music problem') + ' the validator rejects',
        'The validator checks the music catalog: every family needs a variant, every variant an HTTPS link, cues come from a fixed list, and every track a trigger or character creation names must be a family in ' + code('tracks') + '.',
        problems, 'Fix each item. Replacing the stock catalog removes the stock families, so a trigger that sets ' + code('"Fighting"') + ' then needs a family of that name.');
    }

    // Limits checked only at publish (Limits: our validator runs, 2026-12-08). A draft accepts more, so a world can
    // save and play-test fine and then fail to publish.
    const over = [];
    const measure = (what, length, limit) => { if (length > limit) over.push(what + ': ' + length.toLocaleString('en-US') + ' of ' + limit.toLocaleString('en-US')); };
    const textLen = v => typeof v === 'string' ? v.length : 0;
    // A location-image link is counted without the image host, and an upload link in its short form (probed 2027-01-02:
    // 539 characters passed and 540 failed for a plain link, 510 and 511 for a short one). npc-portrait counts the full link.
    const countedLink = v => v.replace(/^https:\/\/images\.aidungeon\.com\//, '').replace(/^user_content\/([^/]+)\/images\/uploads\//, 'uploads/$1/');
    for (const l of lists) {
      for (const e of l.effects) {
        if (e.type === 'location-image' && typeof e.value === 'string') measure(where(l) + ' ' + code('location-image') + ' link (as Voyage counts it)', JSON.stringify(countedLink(e.value)).length, 512);
        if (e.type === 'story') measure(where(l) + ' ' + code('story') + ' instruction', textLen(e.instruction), 1000);
        // A write-array list counts as one JSON value (probed 2026-12-31, prod and alpha, publish).
        // Every text value is held to 100, except image links (512, see the portrait-url and location-image rules).
        if (e.type !== 'npc-portrait' && e.type !== 'location-image' && (typeof e.value === 'string' || Array.isArray(e.value))) measure(where(l) + ' ' + code(e.type) + ' value (as JSON, quotes included)', JSON.stringify(e.value).length, 100);
      }
      // Probed 2026-12-30 on prod and alpha, publish: 98 passed and 99 failed on every condition type with a text value.
      for (const c of l.conditions) {
        if (c.type === 'story' || c.type === 'action') measure(where(l) + ' ' + code(c.type) + ' query', textLen(c.query), 1000);
        if (typeof c.value === 'string') measure(where(l) + ' ' + code(c.type) + ' value (as JSON, quotes included)', JSON.stringify(c.value).length, 100);
      }
    }
    const fieldLimits = [
      ['Location', ['basicInfo', 'hiddenInfo'], 4000], ['Region', ['basicInfo'], 4000], ['Faction', ['basicInfo'], 4000], ['Area', ['description'], 4000],
      ['WorldLore', ['text'], 4000], ['Ability', ['description'], 2000], ['NPCType', ['description'], 8000], ['ItemDefinition', ['name'], 120],
      ['ItemDefinition', ['description'], 4000], ['GameMode', ['name'], 120], ['GameMode', ['description'], 500], ['GameMode', ['instructions', 'npcIntentInstructions'], 5000],
      ['GameMode', ['askTheNarratorPrompt'], 1000]];
    for (const [name, fields, limit] of fieldLimits) {
      for (const id of byComponent[name] || []) {
        const r = comp(id, name);
        // v39 since 2.67 (and alpha's NPCType): the name and text sit in Name / Description; the limits stayed the same
        // (POST /validate, 2026-12-15: lore Description.text 4,001 and NPC type Description.text 8,001 fail at publish)
        const moved = f => f === 'name' ? ['Name', 'name'] : (f === 'text' || f === 'description' ? ['Description', 'text'] : null);
        if (isObject(r)) for (const f of fields) {
          const m = moved(f);
          if (r[f] === undefined && m && isObject(comp(id, m[0]))) measure(label(id) + ' ' + code(m.join('.')), textLen(comp(id, m[0])[m[1]]), limit);
          else measure(label(id) + ' ' + code(f), textLen(r[f]), limit);
        }
      }
    }
    for (const [name, limit] of [['StoryStart', 8000], ['NPC', 8000]]) {
      for (const id of byComponent[name] || []) if (isObject(comp(id, name))) measure(label(id) + ' whole ' + code(name) + ' record (as JSON)', JSON.stringify(comp(id, name)).length, limit);
    }
    measure(code('narratorStyle'), textLen(state.narratorStyle), 2000);
    if (isObject(state.storySettings)) for (const f of ['worldBackground', 'questGenerationGuidance']) measure(code('storySettings.' + f), textLen(state.storySettings[f]), 5000);
    if (over.length) add('warning', 'publish-limits', plural(over.length, 'text') + ' over a limit Voyage checks only at publish',
      'These pass draft validation and fail at publish. Most text limits allow 1.5 times as much in a draft, so a world can save and play-test fine and then refuse to publish. Record totals count the record as JSON, so this check is close but not exact.',
      over, 'Shorten each one to the limit shown, then validate with ' + code('{"stage": "publish"}') + '.');

    // ---- ids where v38 expects ids ----
    const byName = new Map();
    for (const id of ids) {
      const n = nameOf(id);
      if (n === id) continue;
      const key = n.trim().toLowerCase();
      if (!byName.has(key)) byName.set(key, []);
      byName.get(key).push(id);
    }
    const named = [];
    const missing = [];
    const emptyRefs = [];
    const checkRef = (l, what, value) => {
      if (value === '') { emptyRefs.push(where(l) + ': ' + code(what)); return; }
      if (typeof value !== 'string' || !value || ids.has(value) || NPC_SELECTORS.has(value)) return;
      const match = byName.get(value.trim().toLowerCase());
      if (match) named.push(where(l) + ' ' + code(what) + ': ' + code(shorten(value)) + ' is the name of ' + match.slice(0, 2).map(label).join(', '));
      else missing.push(where(l) + ' ' + code(what) + ': ' + code(shorten(value)));
    };
    for (const l of lists) {
      for (const [kind, items] of [['condition', l.conditions], ['effect', l.effects]]) {
        for (const x of items) {
          if (typeof x.type !== 'string' || REJECTED[kind].has(x.type)) continue;
          for (const f of KEY_FIELDS) if (x[f] === '') checkRef(l, x.type + '.' + f, '');
          for (const f of ID_FIELDS) {
            if (!(f in x) || (f === 'location' && x.type === 'npc-placement' && x.operation !== 'moveTo')) continue;
            if (f === 'area' && x.type === 'location-image') continue;  // the location-image rule reports it as an error
            checkRef(l, x.type + '.' + f, x[f]);
          }
          if (ID_VALUE_TYPES.has(x.type)) {
            const list = x.type === 'player-traits' || x.type === 'quests-completed';
            const op = x.operator;
            const exact = kind === 'effect' || (list ? (op === 'contains' || op === 'notContains') : (op === 'equals' || op === 'notEquals'));
            if (exact) (Array.isArray(x.value) ? x.value : [x.value]).forEach(v => checkRef(l, x.type + '.value', v));
          }
        }
      }
    }
    if (named.length) add('warning', 'trigger-refs', plural(named.length, 'trigger reference') + ' using a record’s name where an id belongs',
      'On v38, typed conditions and effects name records by id. In live play, ' + code('npc-region') + ', ' + code('npc-realm') + ' and ' + code('npc-type') + ' matched ids and never names, and the validator only warns (' + code('invalid-reference') + '), so the condition never matches or the effect does nothing.',
      named, 'Replace each name with the record’s id. Studio shows a copyable id next to each record’s title.');
    if (missing.length) add('warning', 'trigger-refs', plural(missing.length, 'trigger reference') + ' to an id that is not in the world',
      'These point at no record in the entities table. The validator mostly only warns (' + code('invalid-reference') + '), and some fields it does not check at all, so the world saves and the condition or effect silently does nothing.',
      missing, 'Fix the id, or add the missing record.');

    // Empty ids (probed 2026-12-30 on prod and alpha: no message for any condition, and an error only for an npc-placement destination).
    if (emptyRefs.length) add('warning', 'empty-refs', plural(emptyRefs.length, 'trigger reference') + ' left empty',
      'The validator reports an unknown id but not an empty one: the draft and publish stages both passed with no message. What the game does with an empty id is untested.',
      emptyRefs, 'Fill in the id, or delete the condition or effect.');

    // Narrative event status values (any string validates; a misspelled one never matches).
    const badStatus = [];
    for (const l of lists) for (const c of l.conditions) {
      if (c.type === 'narrative-event-status' && (c.operator === 'equals' || c.operator === 'notEquals') && typeof c.value === 'string' && !EVENT_STATUSES.includes(c.value.toLowerCase())) {
        badStatus.push(where(l) + ': ' + code(c.value));
      }
    }
    if (badStatus.length) add('warning', 'event-status', plural(badStatus.length, code('narrative-event-status') + ' condition') + ' with an unknown status',
      'The validator accepts any status value; “finished” validated on every branch and never matches.', badStatus,
      'Use one of ' + EVENT_STATUSES.map(s => code(s)).join(', ') + '.');

    // Relationship stage names (probed 2026-12-31, prod and alpha: a name the world does not list, or one in another case,
    // draws invalid-reference with every operator except regex; an empty value draws nothing).
    const stageNames = Array.isArray(state.relationshipStages) ? state.relationshipStages.filter(isObject).map(s => s.name) : [];
    const badStage = [];
    if (stageNames.length) for (const l of lists) for (const c of l.conditions) {
      if (c.type === 'npc-relationship-stage' && c.operator !== 'regex' && typeof c.value === 'string' && !stageNames.includes(c.value)) badStage.push(where(l) + ': ' + (c.value ? code(shorten(c.value)) : 'an empty name'));
    }
    if (badStage.length) add('warning', 'stage-name', plural(badStage.length, code('npc-relationship-stage') + ' condition') + ' naming a stage the world does not have',
      'The value must be a full stage name in the same case. The validator only warns about an unknown name (' + code('invalid-reference') + ') and says nothing about an empty one.', badStage,
      'Use one of this world’s stages: ' + stageNames.map(s => code(String(s))).join(', ') + '. To match part of a name, use ' + code('regex') + '.');

    // Blank questions, notes and Next Steps (probed 2026-12-31 and 2027-01-01, prod and alpha: empty and space-only text passed draft and publish).
    const blankText = [];
    const blank = v => typeof v === 'string' && !v.trim();
    for (const l of lists) {
      for (const c of l.conditions) if ((c.type === 'story' || c.type === 'action') && blank(c.query)) blankText.push(where(l) + ': ' + code(c.type) + ' condition, ' + code('query'));
      for (const e of l.effects) if (e.type === 'story' && blank(e.instruction)) blankText.push(where(l) + ': ' + code('story') + ' effect, ' + code('instruction'));
        else if ((e.type === 'quest-next-step-set' || e.type === 'party-next-step-set') && blank(e.text)) blankText.push(where(l) + ': ' + code(e.type) + ' effect, ' + code('text'));
    }
    if (blankText.length) add('warning', 'empty-text', plural(blankText.length, 'trigger text', 'trigger texts') + ' left blank',
      'A blank ' + code('query') + ' gives the AI nothing to judge, and a blank ' + code('instruction') + ' gives the narrator nothing to follow. A blank Next Step ' + code('text') + ' names no step. The validator passes them all at draft and publish with no message.',
      blankText, 'Write the text, or delete the condition or effect. To remove a Next Step, use ' + code('quest-next-step-clear') + ' or ' + code('party-next-step-clear') + '.');

    // A flag set to nothing (probed 2026-12-31, prod and alpha: passed draft and publish with no message).
    // set without a value (probed 2026-12-31 and 2027-01-02, prod and alpha: no message at draft or publish).
    const FLAG_EFFECTS = {'write-boolean': 'key', 'known-entity': 'entity', 'location-hidden': 'location'};
    const flagless = [];
    for (const l of lists) for (const e of l.effects) if (Object.prototype.hasOwnProperty.call(FLAG_EFFECTS, e.type) && e.operator === 'set' && e.value === undefined) flagless.push(where(l) + ': ' + code(e.type) + ' ' + code(String(e[FLAG_EFFECTS[e.type]])));
    if (flagless.length) add('warning', 'flag-value', plural(flagless.length, 'on/off effect') + ' with ' + code('set') + ' and no value',
      'The validator passes it at draft and publish with no message, and nothing says whether it turns on or off.', flagless, 'Add ' + code('"value": true') + ' or ' + code('"value": false') + ', or use ' + code('toggle') + '.');

    // A counter divided by 0 (round 6 live test, prod v38: the key became null and its readers stopped matching; the validator passes it).
    const zeroed = [];
    for (const l of lists) for (const e of l.effects) if (e.type === 'write-number' && e.operator === 'divide' && e.value === 0) zeroed.push(where(l) + ': ' + code(String(e.key)));
    if (zeroed.length) add('warning', 'divide-zero', plural(zeroed.length, code('write-number') + ' effect') + ' that ' + (zeroed.length === 1 ? 'divides' : 'divide') + ' by 0',
      'The validator passes it with no message. In a live test it left the stored value empty, and the conditions that read the key stopped matching.', zeroed, 'Use ' + code('set') + ' with the number you want.');

    // Patterns that do not compile (probed 2026-12-30: the validator accepts them on all 17 condition types that take regex).
    const badPatterns = [];
    for (const l of lists) for (const c of l.conditions) {
      if (c.operator !== 'regex' || typeof c.value !== 'string') continue;
      try { new RegExp(c.value); } catch (err) { badPatterns.push(where(l) + ': ' + code(c.type) + ' ' + code(shorten(c.value))); }
    }
    if (badPatterns.length) add('warning', 'regex-pattern', plural(badPatterns.length, 'condition') + ' with a pattern that does not compile',
      'This browser could not read the ' + code('regex') + ' value as a JavaScript pattern. The validator does not check patterns: an unclosed ' + code('([') + ' passed draft and publish with no message. What the game does with one is untested.',
      badPatterns, 'Close every bracket, escape literal ones with a backslash, and leave out inline flags such as ' + code('(?i)') + '.');

    // ---- recommendations ----
    const triggerLists = lists.filter(l => l.kind === 'TriggerDefinition' || l.kind === 'QuestTrigger');

    // Effect cap: 10 effects a turn, counting effects the script pushes; put the story note first.
    const nearCap = [];
    for (const l of triggerLists) {
      const typed = l.effects.length;
      if (typed > 10) continue;  // already a warning
      const pushes = l.script ? (codeOnly(l.script).match(/\beffects\s*\.\s*push\s*\(/g) || []).length : 0;
      const storyAt = l.effects.findIndex(e => e.type === 'story');
      if (typed + pushes > 10) nearCap.push(where(l) + ': ' + typed + ' typed ' + (typed === 1 ? 'effect' : 'effects') + ' and ' + plural(pushes, code('effects.push') + ' call'));
      else if (typed + pushes === 10 && storyAt > 0) nearCap.push(where(l) + ': at the cap, with the story note as effect ' + (storyAt + 1));
    }
    if (nearCap.length) add('recommendation', 'effect-cap', plural(nearCap.length, 'trigger') + ' at or past the 10-effect cap once script effects count',
      'One trigger applies at most 10 effects in a turn, including effects its script pushes; the rest are dropped or slip to a later tick. This counts ' + code('effects.push') + ' calls in the code, so a push inside a loop can add more.',
      nearCap, 'Put the most important effect, usually the story note, first, and hand the rest to follower triggers through ' + code('storage') + '.');

    // Every-turn scripts: about 150 a turn came with script kills; that world now aims for about 20.
    const everyTurn = triggerLists.filter(l => l.kind === 'TriggerDefinition' && l.script && l.t.recurring === true && !l.conditions.length);
    if (everyTurn.length > 20) add('recommendation', 'every-turn-scripts', plural(everyTurn.length, 'recurring script trigger') + ' with no typed condition',
      'A recurring trigger with no condition runs its script every turn, and all scripts in a phase share one budget (about 500 ms); scripts past it are skipped. One large world had script kills at about 150 scripts a turn and now aims for about 20.',
      everyTurn.map(where), 'Give each a typed gate (a ' + code('read-boolean') + ' flag, a place or a time), or fold them into a few dispatcher scripts with typed gates.');

    // A script that pushes effects while typed effects are also listed: a skipped script still applies the typed ones.
    const halfWork = triggerLists.filter(l => l.script && l.effects.length && /\beffects\s*\.\s*push\s*\(/.test(codeOnly(l.script)));
    if (halfWork.length) add('recommendation', 'script-decides', plural(halfWork.length, 'trigger') + ' with typed effects and a script that pushes more',
      'When a script is skipped (the phase ran out of time) or throws, the trigger’s typed effects still apply and a one-time trigger can be used up. If the script decides whether this should happen, a skipped script leaves half the work done.',
      halfWork.map(where), 'If the script decides, push every effect from the script and leave the typed ' + code('effects') + ' list empty.');

    // delete storage[key] did not stick in testing; set "" instead.
    const deletes = triggerLists.filter(l => l.script && /\bdelete\s+storage\b/.test(codeOnly(l.script))).map(where);
    if (deletes.length) add('recommendation', 'delete-storage', plural(deletes.length, 'script') + ' deleting a storage key',
      'Deleting a key with ' + code('delete storage[key]') + ' did not stick in testing.', deletes, 'Set the value to ' + code('""') + ' instead.');

    // game-tick = 0 once failed to fire in a fresh game.
    const tickZero = [];
    for (const l of triggerLists) for (const c of l.conditions) {
      if (c.type === 'game-tick' && ((c.operator === 'equals' && c.value === 0) || (c.operator === 'lessThan' && c.value === 1) || (c.operator === 'lessThanOrEqual' && c.value === 0))) tickZero.push(where(l));
    }
    if (tickZero.length) add('recommendation', 'game-tick-zero', plural(tickZero.length, 'trigger') + ' gated on game tick 0',
      'The opening is tick 0, and a trigger gated on ' + code('game-tick') + ' = 0 once failed to fire in a fresh game. Heavy loaders on the opening turn were also killed.',
      tickZero, 'Gate start triggers on ' + code('story-start') + ' or on ' + code('game-tick') + ' ' + code('greaterThanOrEqual') + ' 1 with a done flag, and check each start’s first turn in a new game.');

    // Trigger names constructor, toString, __proto__: fixed on alpha only (Alpha, November 13).
    if (branchKey !== 'alpha') {
      const badNames = triggerLists.filter(l => ['constructor', 'toString', '__proto__'].includes(l.t.name || (comp(l.owner, 'Name') || {}).name)).map(where);
      if (badNames.length) add('recommendation', 'trigger-names', plural(badNames.length, 'trigger') + ' with a reserved name',
        'Triggers named ' + code('constructor') + ', ' + code('toString') + ' or ' + code('__proto__') + ' failed to fire correctly or affected the wrong players. Alpha fixed it on November 13; the prod and beta notes do not list the fix yet.',
        badNames, 'Rename the trigger.');
    }

    // Night images: no reset effect, so a night image stays until another trigger sets the day image; a time-only
    // trigger changes the place wherever the party is (Time and the clock, live play Dec 9, 2026).
    const imageSetters = new Map();
    for (const l of lists) for (const e of l.effects) {
      if (e.type !== 'location-image' || typeof e.location !== 'string') continue;
      const key = e.location + '|' + (typeof e.area === 'string' ? e.area : '');
      if (!imageSetters.has(key)) imageSetters.set(key, new Set());
      imageSetters.get(key).add(l.owner);
    }
    const unpaired = [];
    const anywhere = [];
    for (const l of triggerLists) {
      if (!l.conditions.some(c => c.type === 'time-of-day')) continue;
      const images = l.effects.filter(e => e.type === 'location-image' && typeof e.location === 'string');
      if (!images.length) continue;
      for (const e of images) {
        const key = e.location + '|' + (typeof e.area === 'string' ? e.area : '');
        const scripted = allScripts.includes('location-image') && allScripts.includes(e.location);
        if (imageSetters.get(key).size < 2 && !scripted) unpaired.push(where(l) + ' → ' + label(e.location) + (e.area ? ' · ' + code(e.area) : ''));
      }
      if (!l.conditions.some(c => c.type === 'party-location')) anywhere.push(where(l));
    }
    if (unpaired.length) add('recommendation', 'night-image', plural(unpaired.length, 'time-of-day image change') + ' with no trigger to change it back',
      'There is no reset effect: in a December 2026 test, a place with only a night image trigger kept the night image the next morning, and a place with a paired morning trigger got its day image back.',
      unpaired, 'Pair each one with a trigger for the other time of day that sets the day image again.');
    if (anywhere.length) add('recommendation', 'night-image', plural(anywhere.length, 'time-of-day image trigger') + ' with no ' + code('party-location') + ' condition',
      'A trigger with only a ' + code('time-of-day') + ' condition fires on every matching turn wherever the party is, and changes the named place even when the party is somewhere else.',
      anywhere, 'Add a ' + code('party-location') + ' condition if it should run only while the party is there.');

    // Story starts.
    const starts = byComponent.StoryStart || [];
    const defaults = starts.filter(id => isObject(comp(id, 'StoryStart')) && comp(id, 'StoryStart').isDefault === true);
    if (defaults.length > 1) add('recommendation', 'default-start', plural(defaults.length, 'story start') + ' marked as the default',
      'The validator accepted two starts with ' + code('isDefault: true') + ' without a word on every branch; Studio keeps a single default. What the setup screen does with two is untested.',
      defaults.map(label), 'Keep ' + code('isDefault: true') + ' on exactly one start.');
    // The blank world's own `Random` start is meant to open anywhere, so it is left out.
    const openStarts = starts.filter(id => isObject(comp(id, 'StoryStart')) && !(Array.isArray(comp(id, 'StoryStart').locations) && comp(id, 'StoryStart').locations.length) &&
      String(comp(id, 'StoryStart').name || (comp(id, 'Name') || {}).name || '').trim().toLowerCase() !== 'random');
    if (openStarts.length) add('recommendation', 'start-locations', plural(openStarts.length, 'story start') + ' with no locations',
      'In a test world, a start with an empty ' + code('locations') + ' list, like the blank world’s ' + code('Random') + ' start, opened in an arbitrary region.',
      openStarts.map(label), 'If the start should open somewhere in particular, give it a curated ' + code('locations') + ' list.');

    // Empty ending instructions for an ending the world can reach.
    if (isObject(state.endGame)) {
      const used = new Set();
      for (const l of lists) for (const e of l.effects) used.add(e.type);
      for (const t of ['win-game', 'lose-game', 'end-game']) if (allScripts.includes(t)) used.add(t);
      const empty = [];
      for (const k of ['win', 'lose', 'end']) {
        const block = state.endGame[k];
        const reachable = used.has(k + '-game') || (k === 'lose' && isObject(state.death) && state.death.permadeath === true);
        if (isObject(block) && typeof block.instructions === 'string' && !block.instructions.trim() && reachable) empty.push(code('endGame.' + k + '.instructions'));
      }
      if (empty.length) add('recommendation', 'end-instructions', plural(empty.length, 'ending') + ' the world can reach with no instructions',
        'Empty ending instructions pass the validator, and the game still ends, but the narrator then writes a short generic closing paragraph: you lose control of the last lines.',
        empty, 'Write the instruction for each ending, including the closing line you want.');
    }

    // Region map feathering (Region maps: blurred edges in live play, Oct 2026; off joins neighboring maps).
    const settings = state.locationSettings;
    if (isObject(settings) && settings.regionMapBorderFeatheringEnabled === true) {
      const withArt = (byComponent.Region || []).concat(byComponent.SceneImages || []).filter(id => {
        const r = comp(id, 'Region') || comp(id, 'SceneImages');
        return isObject(r) && isObject(r.images || r.map) && /"imageUrl":"[^"]/.test(JSON.stringify(r.images || r.map));
      });
      if (withArt.length) add('recommendation', 'feathering', 'Region map feathering is on',
        'With ' + code('locationSettings.regionMapBorderFeatheringEnabled') + ' on, each region image fades at its edges. In live play, region art painted to join up looked blurred at the edges; with it off, neighboring maps read as one map. New worlds have it off; older worlds may still have it on.',
        [], 'If your region art is painted to join up, set it to ' + code('false') + '.');
    }

    // Narrative events whose onCompleteEffects write flags other triggers read: a stopped event skips them.
    const stoppedChecks = new Set();
    for (const l of lists) for (const c of l.conditions) {
      if (c.type === 'narrative-event-status' && typeof c.value === 'string' && /stopped/i.test(c.value)) stoppedChecks.add(c.eventId);
    }
    const stopRisk = [];
    for (const id of byComponent.NarrativeEvent || []) {
      const ev = comp(id, 'NarrativeEvent');
      if (!isObject(ev) || !Array.isArray(ev.onCompleteEffects) || stoppedChecks.has(id)) continue;
      const keys = ev.onCompleteEffects.filter(e => isObject(e) && typeof e.type === 'string' && e.type.startsWith('write-') && reads.has(e.key)).map(e => e.key);
      if (keys.length) stopRisk.push(label(id) + ' sets ' + listOf(keys.map(k => code(k))));
    }
    if (stopRisk.length) add('recommendation', 'event-stopped', plural(stopRisk.length, 'narrative event') + ' whose flags only a completed ending sets',
      'An event can end stopped instead of completed. In play, a stopped event did not run its ' + code('onCompleteEffects') + ', so the flags they wrote were never set, and triggers waiting on those flags never fired.',
      stopRisk, 'Also handle the ' + code('stopped') + ' status, for example with a recurring trigger that reads ' + code('narrative-event-status') + '.');

    // Scripts comparing a place check to a place NAME: check() returns the id on v38.
    const placeNames = new Map();
    for (const name of ['Location', 'Region', 'Realm', 'Area']) {
      for (const id of byComponent[name] || []) {
        const n = nameOf(id);
        if (n !== id && !ids.has(n)) placeNames.set(n, id);
      }
    }
    const nameCompares = [];
    for (const l of triggerLists) {
      if (!l.script || !/check\s*\(\s*\{[^}]*type\s*:\s*["'](party|npc)-(location|area|region|realm)["']/.test(l.script)) continue;
      const hits = [...new Set(literals(l.script).filter(s => placeNames.has(s)))];
      if (hits.length) nameCompares.push(where(l) + ': ' + listOf(hits.map(s => code(shorten(s)) + ' (id ' + code(placeNames.get(s)) + ')')));
    }
    if (nameCompares.length) add('recommendation', 'script-names', plural(nameCompares.length, 'script') + ' that may compare a place check with a place name',
      'On v38, ' + code('check({type: \'party-location\'})') + ' returns the location’s id, not its name, and script text is not converted to ids on save, so a comparison with the name never matches. This check reads the code without running it, so confirm each hit.',
      nameCompares, 'Compare with the id shown in brackets.');
  }

  // ---- the checks ----------------------------------------------------------
  function check(raw, branchKey) {
    const branch = DATA.branches[branchKey];
    const findings = [];
    // detail says why it matters; fix (optional) says what to do. Both are HTML.
    const add = (severity, rule, title, detail, items, fix) => findings.push({severity, rule, title, detail, items: items || [], fix: fix || ''});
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
    const shapeless = [];
    for (const [id, entity] of Object.entries(entities)) {
      if (!isObject(entity) || !isObject(entity.components)) {
        shapeless.push(id);
        continue;
      }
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

    // Records without a components object. Evidence: a trigger record pasted as {"TriggerDefinition": {…}, "Template": {}}
    // with no id and no components failed POST /validate at draft and publish on prod (2026-12-09, hand-built world
    // review) with game-state.entity.schema "Invalid entity record." and game-state.schema.invalid-value
    // "Expecting UnknownRecord at …components but instead got: undefined"; its components drew unknown-field warnings.
    if (shapeless.length) {
      const componentNames = new Set(branch.components.concat(branch.extraComponents));
      const describe = id => {
        const entity = entities[id];
        if (!isObject(entity)) return code(id) + ': ' + (Array.isArray(entity) ? 'a list' : entity === null ? 'null' : 'a ' + typeof entity) + ', not a record object';
        if (entity.components !== undefined) return code(id) + ': ' + code('components') + ' is not an object';
        const top = Object.keys(entity).filter(k => componentNames.has(k));
        return code(id) + ': no ' + code('components') + (top.length ? '; ' + top.map(k => code(k)).join(', ') + ' sit' + (top.length === 1 ? 's' : '') + ' at the top level of the record' : '');
      };
      add('error', 'entity-shape', plural(shapeless.length, 'record') + ' without a ' + code('components') + ' object',
        'Every record in ' + code('entities') + ' needs the shape ' + code('{"id": "…", "components": {…}}') + '. A record whose components sat at its top level failed at draft and publish with ' +
        code('game-state.entity.schema') + ' “Invalid entity record.” and ' + code('game-state.schema.invalid-value') + ' “Expecting UnknownRecord at …components”. The other checks skip these records.',
        shapeless.map(describe), 'Wrap the record’s components: ' + code('"abcd1234": {"id": "abcd1234", "components": {"TriggerDefinition": {…}, "Template": {}}}') + '.');
    }

    // Template. Evidence: tools/probe_template.py (sources/<branch>/examples/template.json) dropped "Template": {} from
    // one record of each type in the blank + starter world and sent it to POST /validate. The `required` types failed
    // at draft and publish with game-state.invariant.unowned-entity ("Entity … is not a world record or listed by any
    // owner."); the `optional` types passed. Both reviews of 2026-12-09 hit it (Trait, Quest, QuestTrigger).
    const template = branch.template || {required: [], optional: []};
    const lacking = kinds => {
      const out = [];
      for (const kind of kinds) for (const id of byComponent[kind] || []) if (!('Template' in entities[id].components)) out.push(label(id) + ' (' + kind + ')');
      return out;
    };
    const noTemplate = lacking(template.required || []);
    if (noTemplate.length) add('error', 'template', plural(noTemplate.length, 'record') + ' without ' + code('"Template": {}') + ' that the validator rejects',
      'The validator rejected ' + listOf((template.required || []).map(k => code(k)), 10) + ' records without ' + code('"Template": {}') + ' in their components, at draft and publish, with ' +
      code('game-state.invariant.unowned-entity') + ': “Entity … is not a world record or listed by any owner.”' + (template.date ? ' (probed ' + escapeHtml(template.date) + ')' : '') +
      '. Links to a rejected record then draw ' + code('invalid-reference') + ' warnings too.',
      noTemplate, 'Add ' + code('"Template": {}') + ' next to the record’s main component, for example ' + code('"components": {"Quest": {…}, "Template": {}}') + '.');
    const optionalTemplate = lacking(template.optional || []);
    if (optionalTemplate.length) add('info', 'template-optional', plural(optionalTemplate.length, 'definition record') + ' without ' + code('"Template": {}'),
      'These types passed the validator without ' + code('"Template": {}') + ', so this is not an error. The blank world and the starter world carry it on every definition record.',
      optionalTemplate, 'Adding ' + code('"Template": {}') + ' keeps the record in the same shape as the blank world.');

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

    // Value types of optional fields. Evidence: tools/probe_field_types.py (sources/<branch>/examples/field_types.json),
    // POST /validate at draft and publish on the blank + starter world with one value changed. build_site.py passes a
    // rule on only when the wrong values failed and the right ones passed:
    //   NPC.personality "gruff" -> invalid-value "Expecting Array<string>"; ["gruff", 3] -> "Expecting string" (item 2);
    //   NPC.tier "legendary" or 3 -> invalid-value "Expecting one of: trivial, weak, average, strong, elite, boss, mythic";
    //   NPC.initialRelationship 101 or -101 -> npc-relationship-range; "40" -> invalid-value "Expecting number".
    // The hand-built world review (2026-12-09) hit the personality case: the checker said nothing, the validator refused it.
    for (const rule of branch.valueRules || []) {
      const bad = [];
      for (const id of byComponent[rule.component] || []) {
        const record = entities[id].components[rule.component];
        if (!isObject(record) || record[rule.field] === undefined || record[rule.field] === null) continue;
        const value = record[rule.field];
        const shown = typeof value === 'string' ? code(shorten(JSON.stringify(value))) : Array.isArray(value) ? 'a list' : code(shorten(JSON.stringify(value)));
        if (rule.kind === 'string-list') {
          if (!Array.isArray(value)) bad.push(label(id) + ': ' + shown + ' is not a list');
          else if (value.some(v => typeof v !== 'string')) bad.push(label(id) + ': item ' + (value.findIndex(v => typeof v !== 'string') + 1) + ' is not a string');
        } else if (rule.kind === 'enum') {
          if (!rule.options.includes(value)) bad.push(label(id) + ': ' + shown);
        } else if (rule.kind === 'number') {
          if (typeof value !== 'number' || !Number.isFinite(value)) bad.push(label(id) + ': ' + shown + ' is not a number');
          else if ((rule.min !== undefined && value < rule.min) || (rule.max !== undefined && value > rule.max)) bad.push(label(id) + ': ' + shown + ' is outside ' + rule.min + ' to ' + rule.max);
        }
      }
      if (!bad.length) continue;
      const want = rule.kind === 'string-list' ? 'a list of strings' : rule.kind === 'enum' ? 'one of ' + rule.options.map(o => code(o)).join(', ')
        : 'a number' + (rule.min !== undefined ? ' from ' + rule.min + ' to ' + rule.max : '');
      add('error', 'field-types', plural(bad.length, rule.component + ' record') + ' with a ' + code(rule.field) + ' the validator rejects',
        'The validator expects ' + code(rule.component + '.' + rule.field) + ' to be ' + want + '. A wrong value failed at draft and publish with ' + code(rule.code) +
        ': “' + escapeHtml(rule.quote) + '”' + (rule.kind === 'number' ? '; a number written as a string failed with ' + code('game-state.schema.invalid-value') + ' “Expecting number”' : '') + '.',
        bad, rule.kind === 'string-list' ? 'Write it as a list, such as ' + code('["gruff", "protective"]') + '.' : rule.kind === 'enum' ? 'Use one of the listed values, or leave the field out.'
          : 'Use a plain number in range, or leave the field out.');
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
      const bad = [], names = new Map(), colors = [];
      for (const [key, tier] of Object.entries(tiers)) {
        if (!/^[a-z][a-z0-9_-]{0,47}$/.test(key)) bad.push(code(key) + ': the key must be 1 to 48 lowercase letters, numbers, underscores or hyphens, starting with a letter');
        if (!isObject(tier)) continue;
        const texts = [tier.description, tier.rarityGuidance].filter(t => typeof t === 'string');
        const size = texts.reduce((sum, t) => sum + t.length, 0);
        if (size > 2000) bad.push(code(key) + ': description and rarity guidance together are ' + size.toLocaleString('en-US') + ' characters, over the publish limit of 2,000');
        const name = typeof tier.displayName === 'string' ? tier.displayName.trim().toLowerCase() : '';
        if (name && names.has(name)) bad.push(code(key) + ': same display name as ' + code(names.get(name)));
        else if (name) names.set(name, key);
        if (typeof tier.color !== 'string' || !/^#[0-9a-f]{6}$/i.test(tier.color)) { bad.push(code(key) + ': the color must be a six-digit hex value'); continue; }
        const rgb = [1, 3, 5].map(i => parseInt(tier.color.slice(i, i + 2), 16));
        const near = colors.find(c => Math.hypot(...c.rgb.map((v, i) => v - rgb[i])) < 40);
        if (near) bad.push(code(key) + ': color too close to ' + code(near.key));
        colors.push({key, rgb});
      }
      if (bad.length) add('error', 'item-tiers', plural(bad.length, 'item tier problem'), 'The validator rejects these with ' + code('item-tier') + ' or ' + code('game-state.limit.item-tier-instructions') + '.', bad);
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

    // Location coordinates are local to the region and may sit at most regionSize / 2 from its center. Evidence:
    // tools/probe_field_types.py (sources/<branch>/examples/field_types.json): with the blank world's regionSize 100,
    // x 50 passed, x 51 and y -51 drew the warning game-state.invariant.invalid-map at draft and publish ("x 51 is outside
    // the local region bounds (50 units of distance from center)."; v39 alpha: Transform.position, "outside the containing
    // region's bounds"), and x 60 passed with regionSize 200. The hand-built world review hit it with x 60 (2026-12-09).
    const bounds = branch.mapBounds;
    if (bounds) {
      const setting = isObject(state.locationSettings) ? state.locationSettings.regionSize : undefined;
      const size = typeof setting === 'number' && Number.isFinite(setting) ? setting : bounds.defaultRegionSize;
      const half = size / 2;
      const outside = [];
      for (const id of byComponent.Location || []) {
        const c = entities[id].components;
        let point = null;
        if (isObject(c.Location) && (typeof c.Location.x === 'number' || typeof c.Location.y === 'number')) point = {x: c.Location.x, y: c.Location.y, where: ''};
        else if (isObject(c.Transform) && isObject(c.Transform.position) && typeof c.Transform.parentId === 'string' &&
          isObject(((entities[c.Transform.parentId] || {}).components || {}).Region)) point = {x: c.Transform.position.x, y: c.Transform.position.y, where: 'Transform.position.'};
        if (!point) continue;
        for (const axis of ['x', 'y']) {
          const v = point[axis];
          if (typeof v === 'number' && Number.isFinite(v) && Math.abs(v) > half) outside.push(label(id) + ': ' + code(point.where + axis) + ' ' + escapeHtml(String(v)));
        }
      }
      if (outside.length) add('warning', 'map-bounds', plural(outside.length, 'location coordinate') + ' outside the region',
        'A location’s ' + code('x') + ' and ' + code('y') + ' are counted from its region’s center and may be at most half of ' + code('locationSettings.regionSize') +
        ' (' + escapeHtml(String(size)) + (typeof setting === 'number' ? '' : ', the blank world’s value') + ') away, so ±' + escapeHtml(String(half)) + ' here. Past that the validator warns ' + code(bounds.code) +
        ', for example “' + escapeHtml(bounds.quote) + '” The world still saves.',
        outside, 'Move the location within ±' + escapeHtml(String(half)) + ' of the region’s center, or put it in the region whose map shows it.');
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
      for (const [key, value] of Object.entries(t)) {
        if (/script/i.test(key) && typeof value === 'string' && value.trim()) {
          const lines = strayReturns(value);
          if (lines.length) returns.push(label(id) + ' · ' + code(key) + ' line ' + lines.slice(0, 3).join(', ') + (lines.length > 3 ? '…' : ''));
          if (t.recurring !== true && /\bskip\s*=\s*true\b/.test(codeOnly(value))) selfSkips.push(label(id) + ' · ' + code(key));
        }
      }
    }
    // Length as the publish check counts it (POST /validate, all branches, 2026-12-28): the compact JSON of the definition
    // with the record's name folded in. Quest triggers have the same limit.
    for (const [list, kind] of [[triggers, 'TriggerDefinition'], [byComponent.QuestTrigger || [], 'QuestTrigger']]) {
      for (const id of list) {
        const comps = entities[id].components;
        if (!isObject(comps[kind])) continue;
        const name = isObject(comps.Name) && typeof comps.Name.name === 'string' ? { name: comps.Name.name } : {};
        const size = JSON.stringify(Object.assign(name, comps[kind])).length;
        if (size > 10000) longTriggers.push(label(id) + ': ' + size.toLocaleString('en-US') + ' characters');
      }
    }
    // npc-portrait effects anywhere in the world (triggers, quest triggers, event effects).
    const portraitLinks = [];
    for (const id of ids) {
      const stack = [(entities[id] || {}).components];
      while (stack.length) {
        const item = stack.pop();
        if (!item || typeof item !== 'object') continue;
        if (!Array.isArray(item) && item.type === 'npc-portrait') {
          const value = item.value;
          // A key of the named NPC's `portraits` (exact case) is valid too (Portrait swaps, named portraits).
          const named = typeof item.npc === 'string' && isObject(((entities[item.npc] || {}).components || {}).NPC) ? entities[item.npc].components.NPC.portraits : null;
          if (typeof value === 'string' && isObject(named) && Object.prototype.hasOwnProperty.call(named, value)) {
            // a named-portrait switch
          } else if (typeof value !== 'string' || !value.startsWith(PORTRAIT_PREFIX)) {
            portraitLinks.push(label(id) + ': ' + (typeof value === 'string' ? code(value.length > 70 ? value.slice(0, 70) + '…' : value) : 'no link'));
          } else if (JSON.stringify(value).length > 512) {
            portraitLinks.push(label(id) + ': link is ' + value.length + ' characters');
          }
        }
        for (const child of Array.isArray(item) ? item : Object.values(item)) if (child && typeof child === 'object') stack.push(child);
      }
    }
    // Storage keys that conditions read but nothing writes: no write-* effect, no starting storage value, and no
    // script that even mentions the name. Usually a typo, and the condition then never matches.
    const reads = new Map();
    const written = new Set(isObject(state.storage) ? Object.keys(state.storage) : []);
    let scriptText = '';
    for (const id of ids) {
      const stack = [(entities[id] || {}).components];
      while (stack.length) {
        const item = stack.pop();
        if (!item || typeof item !== 'object') continue;
        if (!Array.isArray(item)) {
          if (typeof item.type === 'string' && typeof item.key === 'string') {
            if (item.type.startsWith('read-')) {
              if (!reads.has(item.key)) reads.set(item.key, new Set());
              reads.get(item.key).add(label(id));
            } else if (item.type.startsWith('write-')) written.add(item.key);
          }
          for (const [key, value] of Object.entries(item)) if (/script/i.test(key) && typeof value === 'string') scriptText += '\n' + value;
        }
        for (const child of Array.isArray(item) ? item : Object.values(item)) if (child && typeof child === 'object') stack.push(child);
      }
    }
    const unwritten = [];
    for (const [key, where] of reads) {
      if (written.has(key)) continue;
      const word = new RegExp('(^|[^\\w$])' + key.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[^\\w$])');
      if (word.test(scriptText)) continue;
      const list = [...where];
      unwritten.push(code(key) + ' read by ' + list.slice(0, 3).join(', ') + (list.length > 3 ? ' and ' + (list.length - 3) + ' more' : ''));
    }
    if (unwritten.length) add('warning', 'storage-keys', plural(unwritten.length, 'storage key') + ' read but never written',
      'A condition reads these keys, but no ' + code('write-*') + ' effect sets them, the world has no starting value for them, and no script mentions them. Often a typo; such a condition never matches.', unwritten);
    if (malformed.length) add('error', 'triggers', plural(malformed.length, 'trigger') + ' missing conditions or effects',
      'The validator rejects a trigger without both lists (“missing conditions or effects”). Empty lists are allowed.', malformed);
    if (returns.length) add('error', 'scripts', plural(returns.length, 'script') + ' with a top-level ' + code('return'),
      'Scripts run at the top level, where a bare ' + code('return') + ' is a syntax error. The script never runs and Studio shows no error. Wrap the body in ' + code('(function () { … })();') + '. This check reads the code without running it, so confirm each hit.', returns);
    if (manyEffects.length) add('warning', 'triggers', plural(manyEffects.length, 'trigger') + ' with more than 10 effects',
      'One trigger applies at most 10 effects in a turn, including effects its script pushes. The rest are dropped or slip to a later tick.', manyEffects);
    if (manyConditions.length) add('warning', 'triggers', plural(manyConditions.length, 'trigger') + ' with more than 5 conditions',
      'Triggers take up to 5 typed conditions.', manyConditions);
    if (longTriggers.length) add('warning', 'trigger-length', plural(longTriggers.length, 'trigger') + ' over 10,000 characters',
      'Triggers have a 10,000-character limit that the validator checks only at publish, so a long trigger can pass draft validation and fail when you publish. The count is the compact JSON of the trigger’s (or quest trigger’s) definition plus its name; validate with ' + code('{"stage": "publish"}') + ' to confirm.', longTriggers);
    if (selfSkips.length) add('warning', 'one-shot', plural(selfSkips.length, 'one-shot trigger') + ' whose script sets ' + code('skip = true'),
      'A non-recurring trigger whose script skipped itself was never counted as fired, so it ran every turn for the rest of the game. Make it recurring with a done flag set in the same run. This check reads the code without running it, so confirm each hit.', selfSkips);
    if (portraitLinks.length) add('error', 'portrait-url', plural(portraitLinks.length, 'portrait swap') + ' with a link the validator rejects',
      'An ' + code('npc-portrait') + ' effect needs a full link that starts with ' + code(PORTRAIT_PREFIX) + ', up to 510 characters (checked only at publish), or the exact name of one of that NPC’s named ' + code('portraits') + '. Short ' + code('uploads/…') + ' links, other hosts and unknown portrait names failed validation at draft and publish (' + code('trigger-npc-portrait-url') + ').', portraitLinks);
    const manyPortraits = (byComponent.NPC || []).filter(id => isObject(entities[id].components.NPC) && isObject(entities[id].components.NPC.portraits) &&
      Object.keys(entities[id].components.NPC.portraits).length > 8).map(id => label(id) + ': ' + Object.keys(entities[id].components.NPC.portraits).length);
    if (manyPortraits.length) add('error', 'portrait-url', plural(manyPortraits.length, 'NPC') + ' with more than 8 named portraits',
      'The validator allows at most eight named portraits per NPC; nine failed with “Expecting NPCPortraits (at most 8 named portraits)”.', manyPortraits,
      'Keep eight or fewer entries in the NPC’s ' + code('portraits') + '.');
    if (triggers.length) {
      const storage = state.storage !== undefined ? countNodes(state.storage) : 0;
      const total = triggerNodes + storage;
      add(total > 4500 ? 'warning' : 'info', 'budget', 'Trigger size: about ' + total.toLocaleString('en-US') + ' arrays and objects',
        'Measured worlds kept script kills near 0.1 per turn at about 4,500 trigger arrays and objects; many small storage rows raised them sharply. ' +
        plural(triggers.length, 'trigger') + (storage ? ', plus ' + storage.toLocaleString('en-US') + ' in storage' : '') + '.');
      if (total >= 4000 && total <= 4500) {
        add('recommendation', 'budget-near', 'Trigger size is close to the measured 4,500 arrays and objects',
          'A measured world kept script kills near 0.1 per turn at about 4,500 trigger arrays and objects. Dozens of small typed triggers added later doubled the kill rate in testing, so a world this close has little room.' +
          (storage > total / 4 ? ' Storage holds ' + storage.toLocaleString('en-US') + ' of them; ~470 KB of storage as small row arrays raised kills to 0.94 per turn, while ~600 KB as long strings stayed at 0.24.' : ''),
          [], 'Measure after each release. Pack storage values into one JSON string per key, and fold per-event scripts into a few dispatchers with typed gates.');
      }
    }

    // Traits.
    const overLimit = [];
    // All traits together, counted the way POST /validate counted them on prod, beta and alpha, 2026-12-27: the JSON of
    // one object {trait name: the fields of all the record's components merged}, in JavaScript string length. A field in
    // `Trait` wins over the same field elsewhere, a missing `requirements` counts as "requirements":[], a second trait
    // with the same name (or one with no name) is keyed by its id, and a record with no Template does not count.
    const traitKeys = new Set();
    let traitTotal = 0, traitCount = 0;
    for (const id of byComponent.Trait || []) {
      const c = entities[id].components;
      if (!isObject(c.Trait) || !isObject(c.Template)) continue;
      const body = Object.assign({requirements: []}, ...Object.keys(c).filter(k => k !== 'Trait' && isObject(c[k])).map(k => c[k]), c.Trait);
      const key = typeof body.name === 'string' && !traitKeys.has(body.name) ? body.name : id;
      traitKeys.add(key);
      traitTotal += JSON.stringify(key).length + 1 + JSON.stringify(body).length;
      traitCount += 1;
    }
    if (traitCount) traitTotal += 2 + (traitCount - 1);
    const TRAIT_TOTAL = 1750000;
    const traitTotalText = traitTotal.toLocaleString('en-US') + ' characters across ' + plural(traitCount, 'trait');
    if (traitTotal > TRAIT_TOTAL) {
      add('error', 'trait-total', 'All traits together are ' + (traitTotal - TRAIT_TOTAL).toLocaleString('en-US') + ' characters over the 1,750,000 publish limit',
        'Counted as the validator counts them: ' + traitTotalText + '. Publishing fails with ' + code('game-state.limit.traits') +
        '. A draft is checked only against 2,625,000, so a draft can pass and the publish still fail.', [],
        'Shorten trait texts or remove traits until the total is at most 1,750,000.');
    } else if (traitTotal > TRAIT_TOTAL * 0.95) {
      add('warning', 'trait-total', 'All traits together are within 5% of the 1,750,000 publish limit',
        'Counted as the validator counts them: ' + traitTotalText + ', leaving ' + (TRAIT_TOTAL - traitTotal).toLocaleString('en-US') +
        '. A draft is checked only against 2,625,000, so a world can pass draft validation and fail at publish once it grows past 1,750,000.', [],
        'Validate with the publish stage after each trait change.');
    }
    for (const id of byComponent.Trait || []) {
      const t = entities[id].components.Trait;
      if (!isObject(t)) continue;
      const narrative = typeof t.traitNarrativeEffects === 'string' ? t.traitNarrativeEffects.length : 0;
      const text = isObject(entities[id].components.Description) ? entities[id].components.Description.text : t.description;
      const description = typeof text === 'string' ? text.length : 0;
      if (description + narrative > 6000) overLimit.push(label(id) + ': ' + (description + narrative).toLocaleString('en-US') + ' characters');
    }
    if (overLimit.length) add('error', 'traits', plural(overLimit.length, 'trait') + ' over the 6,000-character limit',
      'The validator limits description plus narrative effects to 6,000 characters.', overLimit);

    checkTyped({state, entities, ids, byComponent, branchKey, label, nameOf, add, reads});

    const stats = {records: ids.size, components: Object.keys(byComponent).length, triggers: triggers.length,
      version: typeof version === 'number' ? 'V' + version + (state.compatibilityRevision !== undefined ? ' · rev ' + state.compatibilityRevision : '') : 'unknown'};
    return {findings, stats};
  }

  // ---- rendering -----------------------------------------------------------
  function render(result, branchKey, source) {
    const findings = result.findings.sort((a, b) => SEVERITY[a.severity] - SEVERITY[b.severity]);
    const counts = {error: 0, warning: 0, recommendation: 0, info: 0};
    findings.forEach(f => { counts[f.severity] += 1; });
    const recs = counts.recommendation ? plural(counts.recommendation, 'recommendation') : '';
    let summary;
    if (counts.error) summary = plural(counts.error, 'error') + (counts.warning ? ' and ' + plural(counts.warning, 'warning') : '') + '. Fix the errors before you save' + (recs ? ', then review ' + recs + '.' : '.');
    else if (counts.warning) summary = 'No errors found. ' + plural(counts.warning, 'warning') + (recs ? ' and ' + recs : '') + ' to review.';
    else if (recs) summary = 'No errors or warnings found. ' + recs + ' to consider.';
    else summary = 'No problems found by these checks.';
    const tone = counts.error ? 'error' : counts.warning ? 'warning' : 'ok';
    const stats = result.stats
      ? '<dl class="checker-stats"><div><dt>Records</dt><dd>' + result.stats.records.toLocaleString('en-US') + '</dd></div><div><dt>Component types</dt><dd>' +
        result.stats.components + '</dd></div><div><dt>Triggers</dt><dd>' + result.stats.triggers.toLocaleString('en-US') + '</dd></div><div><dt>Document</dt><dd>' +
        escapeHtml(result.stats.version) + '</dd></div></dl>'
      : '';
    const items = findings.map(f => {
      const why = DATA.rules[f.rule] || RULE_LINKS[f.rule];
      const list = f.items.length
        ? '<details class="checker-items"' + (f.items.length <= 6 ? ' open' : '') + '><summary>' + plural(f.items.length, 'item') + '</summary><ul>' +
          f.items.slice(0, 200).map(i => '<li>' + i + '</li>').join('') + (f.items.length > 200 ? '<li class="muted">and ' + (f.items.length - 200) + ' more</li>' : '') + '</ul></details>'
        : '';
      const link = why ? ' <a href="' + escapeHtml(root + why.url) + '">' + escapeHtml(why.label) + '</a>' : '';
      // The rule (title), why it matters (detail), the fix when the detail does not already say it, and the evidence link.
      const body = f.fix ? '<p>' + f.detail + '</p><p><strong>Fix:</strong> ' + f.fix + link + '</p>' : '<p>' + f.detail + link + '</p>';
      return '<li class="finding finding-' + f.severity + '" data-rule="' + escapeHtml(f.rule) + '"><span class="finding-tag">' + LABEL[f.severity] + '</span><div class="finding-body"><h3>' + f.title + '</h3>' +
        body + list + '</div></li>';
    }).join('');
    out.innerHTML = '<div class="checker-summary checker-' + tone + '" role="status"><p><strong>' + escapeHtml(summary) + '</strong> Checked ' + escapeHtml(source) + ' against ' +
      escapeHtml(branchKey) + '.</p>' + stats + '</div>' + (items ? '<ol class="findings">' + items + '</ol>' : '') +
      '<p class="small muted">These checks cover only what the wiki has evidence for. Recommendations are not validator errors: the world saves either way, but each one flags a pattern that misbehaved in our tests or that Voyage’s notes warn about. The official validator ' + code('POST /validate') + ' has the final word.</p>';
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
