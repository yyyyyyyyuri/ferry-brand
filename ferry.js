/* ferry.js v2: behaviour for ferry.css
   https://brand.deployferry.io/ferry.js
   Motion presets and timings from FerryMotion.tsx, the lift from the website's Lift hover, overlays from FerryUI.tsx.
   No dependencies. Load it at the end of <body>, or with defer. Everything is opt-in by class or data attribute. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  var reduce = matchMedia("(prefers-reduced-motion: reduce)");
  var EASE = "cubic-bezier(.22,1,.36,1)", DURATION = 0.9, STAGGER = 0.1, LINE_STEP = 0.09;
  var $$ = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  var on = function (el, ev, fn, opt) { el.addEventListener(ev, fn, opt); };
  var Ferry = window.Ferry = window.Ferry || {};

  /* ---------- motion ---------- */
  if (!reduce.matches) root.classList.add("ferry-motion");
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); play(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px" }) : null;

  function splitLines(el) {
    if (el.dataset.split) return;
    var text = el.textContent.trim().split(/\s+/);
    el.textContent = "";
    var words = text.map(function (w, i) { var s = doc.createElement("span"); s.textContent = w + (i < text.length - 1 ? " " : ""); el.appendChild(s); return s; });
    var lines = [], top = null;
    words.forEach(function (w) { if (w.offsetTop !== top) { lines.push([]); top = w.offsetTop; } lines[lines.length - 1].push(w.textContent); });
    el.textContent = "";
    lines.forEach(function (l, i) {
      var outer = doc.createElement("span"); outer.className = "ferry-line"; outer.dataset.motion = "mask";
      outer.style.setProperty("--delay", (parseFloat(el.style.getPropertyValue("--delay")) || 0) + i * LINE_STEP + "s");
      outer.textContent = l.join("");
      el.appendChild(outer);
    });
    el.dataset.split = "1";
  }
  function prepare(el) {
    var kind = el.dataset.motion;
    if (kind === "stagger") {
      Array.prototype.forEach.call(el.children, function (c, i) {
        if (!c.dataset.motion) c.dataset.motion = /^H[12]$/.test(c.tagName) ? "mask" : "rise";
        c.style.setProperty("--delay", ((parseFloat(el.dataset.delay) || 0) + i * STAGGER) + "s");
        c.dataset.child = "1";
      });
    }
    if (kind === "lines") splitLines(el);
    if (kind === "draw" && !el.querySelector(":scope > .ferry-draw-rect")) {
      if (getComputedStyle(el).position === "static") el.style.position = "relative";
      el.insertAdjacentHTML("beforeend", '<svg class="ferry-draw-rect" aria-hidden="true"><rect x=".5" y=".5" width="calc(100% - 1px)" height="calc(100% - 1px)" rx="4" pathLength="1"/></svg>');
      var r = el.querySelector(":scope > .ferry-draw-rect rect"), b = el.getBoundingClientRect();
      r.setAttribute("width", Math.max(0, b.width - 1)); r.setAttribute("height", Math.max(0, b.height - 1));
    }
    if (el.dataset.delay && kind !== "stagger") el.style.setProperty("--delay", el.dataset.delay + "s");
  }
  function play(el) {
    el.classList.add("is-in");
    var kind = el.dataset.motion;
    if (kind === "stagger" || kind === "lines") $$(":scope > [data-motion]", el).forEach(function (c) { if (kind === "lines" || innerWidth >= 1200 || !io) c.classList.add("is-in"); });
  }
  function watch(scope) {
    $$("[data-motion]", scope).forEach(function (el) {
      if (el.dataset.child || el.classList.contains("ferry-line")) return;
      prepare(el);
      if (reduce.matches || !io) { play(el); $$("[data-motion]", el).forEach(function (c) { c.classList.add("is-in"); }); return; }
      io.observe(el);
      if (el.dataset.motion === "stagger" && innerWidth < 1200) $$(":scope > [data-motion]", el).forEach(function (c) { io.observe(c); });
    });
  }
  Ferry.motion = {
    watch: watch,
    replay: function (el) {
      var all = [el].concat($$("[data-motion]", el));
      all.forEach(function (x) { x.classList.remove("is-in"); x.style.transition = "none"; });
      void el.offsetWidth;
      all.forEach(function (x) { x.style.transition = ""; });
      requestAnimationFrame(function () { requestAnimationFrame(function () { play(el); $$("[data-motion]", el).forEach(function (c) { c.classList.add("is-in"); }); }); });
    }
  };

  /* ---------- lift: 4px rise over a grainy shadow, terracotta on light, sage on dark ---------- */
  var SVGNS = "http://www.w3.org/2000/svg", liftDefs = null, liftId = 0;
  function luminance(el) {
    for (var n = el.parentElement; n; n = n.parentElement) {
      var m = getComputedStyle(n).backgroundColor.match(/[\d.]+/g);
      if (m && (m[3] === undefined || +m[3] > 0.5)) return (0.2126 * m[0] + 0.7152 * m[1] + 0.0722 * m[2]) / 255;
    }
    return 1;
  }
  function liftFilter(el) {
    if (!liftDefs) {
      var svg = doc.createElementNS(SVGNS, "svg");
      svg.setAttribute("aria-hidden", "true"); svg.setAttribute("width", "0"); svg.setAttribute("height", "0");
      svg.style.position = "absolute";
      liftDefs = doc.createElementNS(SVGNS, "defs"); svg.appendChild(liftDefs); doc.body.appendChild(svg);
    }
    var id = "ferry-lift-" + (++liftId);
    var f = doc.createElementNS(SVGNS, "filter");
    f.setAttribute("id", id); f.setAttribute("x", "-20%"); f.setAttribute("y", "-20%"); f.setAttribute("width", "140%"); f.setAttribute("height", "160%");
    f.setAttribute("color-interpolation-filters", "sRGB");
    f.innerHTML =
      '<feGaussianBlur in="SourceAlpha" stdDeviation="8" result="b"/>' +
      '<feOffset in="b" dy="6" result="o"/>' +
      '<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="4" result="n"/>' +
      '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.9 0 0 0 -0.45" result="na"/>' +
      '<feComposite in="o" in2="na" operator="in" result="g"/>' +
      '<feFlood flood-color="rgb(148,99,74)" flood-opacity="0" result="c"/>' +
      '<feComposite in="c" in2="g" operator="in" result="s"/>' +
      '<feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge>';
    liftDefs.appendChild(f);
    return { id: id, blur: f.querySelector("feGaussianBlur"), off: f.querySelector("feOffset"), flood: f.querySelector("feFlood"), t: 0, raf: 0 };
  }
  function lift(el) {
    if (el.dataset.lift) return; el.dataset.lift = "1";
    var L = null;
    function to(target, ms) {
      if (reduce.matches) return;
      if (!L) L = liftFilter(el);
      var dark = luminance(el) < 0.45;
      L.flood.setAttribute("flood-color", dark ? "rgb(168,186,163)" : "rgb(148,99,74)");
      el.style.filter = "url(#" + L.id + ")";
      cancelAnimationFrame(L.raf);
      var from = L.t, start = performance.now();
      (function step(now) {
        var p = Math.min(1, (now - start) / ms), e = 1 - Math.pow(1 - p, 3);
        L.t = from + (target - from) * e;
        L.blur.setAttribute("stdDeviation", 8 + 8 * L.t);
        L.off.setAttribute("dy", 6 + 10 * L.t);
        L.flood.setAttribute("flood-opacity", 0.42 * L.t);
        if (p < 1) L.raf = requestAnimationFrame(step);
        else if (L.t === 0) el.style.filter = "";
      })(start);
    }
    on(el, "pointerenter", function () { to(1, 450); });
    on(el, "pointerleave", function () { to(0, 350); });
    on(el, "focus", function () { to(1, 450); });
    on(el, "blur", function () { to(0, 350); });
  }

  /* ---------- positioning ---------- */
  function place(el, anchor, side) {
    el.style.position = "fixed"; el.style.left = "0"; el.style.top = "0";
    var a = anchor.getBoundingClientRect(), r = el.getBoundingClientRect(), gap = 6, x, y;
    side = side || "bottom";
    if (side === "top") { x = a.left + a.width / 2 - r.width / 2; y = a.top - r.height - gap; }
    else if (side === "right") { x = a.right + gap; y = a.top + a.height / 2 - r.height / 2; }
    else if (side === "left") { x = a.left - r.width - gap; y = a.top + a.height / 2 - r.height / 2; }
    else if (side === "bottom-start") { x = a.left; y = a.bottom + gap; }
    else { x = a.left + a.width / 2 - r.width / 2; y = a.bottom + gap; }
    if (y + r.height > innerHeight - 8 && side !== "top") y = a.top - r.height - gap;
    x = Math.max(8, Math.min(x, innerWidth - r.width - 8)); y = Math.max(8, y);
    el.style.left = x + "px"; el.style.top = y + "px";
  }
  var openFloat = null;
  function closeFloat() { if (openFloat) { openFloat.el.hidden = true; openFloat.trigger.setAttribute("aria-expanded", "false"); var t = openFloat.trigger; openFloat = null; return t; } }
  function openAt(el, trigger, side, point) {
    closeFloat();
    if (el.parentElement !== doc.body) doc.body.appendChild(el);
    el.hidden = false;
    if (point) { el.style.position = "fixed"; var r = el.getBoundingClientRect(); el.style.left = Math.min(point.x, innerWidth - r.width - 8) + "px"; el.style.top = Math.min(point.y, innerHeight - r.height - 8) + "px"; }
    else place(el, trigger, side);
    trigger.setAttribute("aria-expanded", "true");
    openFloat = { el: el, trigger: trigger };
    var first = el.querySelector(".ferry-menu-item:not([aria-disabled='true']), input, button, a");
    if (first && el.classList.contains("ferry-menu")) first.focus();
  }
  on(doc, "pointerdown", function (e) { if (openFloat && !openFloat.el.contains(e.target) && !openFloat.trigger.contains(e.target)) closeFloat(); });
  on(doc, "keydown", function (e) { if (e.key === "Escape" && openFloat) { var t = closeFloat(); if (t) t.focus(); } });
  on(window, "resize", function () { closeFloat(); });

  function sel(v) { try { return doc.querySelector(v); } catch (e) { return null; } }

  /* menus: arrow keys between items */
  on(doc, "keydown", function (e) {
    var menu = e.target.closest && e.target.closest(".ferry-menu");
    if (!menu) return;
    var items = $$(".ferry-menu-item:not([aria-disabled='true'])", menu), i = items.indexOf(e.target);
    if (e.key === "ArrowDown") { e.preventDefault(); items[(i + 1) % items.length].focus(); }
    if (e.key === "ArrowUp") { e.preventDefault(); items[(i - 1 + items.length) % items.length].focus(); }
    if (e.key === "Home") { e.preventDefault(); items[0].focus(); }
    if (e.key === "End") { e.preventDefault(); items[items.length - 1].focus(); }
    if (e.key === "Tab") closeFloat();
  });

  /* ---------- tooltip ---------- */
  var tip = null, tipTimer = 0;
  function showTip(t) {
    if (!tip) { tip = doc.createElement("div"); tip.className = "ferry-tooltip"; tip.setAttribute("role", "tooltip"); tip.id = "ferry-tooltip"; tip.hidden = true; doc.body.appendChild(tip); }
    tip.textContent = t.dataset.tooltip; tip.hidden = false; t.setAttribute("aria-describedby", "ferry-tooltip");
    place(tip, t, t.dataset.side || "top");
  }
  function hideTip() { clearTimeout(tipTimer); if (tip) tip.hidden = true; }
  on(doc, "pointerover", function (e) { var t = e.target.closest && e.target.closest("[data-tooltip]"); if (!t) return; clearTimeout(tipTimer); tipTimer = setTimeout(function () { showTip(t); }, 300); });
  on(doc, "pointerout", function (e) { if (e.target.closest && e.target.closest("[data-tooltip]")) hideTip(); });
  on(doc, "focusin", function (e) { var t = e.target.closest && e.target.closest("[data-tooltip]"); if (t && t.matches(":focus-visible")) showTip(t); });
  on(doc, "focusout", hideTip);

  /* ---------- toast ---------- */
  Ferry.toast = function (o) {
    o = typeof o === "string" ? { title: o } : o || {};
    var region = doc.querySelector(".ferry-toasts");
    if (!region) { region = doc.createElement("div"); region.className = "ferry-toasts"; region.setAttribute("role", "status"); region.setAttribute("aria-live", "polite"); (doc.querySelector("body.ferry") || doc.body).appendChild(region); }
    var t = doc.createElement("div");
    t.className = "ferry-toast" + (o.tone ? " ferry-toast--" + o.tone : "");
    t.innerHTML = "<div></div><div class='ferry-toast-actions'></div>";
    var body = t.firstChild, b = doc.createElement("b"); b.textContent = o.title || ""; body.appendChild(b);
    if (o.text) { var s = doc.createElement("span"); s.textContent = o.text; body.appendChild(s); }
    var acts = t.lastChild;
    if (o.action) { var a = doc.createElement("button"); a.type = "button"; a.className = "ferry-btn ferry-btn--tertiary"; a.textContent = o.action; a.onclick = function () { if (o.onAction) o.onAction(); dismiss(); }; acts.appendChild(a); }
    var x = doc.createElement("button"); x.type = "button"; x.className = "ferry-close"; x.setAttribute("aria-label", "Dismiss"); x.textContent = "×"; x.style.margin = "-6px -8px 0 0"; x.onclick = dismiss; acts.appendChild(x);
    region.appendChild(t);
    var timer = setTimeout(dismiss, o.duration || 5000);
    on(t, "pointerenter", function () { clearTimeout(timer); });
    on(t, "pointerleave", function () { timer = setTimeout(dismiss, 2000); });
    function dismiss() { clearTimeout(timer); t.classList.add("is-leaving"); setTimeout(function () { t.remove(); }, 200); }
    return dismiss;
  };

  /* ---------- clicks ---------- */
  on(doc, "click", function (e) {
    var t = e.target.closest ? e.target : e.target.parentElement;
    if (!t) return;
    var x;
    if ((x = t.closest("[data-open]"))) { var d = sel(x.dataset.open); if (d && d.showModal) { d.showModal(); var f = d.querySelector("[autofocus], input, textarea, select"); if (f) f.focus(); } return; }
    if ((x = t.closest("[data-close]"))) { var dl = x.closest("dialog"); if (dl) dl.close(x.dataset.close || ""); return; }
    if (t.tagName === "DIALOG" && /ferry-(dialog|sheet|command)/.test(t.className)) { var r = t.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) t.close(); return; }
    if ((x = t.closest("[data-popover]"))) { var p = sel(x.dataset.popover); if (p) { if (openFloat && openFloat.el === p) closeFloat(); else openAt(p, x, x.dataset.side); } return; }
    if ((x = t.closest("[data-menu]"))) { var m = sel(x.dataset.menu); if (m) { if (openFloat && openFloat.el === m) closeFloat(); else openAt(m, x, x.dataset.side || "bottom-start"); } return; }
    if ((x = t.closest(".ferry-menu .ferry-menu-item"))) {
      if (x.getAttribute("aria-disabled") === "true") return;
      if (x.getAttribute("role") === "menuitemcheckbox") { x.setAttribute("aria-checked", x.getAttribute("aria-checked") === "true" ? "false" : "true"); return; }
      if (x.getAttribute("role") === "menuitemradio") { $$("[role='menuitemradio']", x.closest(".ferry-menu")).forEach(function (r) { r.setAttribute("aria-checked", r === x ? "true" : "false"); }); return; }
      if (x.dataset.toast) Ferry.toast(JSON.parse(x.dataset.toast));
      var tr = closeFloat(); if (tr) tr.focus(); return;
    }
    if ((x = t.closest("[data-toast]"))) { Ferry.toast(JSON.parse(x.dataset.toast)); return; }
    if ((x = t.closest(".ferry-toggle, .ferry-chip[aria-pressed], .ferry-btn-group > [aria-pressed]"))) {
      if (x.disabled) return;
      var group = x.closest("[data-single]");
      if (group) $$("[aria-pressed]", group).forEach(function (b) { b.setAttribute("aria-pressed", b === x ? "true" : "false"); });
      else x.setAttribute("aria-pressed", x.getAttribute("aria-pressed") === "true" ? "false" : "true");
      return;
    }
    if ((x = t.closest(".ferry-table th[aria-sort] button"))) { sortTable(x.closest("th")); return; }
  });
  on(doc, "contextmenu", function (e) {
    var x = e.target.closest && e.target.closest("[data-context-menu]");
    if (!x) return;
    var m = sel(x.dataset.contextMenu); if (!m) return;
    e.preventDefault(); openAt(m, x, null, { x: e.clientX, y: e.clientY });
  });

  /* ---------- tabs ---------- */
  function tabs(el) {
    var list = el.querySelector("[role='tablist']"); if (!list || list.dataset.ready) return; list.dataset.ready = "1";
    var ts = $$("[role='tab']", list);
    function select(t, focus) {
      ts.forEach(function (x) { var on = x === t; x.setAttribute("aria-selected", on); x.tabIndex = on ? 0 : -1; var p = doc.getElementById(x.getAttribute("aria-controls")); if (p) p.hidden = !on; });
      if (focus) t.focus();
    }
    ts.forEach(function (t) {
      on(t, "click", function () { if (t.getAttribute("aria-disabled") !== "true") select(t); });
      on(t, "keydown", function (e) {
        var ok = ts.filter(function (x) { return x.getAttribute("aria-disabled") !== "true"; }), i = ok.indexOf(t);
        if (e.key === "ArrowRight") { e.preventDefault(); select(ok[(i + 1) % ok.length], true); }
        if (e.key === "ArrowLeft") { e.preventDefault(); select(ok[(i - 1 + ok.length) % ok.length], true); }
      });
    });
    select(ts.filter(function (x) { return x.getAttribute("aria-selected") === "true"; })[0] || ts[0]);
  }

  /* ---------- sortable table ---------- */
  function sortTable(th) {
    var table = th.closest("table"), i = Array.prototype.indexOf.call(th.parentElement.children, th);
    var dir = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
    $$("th[aria-sort]", table).forEach(function (h) { h.setAttribute("aria-sort", "none"); });
    th.setAttribute("aria-sort", dir);
    var body = table.tBodies[0], rows = Array.prototype.slice.call(body.rows);
    var val = function (r) { var c = r.cells[i]; var v = c.dataset.value != null ? c.dataset.value : c.textContent.trim(); var n = parseFloat(String(v).replace(/[^\d.-]/g, "")); return isNaN(n) || /[a-z]{2}/i.test(v) && c.dataset.value == null ? v.toLowerCase() : n; };
    rows.sort(function (a, b) { var x = val(a), y = val(b); return (x > y ? 1 : x < y ? -1 : 0) * (dir === "ascending" ? 1 : -1); });
    rows.forEach(function (r) { body.appendChild(r); });
  }

  /* ---------- one-time code ---------- */
  function otp(el) {
    var ins = $$("input", el); if (el.dataset.ready) return; el.dataset.ready = "1";
    ins.forEach(function (inp, i) {
      inp.setAttribute("inputmode", "numeric"); inp.maxLength = 1;
      on(inp, "input", function () { inp.value = inp.value.replace(/\D/g, "").slice(-1); if (inp.value && ins[i + 1]) ins[i + 1].focus(); check(); });
      on(inp, "keydown", function (e) { if (e.key === "Backspace" && !inp.value && ins[i - 1]) ins[i - 1].focus(); if (e.key === "ArrowLeft" && ins[i - 1]) ins[i - 1].focus(); if (e.key === "ArrowRight" && ins[i + 1]) ins[i + 1].focus(); });
      on(inp, "paste", function (e) { var d = (e.clipboardData.getData("text") || "").replace(/\D/g, ""); if (!d) return; e.preventDefault(); ins.forEach(function (x, j) { x.value = d[j] || ""; }); ins[Math.min(d.length, ins.length) - 1].focus(); check(); });
    });
    function check() { var v = ins.map(function (x) { return x.value; }).join(""); el.classList.toggle("ferry-otp--done", v.length === ins.length && !el.dataset.code); if (el.dataset.code && v.length === ins.length) { el.classList.toggle("ferry-otp--done", v === el.dataset.code); el.classList.toggle("ferry-otp--invalid", v !== el.dataset.code); } else el.classList.remove("ferry-otp--invalid"); }
  }

  /* ---------- slider ---------- */
  function slider(el) {
    if (el.dataset.ready) return; el.dataset.ready = "1";
    var out = el.id && doc.querySelector("output[for='" + el.id + "']");
    function upd() { var p = (el.value - (el.min || 0)) / ((el.max || 100) - (el.min || 0)) * 100; el.style.setProperty("--value", p + "%"); if (out) out.textContent = el.value + (el.dataset.unit || ""); }
    on(el, "input", upd); upd();
  }

  /* ---------- combobox ---------- */
  function combobox(el) {
    if (el.dataset.ready) return; el.dataset.ready = "1";
    var input = el.querySelector("input"), list = el.querySelector("[role='listbox']"), multi = el.hasAttribute("data-multiple");
    var tags = el.querySelector(".ferry-tags"), options = JSON.parse(el.dataset.options || "[]"), chosen = [], active = -1;
    input.setAttribute("role", "combobox"); input.setAttribute("aria-expanded", "false"); input.setAttribute("aria-autocomplete", "list");
    if (!list.id) list.id = "ferry-lb-" + Math.random().toString(36).slice(2, 8);
    input.setAttribute("aria-controls", list.id);
    function render() {
      var q = input.value.trim().toLowerCase();
      var hits = options.filter(function (o) { return !q || o.toLowerCase().indexOf(q) > -1; });
      list.innerHTML = hits.length ? "" : "<div class='ferry-listbox-empty'>No match for “" + input.value.replace(/[<&]/g, "") + "”</div>";
      hits.forEach(function (o, i) { var d = doc.createElement("div"); d.setAttribute("role", "option"); d.id = list.id + "-" + i; d.textContent = o; d.setAttribute("aria-selected", chosen.indexOf(o) > -1); if (i === active) d.dataset.active = ""; d.onpointerdown = function (e) { e.preventDefault(); pick(o); }; list.appendChild(d); });
      if (active > -1 && list.children[active]) input.setAttribute("aria-activedescendant", list.children[active].id); else input.removeAttribute("aria-activedescendant");
    }
    function show(v) { list.hidden = !v; input.setAttribute("aria-expanded", v); if (v) render(); }
    function pick(o) {
      if (multi) { var k = chosen.indexOf(o); if (k > -1) chosen.splice(k, 1); else chosen.push(o); input.value = ""; drawTags(); render(); }
      else { chosen = [o]; input.value = o; show(false); }
      el.dispatchEvent(new CustomEvent("change", { detail: multi ? chosen.slice() : o }));
    }
    function drawTags() { if (!tags) return; tags.innerHTML = ""; chosen.forEach(function (o) { var b = doc.createElement("button"); b.type = "button"; b.className = "ferry-chip ferry-chip--plain"; b.setAttribute("aria-label", "Remove " + o); b.textContent = o + "  ×"; b.onclick = function () { pick(o); }; tags.appendChild(b); }); }
    on(input, "focus", function () { show(true); });
    on(input, "input", function () { active = 0; show(true); });
    on(input, "blur", function () { setTimeout(function () { show(false); }, 120); });
    on(input, "keydown", function (e) {
      var n = list.querySelectorAll("[role='option']").length;
      if (e.key === "ArrowDown") { e.preventDefault(); if (list.hidden) show(true); active = (active + 1) % n; render(); }
      if (e.key === "ArrowUp") { e.preventDefault(); active = (active - 1 + n) % n; render(); }
      if (e.key === "Enter" && !list.hidden && active > -1 && list.children[active]) { e.preventDefault(); pick(list.children[active].textContent); }
      if (e.key === "Escape") show(false);
    });
  }

  /* ---------- calendar and date picker ---------- */
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var DOW = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"];
  var iso = function (d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
  Ferry.formatDate = function (d) { return d.getDate() + " " + MONTHS[d.getMonth()].slice(0, 3) + " " + d.getFullYear(); };
  function calendar(el, onPick) {
    var today = new Date(); today.setHours(0, 0, 0, 0);
    var selected = el.dataset.value ? new Date(el.dataset.value + "T00:00") : null;
    var view = new Date((selected || today).getFullYear(), (selected || today).getMonth(), 1), focusDay = selected || today;
    var min = el.dataset.min ? new Date(el.dataset.min + "T00:00") : null;
    function draw(focus) {
      var first = (view.getDay() + 6) % 7, start = new Date(view); start.setDate(1 - first);
      var h = "<div class='ferry-calendar-head'><button type='button' class='ferry-calendar-nav' data-step='-1' aria-label='Previous month'>←</button><b aria-live='polite'>" + MONTHS[view.getMonth()] + " " + view.getFullYear() + "</b><button type='button' class='ferry-calendar-nav' data-step='1' aria-label='Next month'>→</button></div><div class='ferry-calendar-grid' role='grid'>";
      DOW.forEach(function (d) { h += "<span class='ferry-calendar-dow' aria-hidden='true'>" + d + "</span>"; });
      for (var i = 0; i < 42; i++) {
        var d = new Date(start); d.setDate(start.getDate() + i);
        var a = "class='ferry-calendar-day' type='button' data-date='" + iso(d) + "' aria-label='" + Ferry.formatDate(d) + "' tabindex='" + (+d === +focusDay ? 0 : -1) + "'";
        if (d.getMonth() !== view.getMonth()) a += " data-outside";
        if (+d === +today) a += " data-today aria-current='date'";
        if (selected && +d === +selected) a += " aria-selected='true'";
        if (min && d < min) a += " aria-disabled='true'";
        h += "<button " + a + ">" + d.getDate() + "</button>";
      }
      el.innerHTML = h + "</div>";
      if (focus) { var f = el.querySelector("[tabindex='0']"); if (f) f.focus(); }
    }
    function move(days, focus) { focusDay = new Date(focusDay); focusDay.setDate(focusDay.getDate() + days); if (focusDay.getMonth() !== view.getMonth() || focusDay.getFullYear() !== view.getFullYear()) view = new Date(focusDay.getFullYear(), focusDay.getMonth(), 1); draw(focus); }
    on(el, "click", function (e) {
      var s = e.target.closest("[data-step]"); if (s) { view.setMonth(view.getMonth() + +s.dataset.step); focusDay = new Date(view); draw(); return; }
      var b = e.target.closest("[data-date]"); if (!b || b.getAttribute("aria-disabled") === "true") return;
      selected = focusDay = new Date(b.dataset.date + "T00:00"); view = new Date(selected.getFullYear(), selected.getMonth(), 1); draw(true);
      if (onPick) onPick(selected);
    });
    on(el, "keydown", function (e) {
      if (!e.target.dataset.date) return;
      var k = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[e.key];
      if (k) { e.preventDefault(); move(k, true); }
      if (e.key === "PageUp" || e.key === "PageDown") { e.preventDefault(); var d = new Date(focusDay); d.setMonth(d.getMonth() + (e.key === "PageUp" ? -1 : 1)); move(Math.round((d - focusDay) / 864e5), true); }
      if (e.key === "Home") { e.preventDefault(); move(-((focusDay.getDay() + 6) % 7), true); }
      if (e.key === "End") { e.preventDefault(); move(6 - (focusDay.getDay() + 6) % 7, true); }
    });
    draw();
  }
  function datepicker(wrap) {
    if (wrap.dataset.ready) return; wrap.dataset.ready = "1";
    var input = wrap.querySelector("input:not([type='hidden'])"), hidden = wrap.querySelector("input[type='hidden']");
    var cal = doc.createElement("div"); cal.className = "ferry-calendar ferry-calendar--floating"; cal.hidden = true; wrap.appendChild(cal);
    if (hidden && hidden.value) cal.dataset.value = hidden.value;
    calendar(cal, function (d) { input.value = Ferry.formatDate(d); if (hidden) hidden.value = iso(d); cal.hidden = true; input.focus(); input.dispatchEvent(new Event("change", { bubbles: true })); });
    var open = function () { cal.hidden = false; };
    on(input, "click", open);
    on(input, "keydown", function (e) { if (e.key === "ArrowDown" || e.key === "Enter") { e.preventDefault(); open(); var f = cal.querySelector("[tabindex='0']"); if (f) f.focus(); } if (e.key === "Escape") cal.hidden = true; });
    on(doc, "pointerdown", function (e) { if (!wrap.contains(e.target)) cal.hidden = true; });
    on(cal, "keydown", function (e) { if (e.key === "Escape") { cal.hidden = true; input.focus(); } });
  }

  /* ---------- command palette ---------- */
  function command(dlg) {
    if (dlg.dataset.ready) return; dlg.dataset.ready = "1";
    var input = dlg.querySelector(".ferry-command-input"), list = dlg.querySelector(".ferry-command-list");
    function items() { return $$(".ferry-menu-item", list).filter(function (x) { return !x.hidden; }); }
    function mark(i) { var it = items(); it.forEach(function (x, j) { if (j === i) { x.dataset.active = ""; x.scrollIntoView({ block: "nearest" }); } else delete x.dataset.active; }); }
    on(input, "input", function () {
      var q = input.value.trim().toLowerCase();
      $$(".ferry-menu-item", list).forEach(function (x) { x.hidden = q && (x.textContent + " " + (x.dataset.keywords || "")).toLowerCase().indexOf(q) < 0; });
      $$(".ferry-command-group", list).forEach(function (g) { var n = g.nextElementSibling, any = false; while (n && !n.classList.contains("ferry-command-group")) { if (!n.hidden) any = true; n = n.nextElementSibling; } g.hidden = !any; });
      mark(0);
    });
    on(input, "keydown", function (e) {
      var it = items(), i = it.findIndex(function (x) { return x.hasAttribute("data-active"); });
      if (e.key === "ArrowDown") { e.preventDefault(); mark((i + 1) % it.length); }
      if (e.key === "ArrowUp") { e.preventDefault(); mark((i - 1 + it.length) % it.length); }
      if (e.key === "Enter" && it[Math.max(0, i)]) { e.preventDefault(); it[Math.max(0, i)].click(); }
    });
    on(dlg, "close", function () { input.value = ""; input.dispatchEvent(new Event("input")); });
    if (dlg.hasAttribute("data-hotkey")) on(doc, "keydown", function (e) { if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); if (dlg.open) dlg.close(); else { dlg.showModal(); input.focus(); mark(0); } } });
  }

  /* ---------- resizable ---------- */
  function resizable(el) {
    if (el.dataset.ready) return; el.dataset.ready = "1";
    var h = el.querySelector("[data-handle]"); if (!h) return;
    h.setAttribute("role", "separator"); h.setAttribute("aria-orientation", "vertical"); h.tabIndex = 0;
    var set = function (p) { p = Math.max(20, Math.min(80, p)); el.style.setProperty("--split", p + "%"); h.setAttribute("aria-valuenow", Math.round(p)); };
    on(h, "pointerdown", function (e) { h.setPointerCapture(e.pointerId); var r = el.getBoundingClientRect(); var mv = function (ev) { set((ev.clientX - r.left) / r.width * 100); }; on(h, "pointermove", mv); on(h, "pointerup", function up() { h.removeEventListener("pointermove", mv); h.removeEventListener("pointerup", up); }); });
    on(h, "keydown", function (e) { var v = +h.getAttribute("aria-valuenow") || 50; if (e.key === "ArrowLeft") set(v - 5); if (e.key === "ArrowRight") set(v + 5); });
    set(parseFloat(el.dataset.split) || 50);
  }

  /* ---------- chart: brand series order, legend, tooltip, table view ---------- */
  function chart(el) {
    if (el.dataset.ready) return; el.dataset.ready = "1";
    var c = JSON.parse(el.dataset.chart), W = 640, H = 260, P = { l: 44, r: c.type === "line" ? 92 : 16, t: 12, b: 28 };
    var labels = c.labels, series = c.series, cols = ["var(--chart-1)", "var(--chart-2)", "var(--chart-3)", "var(--chart-4)", "var(--chart-5)", "var(--chart-6)"];
    var max = 0, min = 0;
    series.forEach(function (s, i) { s.values.forEach(function (v, j) { var top = c.stacked ? series.reduce(function (a, x) { return a + Math.max(0, x.values[j]); }, 0) : v; max = Math.max(max, top); min = Math.min(min, v); }); });
    var nice = function (v) { var p = Math.pow(10, Math.floor(Math.log10(v || 1))), f = v / p; return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 5 ? 5 : 10) * p; };
    var step = nice((max - min) / 4), top = Math.ceil(max / step) * step, bot = Math.floor(min / step) * step;
    var y = function (v) { return P.t + (H - P.t - P.b) * (1 - (v - bot) / (top - bot)); };
    var bw = (W - P.l - P.r) / labels.length;
    var x = function (j) { return P.l + bw * j + bw / 2; };
    var s = "<svg viewBox='0 0 " + W + " " + H + "' role='img' aria-label='" + (c.title || "Chart").replace(/'/g, "&#39;") + "' style='width:100%;height:auto;display:block;overflow:visible'>";
    for (var v = bot; v <= top + 1e-9; v += step) s += "<line x1='" + P.l + "' x2='" + (W - P.r) + "' y1='" + y(v) + "' y2='" + y(v) + "' stroke='var(--rule)'/><text x='" + (P.l - 8) + "' y='" + (y(v) + 4) + "' text-anchor='end' font-family='DM Mono' font-size='11' fill='var(--text-muted)'>" + (+v.toFixed(2)) + "</text>";
    labels.forEach(function (l, j) { s += "<text x='" + x(j) + "' y='" + (H - 8) + "' text-anchor='middle' font-family='DM Mono' font-size='11' fill='var(--text-muted)'>" + l + "</text>"; });
    if (c.type === "line") {
      series.forEach(function (se, i) {
        s += "<path d='" + se.values.map(function (v, j) { return (j ? "L" : "M") + x(j) + " " + y(v); }).join("") + "' fill='none' stroke='" + cols[i] + "' stroke-width='2'/>";
        var lv = se.values[se.values.length - 1];
        s += "<text x='" + (x(labels.length - 1) + 10) + "' y='" + (y(lv) + 4) + "' font-family='Figtree' font-size='12' fill='var(--text-ink)'>" + se.name + "</text>";
      });
    } else {
      var n = series.length, gap = 2, inner = bw * 0.64;
      labels.forEach(function (l, j) {
        var acc = 0;
        series.forEach(function (se, i) {
          var v = se.values[j], fill = c.signed ? (v >= 0 ? "var(--chart-1)" : "var(--annotation)") : cols[i];
          if (c.stacked) { var y0 = y(acc), y1 = y(acc + v); s += "<rect x='" + (x(j) - inner / 2) + "' y='" + y1 + "' width='" + inner + "' height='" + Math.max(0, y0 - y1 - (i ? gap : 0)) + "' fill='" + fill + "' rx='1'/>"; acc += v; }
          else { var w = (inner - gap * (n - 1)) / n, xx = x(j) - inner / 2 + i * (w + gap); s += "<rect x='" + xx + "' y='" + Math.min(y(v), y(0)) + "' width='" + w + "' height='" + Math.abs(y(v) - y(0)) + "' fill='" + fill + "' rx='1'/>"; }
        });
      });
      if (bot < 0) s += "<line x1='" + P.l + "' x2='" + (W - P.r) + "' y1='" + y(0) + "' y2='" + y(0) + "' stroke='var(--text-muted)'/>";
    }
    labels.forEach(function (l, j) { s += "<rect data-i='" + j + "' x='" + (x(j) - bw / 2) + "' y='" + P.t + "' width='" + bw + "' height='" + (H - P.t - P.b) + "' fill='transparent'/>"; });
    s += "</svg>";
    var legend = c.type === "line" || c.signed ? "" : "<div style='display:flex;flex-wrap:wrap;gap:16px;margin-top:12px'>" + series.map(function (se, i) { return "<span class='ferry-small' style='display:inline-flex;gap:8px;align-items:center'><i style='width:10px;height:10px;border-radius:2px;background:" + cols[i] + "'></i>" + se.name + "</span>"; }).join("") + "</div>";
    var table = "<div class='ferry-table-wrap' hidden><table class='ferry-table'><thead><tr><th>" + (c.xLabel || "") + "</th>" + series.map(function (se) { return "<th class='num'>" + se.name + "</th>"; }).join("") + "</tr></thead><tbody>" + labels.map(function (l, j) { return "<tr><td>" + l + "</td>" + series.map(function (se) { return "<td class='num'>" + se.values[j] + "</td>"; }).join("") + "</tr>"; }).join("") + "</tbody></table></div>";
    el.innerHTML = "<div style='display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 16px;align-items:baseline;margin-bottom:12px'><b class='ferry-h5' style='min-width:0'>" + (c.title || "") + "</b><div class='ferry-btn-group' role='group' aria-label='View'><button type='button' aria-pressed='true' data-view='chart' style='padding:8px 12px 7px;font-size:11px'>Chart</button><button type='button' aria-pressed='false' data-view='table' style='padding:8px 12px 7px;font-size:11px'>Table</button></div></div><div data-plot style='position:relative'>" + s + legend + "</div>" + table;
    var plot = el.querySelector("[data-plot]"), tbl = el.querySelector(".ferry-table-wrap"), tt = doc.createElement("div");
    tt.className = "ferry-tooltip"; tt.hidden = true; tt.style.position = "absolute"; plot.appendChild(tt);
    $$("[data-view]", el).forEach(function (b) { on(b, "click", function () { $$("[data-view]", el).forEach(function (o) { o.setAttribute("aria-pressed", o === b); }); var t = b.dataset.view === "table"; plot.hidden = t; tbl.hidden = !t; }); });
    $$("rect[data-i]", el).forEach(function (r) {
      on(r, "pointerenter", function () {
        var j = +r.dataset.i; tt.innerHTML = "<b style='font-weight:500'>" + labels[j] + "</b><br>" + series.map(function (se) { return se.name + ": " + se.values[j] + (c.unit || ""); }).join("<br>");
        tt.hidden = false; var b = r.getBoundingClientRect(), pb = plot.getBoundingClientRect();
        tt.style.left = Math.min(pb.width - tt.offsetWidth, Math.max(0, b.left - pb.left + b.width / 2 - tt.offsetWidth / 2)) + "px"; tt.style.top = "-8px";
      });
      on(r, "pointerleave", function () { tt.hidden = true; });
    });
  }

  /* ---------- init ---------- */
  Ferry.init = function (scope) {
    scope = scope || doc;
    watch(scope);
    $$(".ferry-lift", scope).forEach(lift);
    $$(".ferry-tabs", scope).forEach(tabs);
    $$(".ferry-otp", scope).forEach(otp);
    $$(".ferry-slider", scope).forEach(slider);
    $$(".ferry-combobox", scope).forEach(combobox);
    $$("[data-ferry-calendar]", scope).forEach(function (c) { if (!c.dataset.ready) { c.dataset.ready = "1"; calendar(c); } });
    $$("[data-ferry-datepicker]", scope).forEach(datepicker);
    $$("dialog.ferry-command", scope).forEach(command);
    $$(".ferry-resizable", scope).forEach(resizable);
    $$("[data-chart]", scope).forEach(chart);
  };
  Ferry.calendar = calendar;
  if (doc.readyState === "loading") on(doc, "DOMContentLoaded", function () { Ferry.init(); }); else Ferry.init();
})();
