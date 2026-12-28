/* ==========================================================================
   Study annotation layer — text highlight, pen, eraser (annotation.css)
   --------------------------------------------------------------------------
   Original implementation for this portal; no third-party code is copied or
   bundled (license-safe). Ideas adapted from the project's open-source
   resources list:
     • CSS Custom Highlight API for painting text Ranges without mutating
       the DOM (with a <mark> fallback for older browsers),
     • Pointer Events so mouse / touch / stylus share one code path,
     • vector pen strokes (not bitmap snapshots) + structured JSON in
       localStorage, anchored per chapter + section,
     • text anchors = section id + character offsets + quoted text, so a
       highlight survives reload, font-size changes and re-renders, and can
       be re-found by its quote if the chapter text shifts.
   The layer is inert while the read tool is active: the canvas captures no
   input, nothing is written to the chapter DOM, and print CSS hides it.
   This is the portal's ONLY annotation tool (the older app.js study
   toolbar was removed in v8; its saved pen strokes are migrated below).
   Closing the panel never changes the active tool: pen / eraser /
   highlight stay usable with the panel closed, the floating button turns
   into a mini indicator of the active tool, and tool + open state are
   persisted in the settings record so a reload restores them.
   ========================================================================== */
(function () {
  'use strict';
  if (window.__bactAnnotation) return;
  var root = document.getElementById('atlasMain');
  if (!root) return;
  window.__bactAnnotation = true;

  var LS_PREFIX = 'bact_annot_v1_';
  var SECTION_SEL = '.atlas-spread, #atlasHero, #ne-videos-section, ' +
    '#ne-summary-section, #ne-quiz-section, .atlas-chapter';
  /* Text that must not take part in highlight offsets: formulas (MathJax
     replaces these nodes when typesetting), code and non-prose elements.
     Excluding them before AND after typesetting keeps offsets stable. */
  var EXCLUDE_SEL = 'script, style, svg, mjx-container, .auto-math, ' +
    '.mt-formula, .chem, .formula-block, code, pre, textarea, input, select';
  var COLORS = {
    yellow: { pen: '#d97706', swatch: '#fde047' },
    green:  { pen: '#059669', swatch: '#6ee7b7' },
    sky:    { pen: '#0284c7', swatch: '#7dd3fc' },
    pink:   { pen: '#db2777', swatch: '#f9a8d4' },
    violet: { pen: '#7c3aed', swatch: '#c4b5fd' }
  };
  var HINTS = {
    read:      ['ابزار را انتخاب کنید؛ خواندن و اسکرول عادی است.',
                'Pick a tool; reading and scrolling stay normal.'],
    highlight: ['متن را انتخاب کنید تا هایلایت شود (لمسی: بعد از انتخاب، دکمهٔ هایلایت را بزنید).',
                'Select text to highlight it (touch: then tap the Highlight button).'],
    pen:       ['روی متن بکشید تا بنویسید؛ با انگشت، قلم یا ماوس.',
                'Draw over the text with finger, stylus or mouse.'],
    eraser:    ['روی قلم یا هایلایت بکشید تا پاک شود.',
                'Drag over pen strokes or highlights to erase them.']
  };
  var TOOL_LABELS = {
    read: ['خواندن', 'Read'], highlight: ['هایلایت', 'Highlight'],
    pen: ['قلم', 'Pen'], eraser: ['پاک‌کن', 'Eraser']
  };
  var supportsHighlightAPI = !!(window.CSS && CSS.highlights &&
    typeof window.Highlight === 'function');

  var state = {
    open: false, tool: 'read', color: 'yellow', width: 3,
    modId: null, highlights: [], strokes: [], history: [],
    drawing: null, erasing: null, eraserPos: null,
    lastPointerType: '', mouseDown: false, clearArmed: false
  };
  var paintedRanges = []; // [{hl, range}] for eraser hit-testing

  try {
    var savedSettings = JSON.parse(localStorage.getItem(LS_PREFIX + 'settings') || '{}');
    if (COLORS[savedSettings.color]) state.color = savedSettings.color;
    if (savedSettings.width) state.width = Math.min(8, Math.max(1.5, +savedSettings.width || 3));
    if (TOOL_LABELS[savedSettings.tool]) state.tool = savedSettings.tool;
    state.open = !!savedSettings.open;
  } catch (e) { /* settings are optional */ }

  /* ------------------------------------------------------------ UI build */
  function bi(fa, en) {
    return '<span class="lang-fa">' + fa + '</span><span class="lang-en">' + en + '</span>';
  }
  function icon(paths) {
    return '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" ' +
      'stroke="currentColor" stroke-width="2" stroke-linecap="round" ' +
      'stroke-linejoin="round" aria-hidden="true">' + paths + '</svg>';
  }
  var ICONS = {
    pen: icon('<path d="M17 3a2.8 2.8 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/>'),
    read: icon('<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'),
    highlight: icon('<path d="m9 11-6 6v3h9l3-3"/><path d="m22 12-4.6 4.6a2 2 0 0 1-2.8 0l-5.2-5.2a2 2 0 0 1 0-2.8L14 4"/>'),
    eraser: icon('<path d="m7 21-4.3-4.3a2.4 2.4 0 0 1 0-3.4l9.6-9.6a2.4 2.4 0 0 1 3.4 0l5.6 5.6a2.4 2.4 0 0 1 0 3.4L13 21"/><path d="M22 21H7"/><path d="m5 11 9 9"/>'),
    undo: icon('<path d="M3 7v6h6"/><path d="M21 17a9 9 0 0 0-15-6.7L3 13"/>'),
    clear: icon('<path d="M3 6h18"/><path d="M8 6V4h8v2"/><path d="M19 6l-1 14H6L5 6"/>'),
    close: icon('<path d="M18 6 6 18M6 6l12 12"/>')
  };

  var canvas = document.createElement('canvas');
  canvas.id = 'annotCanvas';
  canvas.setAttribute('aria-hidden', 'true');
  var ctx = canvas.getContext('2d');

  var fab = document.createElement('button');
  fab.type = 'button';
  fab.className = 'annot-fab';
  fab.setAttribute('aria-expanded', 'false');
  fab.setAttribute('aria-label',
    'حاشیه‌نویسی مطالعه: هایلایت، قلم، پاک‌کن / Study annotation: highlight, pen, eraser');
  fab.title = 'حاشیه‌نویسی مطالعه: هایلایت، قلم، پاک‌کن (Alt+A) / ' +
    'Study annotation: highlight, pen, eraser (Alt+A)';
  fab.innerHTML = '<span data-annot-fab-icon aria-hidden="true">' + ICONS.pen + '</span>' +
    '<span data-annot-fab-label>' + bi('حاشیه‌نویسی', 'Annotate') + '</span>';

  var bar = document.createElement('div');
  bar.className = 'annot-bar';
  bar.setAttribute('role', 'toolbar');
  bar.setAttribute('aria-label', 'ابزارهای حاشیه‌نویسی / Annotation tools');
  bar.hidden = true;
  bar.innerHTML =
    '<div class="annot-bar-row">' +
      '<button type="button" class="annot-tool" data-annot-tool="read" aria-pressed="true" title="خواندن (Alt+R) / Read (Alt+R)">' +
        ICONS.read + bi('خواندن', 'Read') + '</button>' +
      '<button type="button" class="annot-tool" data-annot-tool="highlight" aria-pressed="false" title="هایلایت متن (Alt+H) / Highlight text (Alt+H)">' +
        ICONS.highlight + bi('هایلایت', 'Highlight') + '</button>' +
      '<button type="button" class="annot-tool" data-annot-tool="pen" aria-pressed="false" title="قلم (Alt+P) / Pen (Alt+P)">' +
        ICONS.pen + bi('قلم', 'Pen') + '</button>' +
      '<button type="button" class="annot-tool" data-annot-tool="eraser" aria-pressed="false" title="پاک‌کن (Alt+E) / Eraser (Alt+E)">' +
        ICONS.eraser + bi('پاک‌کن', 'Eraser') + '</button>' +
      '<span class="annot-sep" aria-hidden="true"></span>' +
      '<button type="button" class="annot-action" data-annot-action="undo" disabled title="بازگردانی (Ctrl+Z) / Undo (Ctrl+Z)">' +
        ICONS.undo + bi('بازگردانی', 'Undo') + '</button>' +
      '<button type="button" class="annot-action" data-annot-action="clear" title="پاک‌کردن همهٔ حاشیه‌های این فصل / Clear this chapter’s annotations">' +
        ICONS.clear + '<span data-annot-clear-label>' + bi('پاک‌سازی فصل', 'Clear chapter') + '</span></button>' +
      '<button type="button" class="annot-action" data-annot-action="close" title="بستن پنل — ابزار فعال می‌ماند / Close panel (tool stays active)">' +
        ICONS.close + '</button>' +
    '</div>' +
    '<div class="annot-bar-row">' +
      Object.keys(COLORS).map(function (c) {
        return '<button type="button" class="annot-swatch" data-annot-color="' + c + '" ' +
          'style="--annot-swatch:' + COLORS[c].swatch + '" aria-pressed="' + (c === state.color) + '" ' +
          'title="رنگ / Colour: ' + c + '" aria-label="رنگ / Colour: ' + c + '"></button>';
      }).join('') +
      '<label class="annot-width">' + bi('ضخامت قلم', 'Pen width') +
        '<input type="range" data-annot-width min="1.5" max="8" step="0.5" value="' + state.width + '" ' +
        'aria-label="ضخامت قلم / Pen width"></label>' +
    '</div>' +
    '<div class="annot-status" data-annot-status aria-live="polite"></div>';

  var chip = document.createElement('button');
  chip.type = 'button';
  chip.className = 'annot-apply-chip';
  chip.hidden = true;
  chip.innerHTML = ICONS.highlight + bi('هایلایت کن', 'Highlight');

  document.body.appendChild(canvas);
  document.body.appendChild(fab);
  document.body.appendChild(bar);
  document.body.appendChild(chip);

  var fabIcon = fab.querySelector('[data-annot-fab-icon]');
  var fabLabel = fab.querySelector('[data-annot-fab-label]');
  var statusEl = bar.querySelector('[data-annot-status]');
  var undoBtn = bar.querySelector('[data-annot-action="undo"]');
  var clearBtn = bar.querySelector('[data-annot-action="clear"]');
  var clearLabel = bar.querySelector('[data-annot-clear-label]');

  function isEn() { return document.documentElement.getAttribute('data-lang-mode') === 'en'; }
  function updateStatus(extra) {
    var hint = HINTS[state.tool][isEn() ? 1 : 0];
    var counts = isEn()
      ? state.highlights.length + ' highlights • ' + state.strokes.length + ' pen strokes (saved on this device)'
      : state.highlights.length + ' هایلایت • ' + state.strokes.length + ' قلم (روی همین دستگاه ذخیره می‌شود)';
    statusEl.textContent = (extra ? extra + ' — ' : '') + hint + ' ' + counts;
    undoBtn.disabled = !state.history.length;
  }

  /* -------------------------------------------------------- persistence */
  function currentModId() {
    if (document.body.classList.contains('on-home')) return null;
    var m = String(location.hash || '').match(/^#?(mod\d+)/i);
    return m ? 'mod' + parseInt(m[1].replace(/\D/g, ''), 10) : null;
  }
  function loadStore(modId) {
    state.modId = modId;
    state.highlights = []; state.strokes = []; state.history = [];
    if (!modId) return;
    try {
      var raw = JSON.parse(localStorage.getItem(LS_PREFIX + modId) || 'null');
      if (raw && Array.isArray(raw.highlights)) state.highlights = raw.highlights;
      if (raw && Array.isArray(raw.strokes)) state.strokes = raw.strokes;
    } catch (e) { /* corrupted entry: start clean rather than break reading */ }
  }
  var saveTimer = null;
  function saveStore(immediate) {
    if (!state.modId) return;
    var write = function () {
      saveTimer = null;
      try {
        localStorage.setItem(LS_PREFIX + state.modId, JSON.stringify({
          v: 1, highlights: state.highlights, strokes: state.strokes
        }));
      } catch (e) {
        updateStatus(isEn() ? 'Storage is full; annotations could not be saved'
                            : 'حافظهٔ مرورگر پر است؛ حاشیه‌ها ذخیره نشد');
      }
    };
    if (immediate) { clearTimeout(saveTimer); write(); }
    else { clearTimeout(saveTimer); saveTimer = setTimeout(write, 250); }
  }
  function saveSettings() {
    try {
      localStorage.setItem(LS_PREFIX + 'settings', JSON.stringify({
        color: state.color, width: state.width,
        tool: state.tool, open: state.open
      }));
    } catch (e) { /* optional */ }
  }
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') saveStore(true);
  });
  window.addEventListener('beforeunload', function () { saveStore(true); });

  function uid() {
    return Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  }

  /* ------------------------------------------------------- text anchors */
  /* Index of the chapter's prose text nodes (both languages are in the DOM;
     the hidden one is counted consistently, so offsets are stable across
     FA/EN/bilingual switches). */
  function buildTextIndex() {
    var nodes = [], starts = [], text = '';
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (node) {
        if (!node.nodeValue) return NodeFilter.FILTER_REJECT;
        var p = node.parentElement;
        if (!p || p.closest(EXCLUDE_SEL)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var n;
    while ((n = walker.nextNode())) {
      starts.push(text.length);
      nodes.push(n);
      text += n.nodeValue;
    }
    return { nodes: nodes, starts: starts, text: text };
  }
  function offsetOfPoint(index, container, offset) {
    var bp = document.createRange();
    try { bp.setStart(container, offset); } catch (e) { return -1; }
    bp.collapse(true);
    for (var i = 0; i < index.nodes.length; i++) {
      var node = index.nodes[i];
      if (node === container) return index.starts[i] + offset;
      /* comparePoint: 1 = the node start lies after the boundary point */
      if (bp.comparePoint(node, 0) === 1) return index.starts[i];
    }
    return index.text.length;
  }
  function rangeFromOffsets(index, start, end) {
    function locate(pos) {
      for (var i = index.nodes.length - 1; i >= 0; i--) {
        if (pos >= index.starts[i]) {
          return { node: index.nodes[i],
                   offset: Math.min(pos - index.starts[i], index.nodes[i].nodeValue.length) };
        }
      }
      return index.nodes.length ? { node: index.nodes[0], offset: 0 } : null;
    }
    var a = locate(start), b = locate(end);
    if (!a || !b) return null;
    var range = document.createRange();
    try { range.setStart(a.node, a.offset); range.setEnd(b.node, b.offset); }
    catch (e) { return null; }
    return range;
  }
  function sectionIdOf(node) {
    var el = node && node.nodeType === 1 ? node : (node && node.parentElement);
    var sec = el && el.closest ? el.closest(SECTION_SEL) : null;
    return (sec && root.contains(sec) && sec.id) ? sec.id : 'atlasMain';
  }

  function paintHighlights() {
    paintedRanges = [];
    if (!state.highlights.length) {
      if (supportsHighlightAPI) {
        Object.keys(COLORS).forEach(function (c) { CSS.highlights.delete('annot-' + c); });
      } else unwrapMarks();
      return;
    }
    if (!supportsHighlightAPI) unwrapMarks();
    var index = buildTextIndex();
    if (!index.nodes.length) return;
    var byColor = {};
    state.highlights.forEach(function (hl) {
      var start = hl.start, end = hl.end;
      if (index.text.slice(start, end) !== hl.quote) {
        /* Chapter text shifted since saving: re-find by quote, preferring
           the occurrence nearest the stored offset. */
        var best = -1, from = 0, at;
        while ((at = index.text.indexOf(hl.quote, from)) !== -1) {
          if (best === -1 || Math.abs(at - start) < Math.abs(best - start)) best = at;
          from = at + 1;
        }
        if (best === -1) return; /* text is gone; keep the record, skip paint */
        start = best; end = best + hl.quote.length;
        hl.start = start; hl.end = end;
      }
      var range = rangeFromOffsets(index, start, end);
      if (!range) return;
      paintedRanges.push({ hl: hl, range: range });
      (byColor[hl.color] = byColor[hl.color] || []).push(range);
    });
    if (supportsHighlightAPI) {
      Object.keys(COLORS).forEach(function (c) {
        if (byColor[c] && byColor[c].length) {
          var h = new Highlight();
          byColor[c].forEach(function (r) { h.add(r); });
          CSS.highlights.set('annot-' + c, h);
        } else CSS.highlights.delete('annot-' + c);
      });
    } else {
      /* Fallback: wrap in <mark>, last highlight first so earlier offsets
         stay valid; overlapping/cross-element ranges are skipped. */
      paintedRanges.slice().sort(function (a, b) { return b.hl.start - a.hl.start; })
        .forEach(function (pr) {
          var mark = document.createElement('mark');
          mark.className = 'annot-mark';
          mark.dataset.annotColor = pr.hl.color;
          mark.dataset.annotId = pr.hl.id;
          try {
            pr.range.surroundContents(mark);
            var r = document.createRange();
            r.selectNodeContents(mark);
            pr.range = r;
          } catch (e) { /* overlap across elements: not paintable here */ }
        });
    }
  }
  function unwrapMarks() {
    root.querySelectorAll('.annot-mark').forEach(function (mark) {
      var p = mark.parentNode;
      if (!p) return;
      p.replaceChild(document.createTextNode(mark.textContent), mark);
      p.normalize();
    });
  }

  function applyHighlightFromSelection() {
    var sel = window.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) return false;
    var range = sel.getRangeAt(0);
    if (!root.contains(range.commonAncestorContainer)) return false;
    var index = buildTextIndex();
    var start = offsetOfPoint(index, range.startContainer, range.startOffset);
    var end = offsetOfPoint(index, range.endContainer, range.endOffset);
    if (start < 0 || end <= start) return false;
    var quote = index.text.slice(start, end);
    var lead = quote.length - quote.replace(/^\s+/, '').length;
    var trail = quote.length - quote.replace(/\s+$/, '').length;
    start += lead; end -= trail; quote = index.text.slice(start, end);
    if (!quote.trim()) return false;
    var dupe = state.highlights.some(function (h) {
      return h.start === start && h.end === end && h.color === state.color;
    });
    sel.removeAllRanges();
    chip.hidden = true;
    if (dupe) { updateStatus(); return true; }
    var hl = {
      id: uid(), sec: sectionIdOf(range.startContainer),
      start: start, end: end, quote: quote, color: state.color, ts: Date.now()
    };
    state.highlights.push(hl);
    state.history.push({ kind: 'add-highlight', id: hl.id });
    saveStore();
    paintHighlights();
    updateStatus();
    return true;
  }

  /* ------------------------------------------------------------- pen */
  /* Stroke points: x = fraction of the reading column width,
     y = fraction of the anchor section's height. Both survive resize,
     rotation and font-size changes far better than raw pixels. */
  function sectionAtPoint(clientX, clientY) {
    var secs = root.querySelectorAll(SECTION_SEL);
    var best = null;
    for (var i = 0; i < secs.length; i++) {
      var r = secs[i].getBoundingClientRect();
      if (clientX >= r.left && clientX <= r.right &&
          clientY >= r.top && clientY <= r.bottom) {
        if (!best || r.height < best.rect.height) best = { el: secs[i], rect: r };
      }
    }
    return best;
  }
  function toStrokePoint(clientX, clientY, secEl, secRect) {
    var mainRect = root.getBoundingClientRect();
    return [
      Math.round(((clientX - mainRect.left) / Math.max(1, mainRect.width)) * 10000) / 10000,
      Math.round(((clientY - secRect.top) / Math.max(1, secRect.height)) * 100000) / 100000
    ];
  }
  function strokeScreenPoints(stroke, mainRect, secRects) {
    var secRect = secRects[stroke.sec];
    if (!secRect) {
      var el = stroke.sec === 'atlasMain' ? root : document.getElementById(stroke.sec);
      secRect = (el && root.contains(el)) ? el.getBoundingClientRect() : mainRect;
      secRects[stroke.sec] = secRect;
    }
    return stroke.pts.map(function (p) {
      return [mainRect.left + p[0] * mainRect.width,
              secRect.top + p[1] * secRect.height];
    });
  }

  var redrawQueued = false;
  function queueRedraw() {
    if (redrawQueued) return;
    redrawQueued = true;
    requestAnimationFrame(function () { redrawQueued = false; drawStrokes(); });
  }
  function drawStrokes() {
    var w = window.innerWidth, h = window.innerHeight;
    ctx.clearRect(0, 0, w, h);
    if (!state.strokes.length && !state.eraserPos) return;
    var mainRect = root.getBoundingClientRect();
    var secRects = {};
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    state.strokes.forEach(function (stroke) {
      var pts = strokeScreenPoints(stroke, mainRect, secRects);
      if (!pts.length) return;
      var minY = Infinity, maxY = -Infinity;
      pts.forEach(function (p) { minY = Math.min(minY, p[1]); maxY = Math.max(maxY, p[1]); });
      if (maxY < -40 || minY > h + 40) return; /* off-screen: skip */
      ctx.strokeStyle = COLORS[stroke.color] ? COLORS[stroke.color].pen
        : (/^#[0-9a-f]{6}$/i.test(stroke.color || '') ? stroke.color : COLORS.yellow.pen);
      ctx.fillStyle = ctx.strokeStyle;
      ctx.lineWidth = stroke.width || 3;
      if (pts.length === 1) {
        ctx.beginPath();
        ctx.arc(pts[0][0], pts[0][1], ctx.lineWidth / 2, 0, Math.PI * 2);
        ctx.fill();
        return;
      }
      ctx.beginPath();
      ctx.moveTo(pts[0][0], pts[0][1]);
      for (var i = 1; i < pts.length - 1; i++) {
        var mx = (pts[i][0] + pts[i + 1][0]) / 2;
        var my = (pts[i][1] + pts[i + 1][1]) / 2;
        ctx.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
      }
      ctx.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);
      ctx.stroke();
    });
    if (state.eraserPos && state.tool === 'eraser') {
      ctx.beginPath();
      ctx.arc(state.eraserPos[0], state.eraserPos[1], 14, 0, Math.PI * 2);
      ctx.strokeStyle = 'rgba(185, 28, 28, 0.75)';
      ctx.lineWidth = 1.5;
      ctx.setLineDash([4, 3]);
      ctx.stroke();
      ctx.setLineDash([]);
    }
  }
  function resizeCanvas() {
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.round(window.innerWidth * dpr);
    canvas.height = Math.round(window.innerHeight * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    queueRedraw();
  }

  function distToSegment(px, py, a, b) {
    var dx = b[0] - a[0], dy = b[1] - a[1];
    var len2 = dx * dx + dy * dy;
    var t = len2 ? ((px - a[0]) * dx + (py - a[1]) * dy) / len2 : 0;
    t = Math.max(0, Math.min(1, t));
    var cx = a[0] + t * dx, cy = a[1] + t * dy;
    return Math.hypot(px - cx, py - cy);
  }
  function eraseAt(clientX, clientY) {
    var mainRect = root.getBoundingClientRect();
    var secRects = {};
    var removedStrokes = [], removedHighlights = [];
    state.strokes = state.strokes.filter(function (stroke) {
      var pts = strokeScreenPoints(stroke, mainRect, secRects);
      var hit = pts.length === 1
        ? Math.hypot(clientX - pts[0][0], clientY - pts[0][1]) <= 14
        : pts.some(function (p, i) {
            return i > 0 && distToSegment(clientX, clientY, pts[i - 1], p) <= 14;
          });
      if (hit) removedStrokes.push(stroke);
      return !hit;
    });
    paintedRanges.forEach(function (pr) {
      var rects = pr.range.getClientRects();
      for (var i = 0; i < rects.length; i++) {
        var r = rects[i];
        if (clientX >= r.left - 3 && clientX <= r.right + 3 &&
            clientY >= r.top - 3 && clientY <= r.bottom + 3) {
          removedHighlights.push(pr.hl);
          break;
        }
      }
    });
    if (removedHighlights.length) {
      var ids = {};
      removedHighlights.forEach(function (h) { ids[h.id] = true; });
      state.highlights = state.highlights.filter(function (h) { return !ids[h.id]; });
      paintHighlights();
    }
    if (removedStrokes.length || removedHighlights.length) {
      if (state.erasing) {
        state.erasing.strokes.push.apply(state.erasing.strokes, removedStrokes);
        state.erasing.highlights.push.apply(state.erasing.highlights, removedHighlights);
      }
      saveStore();
      updateStatus();
    }
    queueRedraw();
  }

  canvas.addEventListener('pointerdown', function (e) {
    if (!e.isPrimary || (e.pointerType === 'mouse' && e.button !== 0)) return;
    if (state.tool !== 'pen' && state.tool !== 'eraser') return;
    var mainRect = root.getBoundingClientRect();
    if (e.clientX < mainRect.left || e.clientX > mainRect.right) return;
    e.preventDefault();
    try { canvas.setPointerCapture(e.pointerId); } catch (err) { /* noop */ }
    if (state.tool === 'eraser') {
      state.erasing = { strokes: [], highlights: [] };
      state.eraserPos = [e.clientX, e.clientY];
      eraseAt(e.clientX, e.clientY);
      return;
    }
    var found = sectionAtPoint(e.clientX, e.clientY);
    var secEl = found ? found.el : root;
    var secRect = found ? found.rect : mainRect;
    var stroke = {
      id: uid(), sec: secEl.id || 'atlasMain', color: state.color,
      width: state.width, pts: [toStrokePoint(e.clientX, e.clientY, secEl, secRect)],
      ts: Date.now()
    };
    state.strokes.push(stroke);
    /* Live-drawing metadata stays off the stroke object so the stored
       record is always plain JSON. */
    state.drawing = { stroke: stroke, secEl: secEl, last: [e.clientX, e.clientY] };
    queueRedraw();
  });
  canvas.addEventListener('pointermove', function (e) {
    if (state.tool === 'eraser') {
      state.eraserPos = [e.clientX, e.clientY];
      if (state.erasing && e.isPrimary) eraseAt(e.clientX, e.clientY);
      else queueRedraw();
      return;
    }
    var drawing = state.drawing;
    if (!drawing || !e.isPrimary) return;
    e.preventDefault();
    var events = (e.getCoalescedEvents && e.getCoalescedEvents()) || [e];
    var secRect = drawing.secEl.getBoundingClientRect();
    events.forEach(function (ev) {
      if (Math.hypot(ev.clientX - drawing.last[0], ev.clientY - drawing.last[1]) < 2) return;
      if (drawing.stroke.pts.length >= 2000) return;
      drawing.stroke.pts.push(toStrokePoint(ev.clientX, ev.clientY, drawing.secEl, secRect));
      drawing.last = [ev.clientX, ev.clientY];
    });
    queueRedraw();
  });
  function endPointer(e) {
    if (state.drawing) {
      var stroke = state.drawing.stroke;
      state.drawing = null;
      state.history.push({ kind: 'add-stroke', id: stroke.id });
      saveStore();
      updateStatus();
      queueRedraw();
    }
    if (state.erasing) {
      if (state.erasing.strokes.length || state.erasing.highlights.length) {
        state.history.push({ kind: 'erase',
          strokes: state.erasing.strokes, highlights: state.erasing.highlights });
        saveStore(true);
        updateStatus();
      }
      state.erasing = null;
    }
  }
  canvas.addEventListener('pointerup', endPointer);
  canvas.addEventListener('pointercancel', endPointer);
  canvas.addEventListener('pointerleave', function () {
    if (!state.erasing) { state.eraserPos = null; queueRedraw(); }
  });

  /* ------------------------------------------------------------ tools */
  /* The floating button doubles as the persistent mini indicator: with
     the panel closed and a tool active it shows that tool's icon + name
     (and stays highlighted); tapping it reopens the panel. With the read
     tool it is the plain «حاشیه‌نویسی / Annotate» opener. */
  function syncFab() {
    var active = state.tool !== 'read';
    fab.classList.toggle('is-tool-active', active);
    fabIcon.innerHTML = ICONS[state.tool];
    fabLabel.innerHTML = active
      ? bi(TOOL_LABELS[state.tool][0] + ' فعال', TOOL_LABELS[state.tool][1] + ' active')
      : bi('حاشیه‌نویسی', 'Annotate');
    fab.setAttribute('aria-label', active
      ? 'ابزار ' + TOOL_LABELS[state.tool][0] + ' فعال است؛ برای باز کردن پنل حاشیه‌نویسی بزنید / ' +
        TOOL_LABELS[state.tool][1] + ' tool is active; tap to open the annotation panel'
      : 'حاشیه‌نویسی مطالعه: هایلایت، قلم، پاک‌کن / Study annotation: highlight, pen, eraser');
  }
  function setTool(tool) {
    if (!TOOL_LABELS[tool]) return;
    state.tool = tool;
    bar.querySelectorAll('[data-annot-tool]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.dataset.annotTool === tool));
    });
    document.body.classList.toggle('annot-pen-active', tool === 'pen');
    document.body.classList.toggle('annot-eraser-active', tool === 'eraser');
    if (tool !== 'highlight') chip.hidden = true;
    if (tool !== 'eraser') state.eraserPos = null;
    syncFab();
    saveSettings();
    updateStatus();
    queueRedraw();
  }
  /* Closing the panel NEVER resets the tool (v8 fix): pen / eraser /
     highlight remain active and usable with the panel closed, drawings
     and highlights stay put, and the mini indicator shows the tool. */
  function setOpen(open) {
    state.open = open;
    bar.hidden = !open;
    fab.setAttribute('aria-expanded', String(open));
    saveSettings();
    updateStatus();
    queueRedraw();
  }
  fab.addEventListener('click', function () { setOpen(!state.open); });
  bar.addEventListener('click', function (e) {
    var toolBtn = e.target.closest('[data-annot-tool]');
    if (toolBtn) { setTool(toolBtn.dataset.annotTool); return; }
    var swatch = e.target.closest('[data-annot-color]');
    if (swatch) {
      state.color = swatch.dataset.annotColor;
      bar.querySelectorAll('[data-annot-color]').forEach(function (b) {
        b.setAttribute('aria-pressed', String(b === swatch));
      });
      saveSettings();
      return;
    }
    var actionBtn = e.target.closest('[data-annot-action]');
    if (!actionBtn) return;
    var action = actionBtn.dataset.annotAction;
    if (action === 'close') setOpen(false);
    else if (action === 'undo') undo();
    else if (action === 'clear') clearChapter();
  });
  bar.querySelector('[data-annot-width]').addEventListener('input', function (e) {
    state.width = +e.target.value || 3;
    saveSettings();
  });
  function undo() {
    var entry = state.history.pop();
    if (!entry) return;
    if (entry.kind === 'add-highlight') {
      state.highlights = state.highlights.filter(function (h) { return h.id !== entry.id; });
    } else if (entry.kind === 'add-stroke') {
      state.strokes = state.strokes.filter(function (s) { return s.id !== entry.id; });
    } else if (entry.kind === 'erase') {
      state.strokes.push.apply(state.strokes, entry.strokes);
      state.highlights.push.apply(state.highlights, entry.highlights);
    } else if (entry.kind === 'clear') {
      state.highlights = entry.highlights;
      state.strokes = entry.strokes;
    }
    saveStore();
    paintHighlights();
    queueRedraw();
    updateStatus();
  }
  var clearTimer = null;
  function clearChapter() {
    if (!state.highlights.length && !state.strokes.length) return;
    if (!state.clearArmed) {
      state.clearArmed = true;
      clearBtn.classList.add('is-confirm');
      clearLabel.innerHTML = bi('مطمئنید؟ پاک شود', 'Sure? Clear all');
      clearTimeout(clearTimer);
      clearTimer = setTimeout(resetClear, 3500);
      return;
    }
    resetClear();
    state.history.push({ kind: 'clear',
      highlights: state.highlights, strokes: state.strokes });
    state.highlights = []; state.strokes = [];
    saveStore(true);
    paintHighlights();
    queueRedraw();
    updateStatus();
  }
  function resetClear() {
    state.clearArmed = false;
    clearBtn.classList.remove('is-confirm');
    clearLabel.innerHTML = bi('پاک‌سازی فصل', 'Clear chapter');
  }

  /* Selection → highlight. Mouse: apply on release. Touch/stylus/keyboard:
     show the apply chip so native selection handles stay usable. */
  document.addEventListener('pointerdown', function (e) {
    state.lastPointerType = e.pointerType || '';
    if (e.pointerType === 'mouse') state.mouseDown = true;
  }, true);
  document.addEventListener('pointerup', function (e) {
    if (e.pointerType === 'mouse') state.mouseDown = false;
    if (state.tool !== 'highlight' || e.pointerType !== 'mouse') return;
    if (bar.contains(e.target) || fab.contains(e.target)) return;
    setTimeout(applyHighlightFromSelection, 0);
  }, true);
  var selTimer = null;
  document.addEventListener('selectionchange', function () {
    if (state.tool !== 'highlight') { chip.hidden = true; return; }
    clearTimeout(selTimer);
    selTimer = setTimeout(function () {
      var sel = window.getSelection();
      var usable = sel && !sel.isCollapsed && sel.rangeCount &&
        root.contains(sel.getRangeAt(0).commonAncestorContainer) &&
        sel.toString().trim().length > 0;
      chip.hidden = !(usable && !state.mouseDown);
    }, 80);
  });
  chip.addEventListener('click', applyHighlightFromSelection);
  document.addEventListener('keydown', function (e) {
    var ae = document.activeElement;
    var typing = ae && (/INPUT|TEXTAREA|SELECT/.test(ae.tagName) || ae.isContentEditable);
    /* Esc closes the panel; the active tool stays active (v8). */
    if (e.key === 'Escape' && state.open) { setOpen(false); return; }
    if (typing || document.body.classList.contains('on-home')) return;
    if ((e.ctrlKey || e.metaKey) && !e.altKey && e.key.toLowerCase() === 'z') {
      if (state.history.length) { e.preventDefault(); undo(); }
      return;
    }
    /* Alt+A panel, Alt+R/H/P/E tools. Alt combos avoid clashing with
       typing, the flashcards keys (S / 1-4 / arrows) and browser keys;
       e.code keeps them working on a Persian keyboard layout too. */
    if (e.altKey && !e.ctrlKey && !e.metaKey) {
      var byCode = { KeyA: 'panel', KeyR: 'read', KeyH: 'highlight',
                     KeyP: 'pen', KeyE: 'eraser' };
      var action = byCode[e.code];
      if (!action) return;
      e.preventDefault();
      if (action === 'panel') setOpen(!state.open);
      else setTool(action);
    }
  });

  /* ------------------------------------------- chapter / layout changes */
  var syncTimer = null;
  function syncChapter() {
    var modId = currentModId();
    if (modId !== state.modId) {
      saveStore(true);
      loadStore(modId);
      resetClear();
      maybeMigrate();
      if (!modId && state.open) setOpen(false); /* tool itself is kept */
    }
    paintHighlights();
    queueRedraw();
    updateStatus();
    /* MathJax / images may settle a moment after render and shift text
       nodes; one delayed repaint keeps anchors honest. */
    setTimeout(function () { paintHighlights(); queueRedraw(); }, 900);
  }
  function queueSync() {
    clearTimeout(syncTimer);
    syncTimer = setTimeout(syncChapter, 160);
  }
  ['atlasContent', 'summaryGridContainer', 'quizList', 'youtubeGridContainer']
    .forEach(function (id) {
      var el = document.getElementById(id);
      if (el) new MutationObserver(queueSync).observe(el, { childList: true });
    });
  new MutationObserver(queueSync).observe(document.body,
    { attributes: true, attributeFilter: ['class'] });
  new MutationObserver(function () { queueRedraw(); queueSync(); })
    .observe(document.documentElement,
      { attributes: true, attributeFilter: ['data-lang-mode', 'data-theme', 'style', 'dir'] });
  window.addEventListener('hashchange', queueSync);
  window.addEventListener('popstate', queueSync);
  window.addEventListener('scroll', queueRedraw, { passive: true });
  window.addEventListener('resize', resizeCanvas);
  if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', resizeCanvas);
  }
  if (window.ResizeObserver) new ResizeObserver(queueRedraw).observe(root);

  /* One-time migration of the removed app.js study toolbar's pen strokes
     (IndexedDB / localStorage key bact_public_pen_<modId>, SVG path "d" in
     atlasMain pixel coordinates) into this layer's vector model, anchored
     to the whole reading column. The legacy key is left untouched, and a
     per-chapter flag prevents re-importing after the user erases them. */
  var LEGACY_PEN_COLORS = { yellow: '#eab308', mint: '#34d399', emerald: '#10b981',
    sky: '#0284c7', blue: '#2563eb', violet: '#7c3aed', pink: '#db2777',
    orange: '#ea580c', rose: '#e8ac83', crimson: '#dc2626', ink: '#1e293b' };
  function migrateLegacyPenStrokes(modId) {
    if (!modId) return;
    var flag = LS_PREFIX + 'legacy_pen_migrated_' + modId;
    try { if (localStorage.getItem(flag)) return; } catch (e) { return; }
    var finish = function (legacy) {
      try { localStorage.setItem(flag, '1'); } catch (e) { /* optional */ }
      if (!Array.isArray(legacy) || !legacy.length || state.modId !== modId) return;
      var rect = root.getBoundingClientRect();
      var w = Math.max(1, rect.width), h = Math.max(1, rect.height);
      var added = 0;
      legacy.forEach(function (st) {
        var pts = [];
        var re = /[ML]\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g, m;
        while ((m = re.exec((st && st.d) || '')) && pts.length < 2000) {
          pts.push([Math.round((+m[1] / w) * 10000) / 10000,
                    Math.round((+m[2] / h) * 100000) / 100000]);
        }
        if (!pts.length) return;
        state.strokes.push({
          id: uid(), sec: 'atlasMain',
          color: LEGACY_PEN_COLORS[st.color] ||
            (/^#[0-9a-f]{6}$/i.test(st.color || '') ? st.color : 'yellow'),
          width: Math.min(8, Math.max(1.5, +st.size || 2.5)),
          pts: pts, ts: Date.now()
        });
        added++;
      });
      if (added) { saveStore(true); queueRedraw(); updateStatus(); }
    };
    var key = (window.PORTAL_STORAGE_PREFIX || 'bact_portal_v1_') + 'pen_' + modId;
    var fromLocal = null;
    try { fromLocal = JSON.parse(localStorage.getItem(key) || 'null'); } catch (e) { /* none */ }
    if (Array.isArray(fromLocal) && fromLocal.length) { finish(fromLocal); return; }
    if (!window.indexedDB) { finish(null); return; }
    try {
      var req = indexedDB.open('bact_portal_store', 1);
      req.onsuccess = function () {
        try {
          var get = req.result.transaction('kv', 'readonly')
            .objectStore('kv').get(key);
          get.onsuccess = function () { finish(get.result || null); };
          get.onerror = function () { finish(null); };
        } catch (e) { finish(null); }
      };
      req.onerror = function () { finish(null); };
    } catch (e) { finish(null); }
  }
  var lastMigratedMod = null;
  function maybeMigrate() {
    if (state.modId && state.modId !== lastMigratedMod) {
      lastMigratedMod = state.modId;
      migrateLegacyPenStrokes(state.modId);
    }
  }
  new MutationObserver(maybeMigrate).observe(document.body,
    { attributes: true, attributeFilter: ['class'] });
  window.addEventListener('hashchange', maybeMigrate);

  resizeCanvas();
  loadStore(currentModId());
  /* Restore the persisted tool + panel state (v8): a reload mid-study
     comes back with the same tool active, panel as it was left. */
  setTool(state.tool);
  setOpen(state.open && !!state.modId);
  maybeMigrate();
  paintHighlights();
  updateStatus();
  setTimeout(syncChapter, 600);

  /* Small public surface for integration / automated checks. */
  window.BactAnnotation = {
    open: function () { setOpen(true); },
    close: function () { setOpen(false); },
    setTool: setTool,
    undo: undo,
    clearChapter: clearChapter,
    getState: function () {
      return {
        modId: state.modId, tool: state.tool, open: state.open,
        color: state.color, width: state.width,
        highlights: state.highlights.length, strokes: state.strokes.length,
        highlightAPI: supportsHighlightAPI
      };
    }
  };
})();
