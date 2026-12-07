/* guide.js: the brand guide's chrome. Theme switch, search (the Ferry command palette), demo tools, copy and download. */
(function () {
  var doc = document, body = doc.body, ROOT = body.dataset.root || "", ART = body.dataset.mode === "artifact";
  var $ = function (s, r) { return (r || doc).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  var say = function (t, tone) { if (window.Ferry && Ferry.toast) Ferry.toast({ title: t, tone: tone, duration: 2200 }); };

  /* theme */
  var mode = "system"; try { mode = localStorage.getItem("ferry-mode") || "system"; } catch (e) {}
  function isDark() { return body.classList.contains("dark") || (!body.classList.contains("light") && matchMedia("(prefers-color-scheme: dark)").matches); }
  function theme() {
    var host = doc.documentElement.getAttribute("data-theme");
    var t = mode === "system" ? (host === "dark" || host === "light" ? host : null) : mode;
    body.classList.toggle("dark", t === "dark"); body.classList.toggle("light", t === "light");
    $$(".g-modes button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.mode === mode); });
    $$("iframe[data-theme-src]").forEach(function (f) { var u = f.dataset.themeSrc + (isDark() ? "dark" : "light"); if (f.getAttribute("src") !== u) f.setAttribute("src", u); });
  }
  $$(".g-modes button").forEach(function (b) { b.addEventListener("click", function () { mode = b.dataset.mode; try { localStorage.setItem("ferry-mode", mode); } catch (e) {} theme(); }); });
  new MutationObserver(theme).observe(doc.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", theme);
  theme();

  /* mobile menu */
  var side = $(".g-side"), menu = $(".g-menu");
  if (menu) menu.addEventListener("click", function () { var o = side.classList.toggle("is-open"); menu.setAttribute("aria-expanded", o); menu.textContent = o ? "Close" : "Menu"; });

  /* search: the Ferry command palette over the page index */
  var dlg = $("#g-search");
  function buildSearch() {
    if (!dlg || dlg.dataset.built || !window.FERRY_INDEX) return;
    var list = $(".ferry-command-list", dlg), groups = {}, h = "";
    FERRY_INDEX.forEach(function (p) { (groups[p.g] = groups[p.g] || []).push(p); });
    Object.keys(groups).forEach(function (g) {
      h += "<div class='ferry-command-group'>" + g + "</div>";
      groups[g].forEach(function (p) { h += "<a class='ferry-menu-item' href='" + ROOT + p.u + (ART && /\/$|^$/.test(p.u) ? "index.html" : "") + "' data-keywords='" + (p.k || "").replace(/'/g, "") + "'><span>" + p.t + "</span><span class='ferry-item-meta' style='margin-left:auto'>" + (p.s || "") + "</span></a>"; });
    });
    list.innerHTML = h; dlg.dataset.built = "1";
  }
  $$("[data-search]").forEach(function (b) { b.addEventListener("click", function () { buildSearch(); dlg.showModal(); $(".ferry-command-input", dlg).focus(); }); });
  doc.addEventListener("keydown", function (e) {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); buildSearch(); if (dlg.open) dlg.close(); else { dlg.showModal(); var i = $(".ferry-command-input", dlg); i.focus(); i.dispatchEvent(new Event("input")); } }
    if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(doc.activeElement.tagName) && !doc.activeElement.isContentEditable) { e.preventDefault(); buildSearch(); dlg.showModal(); $(".ferry-command-input", dlg).focus(); }
  });

  /* clipboard */
  function copy(text, label) {
    (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(function () { say(label || "Copied", "success"); }, function () {
      var t = doc.createElement("textarea"); t.value = text; t.style.position = "fixed"; t.style.opacity = "0"; body.appendChild(t); t.select();
      try { doc.execCommand("copy"); say(label || "Copied", "success"); } catch (e) { say("Copy was blocked here", "error"); } t.remove();
    });
  }
  var downloads = null;
  if (window.claude && claude.use) claude.use("downloads").then(function (d) { downloads = d; }).catch(function () {});

  doc.addEventListener("click", function (e) {
    var b;
    if ((b = e.target.closest("[data-copy-text]"))) { copy(b.dataset.copyText, b.dataset.copyLabel); return; }
    if ((b = e.target.closest("[data-copy-src]"))) { fetch(b.dataset.copySrc).then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (t) { copy(t, b.dataset.copyLabel); }, function () { say("Could not load the file", "error"); }); return; }
    if ((b = e.target.closest("[data-copy-code]"))) { var pre = b.closest(".g-demo, .g-codeblock").querySelector("pre.g-code"); copy(pre.textContent, "Code copied"); return; }
    if ((b = e.target.closest("[data-show-code]"))) { var p2 = b.closest(".g-demo").querySelector("pre.g-code"); p2.hidden = !p2.hidden; b.setAttribute("aria-pressed", !p2.hidden); b.firstChild.nodeValue = p2.hidden ? "Show code" : "Hide code"; return; }
    if ((b = e.target.closest("[data-ground]"))) {
      var stage = b.closest(".g-demo").querySelector(".g-stage");
      stage.classList.remove("on-light", "on-ink", "on-sage", "on-stone");
      if (b.dataset.ground) stage.classList.add(b.dataset.ground);
      $$("[data-ground]", b.parentElement).forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      return;
    }
    if ((b = e.target.closest("[data-replay]"))) { var tg = b.dataset.replay ? $(b.dataset.replay) : b.closest(".g-demo").querySelector(".g-stage"); $$("[data-motion]", tg).filter(function (x) { return !x.dataset.child && !x.classList.contains("ferry-line"); }).forEach(function (m) { Ferry.motion.replay(m); }); $$("video", tg).forEach(function (v) { v.currentTime = 0; v.play(); }); return; }
    if ((b = e.target.closest("[data-dl]")) && downloads && !/^https?:/.test(b.getAttribute("href"))) {
      e.preventDefault(); var url = b.getAttribute("href");
      fetch(url).then(function (r) { return r.blob(); }).then(function (blob) { return downloads.save({ filename: url.split("/").pop().split("?")[0], data: blob }); }).then(function () { say("Saved", "success"); }, function (err) { if (!err || err.code !== "declined") window.open(url, "_blank", "noopener"); });
    }
  });

  /* filterable lists: type and subject chips plus a search field narrow [data-item] tiles. #type=icon&tags=safety presets them. */
  $$("[data-filter-root]").forEach(function (root) {
    var items = $$("[data-item]", root), q = $("[data-filter-q]", root), count = $("[data-filter-count]", root), empty = $("[data-filter-empty]", root), state = {};
    function mark() { $$("[data-filter]", root).forEach(function (x) { x.setAttribute("aria-pressed", (x.dataset.value || "") === (state[x.dataset.filter] || "")); }); }
    function run() {
      var t = q ? q.value.trim().toLowerCase() : "", n = 0;
      items.forEach(function (it) {
        var ok = Object.keys(state).every(function (g) { return !state[g] || (" " + (it.getAttribute("data-" + g) || "") + " ").indexOf(" " + state[g] + " ") > -1; }) && (!t || t.split(/\s+/).every(function (w) { return it.dataset.text.indexOf(w) > -1; }));
        it.hidden = !ok; if (ok) n++;
      });
      if (count) count.textContent = n + (n === 1 ? " image" : " images");
      if (empty) empty.hidden = n > 0;
    }
    root.addEventListener("click", function (e) {
      var c = e.target.closest("[data-filter]"); if (!c) return;
      var g = c.dataset.filter, v = c.dataset.value || "";
      state[g] = state[g] === v ? "" : v; mark(); run();
    });
    if (q) q.addEventListener("input", run);
    function fromHash() { location.hash.replace(/^#/, "").split("&").forEach(function (kv) { var p = kv.split("="); if (p[1] && (p[0] === "type" || p[0] === "tags")) state[p[0]] = decodeURIComponent(p[1]); }); mark(); run(); }
    addEventListener("hashchange", fromHash); fromHash();
  });

  /* prompt builder: pick a gem, fill its blanks, copy */
  var B = $("[data-builder]"), G = $("#g-gems");
  if (B && G) {
    var gems = JSON.parse(G.textContent), cur = Object.keys(gems)[0], vals = {}, accent = true;
    var slotsEl = $("[data-slots]", B), out = $("[data-out]", B), copyB = $("[data-out-copy]", B), gemA = $("[data-out-gem]", B);
    var esc = function (s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/'/g, "&#39;"); };
    var render = function () {
      var g = gems[cur], text = g.prompt.replace(/\[\[([^|\]]+)\|([^\]]+)\]\]/g, function (m, id, def) { var v = (vals[cur + id] || "").trim(); return v || "[" + def + "]"; });
      text = text.replace(/\{\{accent\}\}([\s\S]*?)\{\{\/accent\}\}\n?/, function (m, inner) { return accent ? inner + "\n" : ""; });
      out.textContent = text; copyB.setAttribute("data-copy-text", text); gemA.href = g.url;
    };
    var fields = function () {
      var g = gems[cur], h = "";
      g.slots.forEach(function (s) { h += "<div class='ferry-field'><label class='ferry-field-label' for='gb-" + s.id + "'>" + s.label + "</label><input class='ferry-input' id='gb-" + s.id + "' data-slot='" + s.id + "' placeholder='" + esc(s.eg) + "' value='" + esc(vals[cur + s.id] || "") + "'></div>"; });
      if (g.accent) h += "<label class='ferry-check'><input type='checkbox' data-accent" + (accent ? " checked" : "") + "> One part in sage</label>";
      slotsEl.innerHTML = h; render();
    };
    var press = function () { $$("[data-gem]", B).forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.gem === cur); }); };
    B.addEventListener("click", function (e) { var c = e.target.closest("[data-gem]"); if (!c) return; cur = c.dataset.gem; press(); fields(); });
    B.addEventListener("input", function (e) { var t = e.target; if (t.dataset.slot) { vals[cur + t.dataset.slot] = t.value; render(); } });
    B.addEventListener("change", function (e) { if (e.target.hasAttribute("data-accent")) { accent = e.target.checked; render(); } });
    var h0 = location.hash.replace("#", ""); if (gems[h0]) { cur = h0; press(); }
    fields();
  }

  /* videos play only when seen */
  if ("IntersectionObserver" in window) {
    var vo = new IntersectionObserver(function (es) { es.forEach(function (en) { var v = en.target; if (en.isIntersecting) { if (v.preload === "none") v.preload = "metadata"; if (v.autoplay || v.dataset.autoplay) v.play().catch(function () {}); } else if (!v.controls || v.dataset.autoplay) v.pause(); }); }, { threshold: .25 });
    $$("video[data-autoplay]").forEach(function (v) { vo.observe(v); });
  }

  /* scaled frames: exact-size artwork shrunk to fit */
  function fit() { $$(".g-frame").forEach(function (f) { var c = f.firstElementChild, w = +f.dataset.w, h = +f.dataset.h, s = f.clientWidth / w; c.style.width = w + "px"; c.style.height = h + "px"; c.style.transform = "scale(" + s + ")"; f.style.height = h * s + "px"; }); }
  addEventListener("resize", fit); fit();
  if (doc.fonts) doc.fonts.ready.then(fit);
})();
