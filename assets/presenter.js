/* Work Nouveau presentation: palette switching, picks, and the bottom bar. No dependencies. */
(function () {
  var DATA = {"palettes": [{"id": "navy-gold", "name": "Navy & Gold", "n": 1, "mood": "Her current look: formal, established, quietly luxurious.", "base": "#101A36", "accent": "#D4A64A", "light": "#F4EFE6", "support": "#B9C4D8", "ink": "#0B1224"}, {"id": "forest-brass", "name": "Forest & Brass", "n": 2, "mood": "Grounded and calm. Feels natural and trustworthy, and suits her Asheville base.", "base": "#12332B", "accent": "#C9A04F", "light": "#F4EFE3", "support": "#A9C2B0", "ink": "#0B1F1A"}, {"id": "plum-champagne", "name": "Plum & Champagne", "n": 3, "mood": "Richer and more creative. Distinctive among HR firms.", "base": "#2E1A33", "accent": "#E0C193", "light": "#F8F1EA", "support": "#C79AB4", "ink": "#1B0F1E"}, {"id": "ink-terracotta", "name": "Ink & Terracotta", "n": 4, "mood": "Warm, modern and energetic. Pairs well with the playful layout.", "base": "#1D1D22", "accent": "#E07A5A", "light": "#F7F0E8", "support": "#EBC27E", "ink": "#141417"}, {"id": "oxblood-sand", "name": "Oxblood & Sand", "n": 5, "mood": "Confident and bold, with an editorial feel.", "base": "#4A1220", "accent": "#D9B48C", "light": "#F9F2EA", "support": "#C46A77", "ink": "#2A0A12"}, {"id": "slate-marigold", "name": "Slate & Marigold", "n": 6, "mood": "Fresh and approachable, but still professional.", "base": "#2B4560", "accent": "#F0B65B", "light": "#F5F1EA", "support": "#B2C8B1", "ink": "#1A2B3C"}], "sites": [{"id": "a", "file": "site-a.html", "name": "Editorial Gold", "label": "Option A"}, {"id": "b", "file": "site-b.html", "name": "Bold Navy", "label": "Option B"}, {"id": "c", "file": "site-c.html", "name": "Playful Collage", "label": "Option C"}], "logos": [{"n": 1, "name": "Quiet Luxury Wordmark"}, {"n": 2, "name": "Seal Monogram"}, {"n": 3, "name": "Modern Line Monogram"}, {"n": 4, "name": "Signature Script"}, {"n": 5, "name": "Arc Monogram"}, {"n": 6, "name": "One-Line Serif"}, {"n": 7, "name": "Bold WN"}, {"n": 8, "name": "Script Arc"}], "email": "mark@2516technologies.com"};
  var KEY = 'wn-picks-v1';
  var root = document.documentElement;
  var inFrame = window.self !== window.top;

  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  var state = load();

  function palById(id) { return DATA.palettes.filter(function (p) { return p.id === id; })[0]; }
  function siteById(id) { return DATA.sites.filter(function (p) { return p.id === id; })[0]; }
  function logoByN(n) { return DATA.logos.filter(function (p) { return String(p.n) === String(n); })[0]; }

  function applyPalette(id) {
    root.setAttribute('data-palette', palById(id) ? id : 'navy-gold');
  }
  applyPalette(state.palette);

  // Keep previews (same-origin iframes) in sync
  window.addEventListener('message', function (ev) {
    if (ev.data && ev.data.wnPalette) applyPalette(ev.data.wnPalette);
  });
  window.addEventListener('storage', function (ev) {
    if (ev.key === KEY) { state = load(); applyPalette(state.palette); render(); }
  });
  if (inFrame) return; // previews get the palette only, never the bar

  function pushToFrames() {
    var frames = document.querySelectorAll('iframe');
    for (var i = 0; i < frames.length; i++) {
      try { frames[i].contentWindow.postMessage({ wnPalette: state.palette || 'navy-gold' }, '*'); } catch (e) {}
    }
  }

  function summaryRows() {
    var p = palById(state.palette), s = siteById(state.site), l = logoByN(state.logo);
    return [
      ['Website', s ? s.label + ': ' + s.name : 'Not chosen yet'],
      ['Palette', p ? p.n + ' · ' + p.name : 'Not chosen yet'],
      ['Logo', l ? 'Logo ' + l.n + ' · ' + l.name : 'Not chosen yet']
    ];
  }
  function summaryText() {
    var r = summaryRows();
    return 'Work Nouveau brand picks\n\n' + r.map(function (x) { return x[0] + ': ' + x[1]; }).join('\n') + '\n';
  }
  function mailHref() {
    return 'mailto:' + DATA.email + '?subject=' + encodeURIComponent('Work Nouveau: my website, palette and logo picks') +
      '&body=' + encodeURIComponent(summaryText() + '\nAnything else you want changed:\n');
  }

  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  function pick(kind, val) {
    state[kind] = val;
    save(state);
    if (kind === 'palette') { applyPalette(val); pushToFrames(); }
    render();
  }

  // ---- Bar ----
  var page;
  var bar, panel, panelMode = null;

  function swatches(p) {
    return '<span class="sw5">' + ['base', 'accent', 'light', 'support'].map(function (k) { return '<i style="background:' + p[k] + '"></i>'; }).join('') + '</span>';
  }

  function buildBar() {
    bar = document.createElement('div');
    bar.className = 'pbar';
    bar.setAttribute('role', 'toolbar');
    bar.setAttribute('aria-label', 'Presentation controls');
    var h = '<a href="index.html" data-nav="index">Overview</a><span class="sep"></span>';
    DATA.sites.forEach(function (s) {
      h += '<a class="opt" href="' + s.file + '" data-nav="' + s.id + '" title="' + s.label + ': ' + s.name + '" aria-label="' + s.label + ': ' + s.name + '">' + s.id.toUpperCase() + '</a>';
    });
    h += '<span class="sep"></span><button type="button" data-open="palette" aria-haspopup="true" aria-expanded="false"><span data-bar-sw></span><span>Palette</span></button>';
    h += '<a href="logos.html" data-nav="logos">Logos</a>';
    h += '<span class="sep"></span>';
    if (siteById(page)) h += '<button type="button" class="choose" data-choose-site>Choose this site</button>';
    h += '<button type="button" data-open="picks">My picks</button>';
    bar.innerHTML = h;
    document.body.appendChild(bar);

    panel = document.createElement('div');
    panel.className = 'ppanel';
    panel.hidden = true;
    panel.setAttribute('role', 'dialog');
    document.body.appendChild(panel);

    bar.addEventListener('click', function (ev) {
      var t = ev.target.closest('[data-open],[data-choose-site]');
      if (!t) return;
      if (t.hasAttribute('data-choose-site')) { pick('site', page); return; }
      togglePanel(t.getAttribute('data-open'));
    });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') closePanel(); });
    document.addEventListener('click', function (ev) {
      if (panel.hidden) return;
      if (!panel.contains(ev.target) && !bar.contains(ev.target)) closePanel();
    });
    panel.addEventListener('click', function (ev) {
      var r = ev.target.closest('[data-pal]');
      if (r) { pick('palette', r.getAttribute('data-pal')); return; }
      if (ev.target.closest('[data-panel-copy]')) { copyPicks(); return; }
      if (ev.target.closest('[data-panel-reset]')) { reset(); }
    });
  }

  function closePanel() {
    panel.hidden = true; panelMode = null;
    $$('[data-open]', bar).forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
  }
  function togglePanel(mode) {
    if (!panel.hidden && panelMode === mode) { closePanel(); return; }
    panelMode = mode; renderPanel(); panel.hidden = false;
    $$('[data-open]', bar).forEach(function (b) { b.setAttribute('aria-expanded', b.getAttribute('data-open') === mode ? 'true' : 'false'); });
  }
  function renderPanel() {
    if (panelMode === 'palette') {
      var cur = state.palette || 'navy-gold';
      panel.innerHTML = '<h4>Color palette</h4>' + DATA.palettes.map(function (p) {
        return '<button type="button" class="prow' + (p.id === cur ? ' on' : '') + '" data-pal="' + p.id + '">' + swatches(p) + '<span>' + p.n + ' · ' + p.name + '</span>' + (p.id === cur ? '<span class="tick">✓</span>' : '') + '</button>';
      }).join('');
    } else if (panelMode === 'picks') {
      panel.innerHTML = '<h4>My picks</h4>' + summaryRows().map(function (r) {
        return '<div class="sumrow"><span>' + r[0] + '</span><b>' + r[1] + '</b></div>';
      }).join('') + '<div class="actions"><a href="' + mailHref() + '">Email to Mark</a><button type="button" class="alt" data-panel-copy>Copy</button><button type="button" class="alt" data-panel-reset>Start over</button></div>';
    }
  }

  function copyPicks() {
    var txt = summaryText();
    function done() { flash('Copied'); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(done, fallback);
    } else fallback();
    function fallback() {
      var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) { window.prompt('Copy your picks:', txt); }
      document.body.removeChild(ta);
    }
  }
  function flash(msg) {
    var f = document.createElement('div');
    f.textContent = msg;
    f.style.cssText = 'position:fixed;left:50%;bottom:84px;transform:translateX(-50%);background:#14181F;color:#fff;padding:10px 18px;border-radius:999px;font:600 14px Jost,system-ui,sans-serif;z-index:10001';
    document.body.appendChild(f);
    setTimeout(function () { f.remove(); }, 1400);
  }
  function reset() {
    state = {}; save(state); applyPalette(null); pushToFrames(); render();
  }

  function scalePreviews() {
    $$('.preview').forEach(function (pv) {
      var f = pv.querySelector('iframe'); if (!f) return;
      var k = pv.clientWidth / 1360;
      f.style.transform = 'scale(' + k + ')';
    });
  }

  function render() {
    // active nav
    $$('[data-nav]', bar).forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-nav') === page); });
    var pc = palById(state.palette) || palById('navy-gold');
    var holder = $('[data-bar-sw]', bar);
    if (holder) holder.innerHTML = swatches(pc);
    var cs = $('[data-choose-site]', bar);
    if (cs) { var on = state.site === page; cs.classList.toggle('on', on); cs.textContent = on ? 'Chosen ✓' : 'Choose this site'; }
    // picked highlights on cards and buttons
    $$('[data-card]').forEach(function (c) {
      var p = c.getAttribute('data-card').split(':');
      c.classList.toggle('is-picked', String(state[p[0]]) === p[1]);
    });
    $$('[data-pick]').forEach(function (b) {
      var p = b.getAttribute('data-pick').split(':');
      var on = String(state[p[0]]) === p[1];
      b.classList.toggle('is-picked', on);
      if (!b.hasAttribute('data-label')) b.setAttribute('data-label', b.textContent);
      b.textContent = on ? 'Chosen ✓' : b.getAttribute('data-label');
    });
    // summary list + mail link on the overview page
    var ul = $('[data-summary]');
    if (ul) ul.innerHTML = summaryRows().map(function (r) { return '<li><span>' + r[0] + '</span><b>' + r[1] + '</b></li>'; }).join('');
    var m = $('[data-mail]'); if (m) m.setAttribute('href', mailHref());
    if (panel && !panel.hidden) renderPanel();
  }

  function init() {
    page = document.body.getAttribute('data-page');
    buildBar();
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest('[data-pick]');
      if (b) { var p = b.getAttribute('data-pick').split(':'); pick(p[0], p[1]); return; }
      if (ev.target.closest('[data-copy]')) copyPicks();
      if (ev.target.closest('[data-reset]')) reset();
    });
    scalePreviews();
    window.addEventListener('resize', scalePreviews);
    render();
    setTimeout(pushToFrames, 400);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
