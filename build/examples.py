"""Examples, part 1: the kit, a website page and a product dashboard. Each also ships as a standalone file."""
from kit import *

STANDALONE = {}  # slug -> (title, body html, extra css)


def example(slug, title, desc, intro, inner, css=""):
    STANDALONE[slug] = (title, inner, css)
    acts = openlink(f"examples/{slug}.html", "Open alone") + dl(f"examples/{slug}.html", "HTML")
    body = (f"<style>{css}</style>" if css else "") + intro + f'<div class="g-demo"><div class="g-stage g-flush">{inner}</div><div class="g-bar"><div class="g-grounds" role="group" aria-label="Ground">' + "".join(
        f'<button class="g-pill" type="button" data-ground="{g}" aria-pressed="{"true" if not g else "false"}">{n}</button>' for g, n in [("", "Page"), ("on-light", "Light"), ("on-ink", "Dark")]) + '</div><div class="g-tools"><button class="g-pill" type="button" data-replay>Replay motion</button></div></div></div>'
    page(f"examples/{slug}/", title, "Examples", desc, body, head_actions=acts)


def write_standalone(out_root):
    d = Path(out_root) / "examples"
    d.mkdir(parents=True, exist_ok=True)
    for slug, (title, inner, css) in STANDALONE.items():
        doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} · Ferry</title>
<!-- Built with {SITE}/ferry.css and ferry.js. When you copy this file elsewhere, point both links at {SITE}/ -->
<script>document.documentElement.classList.add('ferry-motion');setTimeout(function(){{if(!window.Ferry)document.documentElement.classList.remove('ferry-motion')}},350)</script>
<link rel="stylesheet" href="../ferry.css">
{f"<style>{css}</style>" if css else ""}
</head>
<body class="ferry system" style="margin:0">
{inner}
<script src="../ferry.js"></script>
</body>
</html>
"""
        (d / f"{slug}.html").write_text(relink(doc, 1))


def build_examples_1():
    # ------------------------------------------------------------ kit
    parts = []
    for cat in COMPONENT_CATS:
        cs = [c for c in COMPONENTS if c["cat"] == cat and c["cat"] not in ("Website",)]
        if not cs:
            continue
        parts.append(f'<section style="padding:40px 32px;border-top:1px solid var(--rule)"><h2 class="ferry-h3" style="margin-bottom:28px">{cat}</h2><div style="display:grid;gap:32px">')
        for c in cs:
            parts.append(f'<div style="display:grid;grid-template-columns:180px minmax(0,1fr);gap:24px;align-items:start"><a class="ferry-label-sm" href="~/components/{c["slug"]}/" style="color:var(--text-muted);text-decoration:none;padding-top:10px">{c["title"]}</a><div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center">{clean(c["sections"][0]["html"]).replace(chr(10), "")}</div></div>')
        parts.append("</div></section>")
    example("kit", "Component kit", f"One of every ferry.css component on one page, light and dark. To make something, start from a worked example below instead.",
            note("Switch the ground at the bottom to see the whole kit on ink."), "".join(parts), "@media(max-width:700px){.g-stage [style*='180px minmax']{grid-template-columns:1fr!important}}")

    # ------------------------------------------------------------ website page
    site = f"""
<header style="display:flex;align-items:center;gap:32px;padding:18px var(--section-x);border-bottom:1px solid var(--rule)">
  <a href="#" aria-label="Ferry home"><img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:22px;display:block"></a>
  <nav aria-label="Main" class="xw-nav" style="display:flex;gap:24px;flex:1"><a class="ferry-label-sm" href="#">Solutions</a><a class="ferry-label-sm" href="#">Platform</a><a class="ferry-label-sm" href="#">Research</a><a class="ferry-label-sm" href="#">Company</a></nav>
  <a class="ferry-btn ferry-btn--sm" href="#">Talk to us</a>
</header>
<section class="ferry-section ferry-texture-grid" style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center" >
  <div data-motion="stagger" style="display:grid;gap:28px;justify-items:start">
    <h1 class="ferry-display">The applied AI laboratory for industrial operations.</h1>
    <p class="ferry-lead ferry-muted">Bringing frontier intelligence into the physical world, expanding what industrial teams can understand, decide and achieve.</p>
    <a class="ferry-btn" href="#">Talk to us</a>
  </div>
  <img data-motion="scale" src="~/assets/illustrations/ferry-illustration-exploded-03-preview.webp" alt="Exploded view of a production cell" style="width:100%">
</section>
<section class="ferry-section on-stone" style="display:grid;gap:64px">
  <div class="ferry-section-header" data-motion="stagger"><h2 class="ferry-h2">Bring every constraint into view.</h2><p class="ferry-standfirst">Ferry connects disparate systems, giving agents access to the data and engineering knowledge behind every operation.</p></div>
  <div class="ferry-illo-card" data-motion="rise">
    <div class="ferry-illo-card-media"><img src="~/assets/illustrations/ferry-illustration-cutaway-04-preview.webp" alt="Cutaway of a filling machine"></div>
    <div class="ferry-illo-card-copy"><h3 class="ferry-h3">Ferry for Operations</h3><p class="ferry-body ferry-muted">Connect every site, system and shift. Agentic reasoning over entire operations.</p><a class="ferry-btn ferry-btn--icon" href="#" style="justify-self:start">Explore</a></div>
  </div>
  <div data-motion="stagger" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px" class="xw-3">
    <a class="ferry-card ferry-lift" href="#" style="display:grid;gap:14px"><img class="ferry-card-media" src="~/assets/illustrations/ferry-illustration-cutaway-07-preview.webp" alt="" style="height:220px;object-fit:contain"><h3 class="ferry-h4">Read the record</h3><p class="ferry-small ferry-muted">Control code, alarm history and drawings, read together.</p></a>
    <a class="ferry-card ferry-lift" href="#" style="display:grid;gap:14px"><img class="ferry-card-media" src="~/assets/illustrations/ferry-illustration-cutaway-09-preview.webp" alt="" style="height:220px;object-fit:contain"><h3 class="ferry-h4">Trace the finding</h3><p class="ferry-small ferry-muted">Every conclusion links back to the tag and the page.</p></a>
    <a class="ferry-card ferry-lift" href="#" style="display:grid;gap:14px"><img class="ferry-card-media" src="~/assets/illustrations/ferry-illustration-cutaway-10-preview.webp" alt="" style="height:220px;object-fit:contain"><h3 class="ferry-h4">Hand it to the team</h3><p class="ferry-small ferry-muted">In the language the people on site already use.</p></a>
  </div>
</section>
<section class="ferry-section on-ink" style="display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:64px" >
  <h2 class="ferry-h2" data-motion="mask">Forty minutes to root cause, with the working shown.</h2>
  <div data-motion="stagger" style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px" class="xw-3">
    <div style="border-top:1px solid var(--border);padding-top:16px"><p style="font:400 56px/1 var(--font-slab);margin:0">900</p><p class="ferry-small ferry-muted">Alarms a shift, read in order.</p></div>
    <div style="border-top:1px solid var(--border);padding-top:16px"><p style="font:400 56px/1 var(--font-slab);margin:0">11</p><p class="ferry-small ferry-muted">Days of investigation before Ferry.</p></div>
    <div style="border-top:1px solid var(--border);padding-top:16px"><p style="font:400 56px/1 var(--font-slab);margin:0">40</p><p class="ferry-small ferry-muted">Minutes with it.</p></div>
  </div>
</section>
<section class="ferry-section" style="display:grid;gap:48px">
  <div class="ferry-section-header" data-motion="stagger"><h2 class="ferry-h2">Two stages, one team.</h2></div>
  <ol class="ferry-steps" data-motion="stagger"><li><h3 class="ferry-h5">Proof of Concept</h3><p class="ferry-small ferry-muted">Six weeks on one line, with read-only access.</p></li><li><h3 class="ferry-h5">Deployment</h3><p class="ferry-small ferry-muted">Every line on the site, with your engineers.</p></li></ol>
  <div style="max-width:760px">
    <details class="ferry-collapsible" name="xw"><summary>Does Ferry replace our MES?</summary><div>No. Ferry reads from the systems you already run and writes back only where you allow it.</div></details>
    <details class="ferry-collapsible" name="xw"><summary>Where does our data live?</summary><div>In your cloud tenancy or on site. It never trains a shared model.</div></details>
  </div>
</section>
<section class="ferry-section" style="padding-top:0">
  <div class="ferry-cta-band" data-motion="rise"><div style="display:grid;gap:24px;justify-items:start"><h2 class="ferry-h2">Ready to scale?</h2><p class="ferry-standfirst" style="color:#41503A">Turn complexity into clarity and solve your most critical operational challenges.</p><a class="ferry-btn" href="#">Talk to us</a></div><img src="~/assets/illustrations/ferry-illustration-cutaway-08-preview.webp" alt=""></div>
</section>
<footer class="ferry-footer-field" style="padding:56px var(--section-x) 40px;display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap"><img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:28px"><span class="ferry-caption" style="color:#41503A">© 2026 Ferry</span></footer>"""
    css = ".xw-nav a{color:inherit;text-decoration:none}@media(max-width:900px){.xw-nav{display:none!important}.g-stage .ferry-section[style*='grid-template-columns'],.xw-3{grid-template-columns:1fr!important}}"
    example("website", "Website page", "A page built from the website's blocks: nav, hero, section header, illustration card, linked cards, an ink statement band, steps, FAQ, CTA band and footer, with the entrances.",
            note("The motion plays as you scroll. Press Replay motion to see it again."), site, css)

    # ------------------------------------------------------------ dashboard
    dash = """
<div class="xd" style="display:grid;grid-template-columns:64px minmax(0,1fr) 340px;min-height:820px;background:var(--canvas)">
  <nav class="ferry-rail" aria-label="Product"><img src="~/assets/logo/ferry-mark-dark.svg" alt="Ferry" style="width:28px;margin-bottom:14px"><a href="#" aria-current="page" data-tooltip="Overview" data-side="right">OV</a><a href="#" data-tooltip="Lines" data-side="right">LN</a><a href="#" data-tooltip="Plans" data-side="right">PL</a><a href="#" data-tooltip="Agents" data-side="right">AG</a></nav>
  <main style="padding:28px 32px;display:grid;gap:24px;align-content:start">
    <div style="display:flex;justify-content:space-between;gap:16px;align-items:start;flex-wrap:wrap">
      <div style="display:grid;gap:8px"><ol class="ferry-breadcrumb"><li><a href="#">Ardleigh</a></li><li><a href="#">Bottling</a></li><li aria-current="page">Shift A</li></ol><h1 class="ferry-h3">Line 82 · Labeller stop</h1></div>
      <span class="ferry-badge ferry-badge--outline" style="border-color:#9B3A2A;color:#9B3A2A">Labeller stopped</span>
    </div>
    <div class="ferry-chips" role="group" aria-label="Range" data-single><button class="ferry-chip" type="button" aria-pressed="true">This shift</button><button class="ferry-chip" type="button" aria-pressed="false">Today</button><button class="ferry-chip" type="button" aria-pressed="false">Week</button></div>
    <div class="ferry-metrics">
      <div class="ferry-metric"><span class="ferry-metric-name">1109 Contiform</span><span class="ferry-metric-title">Preformer</span><span class="ferry-marker ferry-marker--live">Running · 100.2%</span><span class="ferry-metric-value">29,047<small>bph</small></span></div>
      <div class="ferry-metric"><span class="ferry-metric-name">1120 Filler</span><span class="ferry-metric-title">Filler</span><span class="ferry-marker ferry-marker--live">Running · 99.3%</span><span class="ferry-metric-value">28,784<small>bph</small></span></div>
      <div class="ferry-metric"><span class="ferry-metric-name">1110 Labeller</span><span class="ferry-metric-title">Labeller</span><span class="ferry-marker ferry-marker--stopped">Stopped · 0.0%</span><span class="ferry-metric-value">0<small>bph</small></span></div>
      <div class="ferry-metric"><span class="ferry-metric-name">1116 Packer</span><span class="ferry-metric-title">Tray Packer</span><span class="ferry-marker">Starved · 0.0%</span><span class="ferry-metric-value">0<small>bph</small></span></div>
      <div class="ferry-metric"><span class="ferry-metric-name">1100 Palletiser</span><span class="ferry-metric-title">Palletiser</span><span class="ferry-marker ferry-marker--live">Running · 100.2%</span><span class="ferry-metric-value">29,049<small>bph</small></span></div>
    </div>
    <div class="xd-2" style="display:grid;grid-template-columns:1fr 1fr;gap:24px">
      <div class="ferry-card" style="border:1px solid var(--rule)" data-chart='{"title":"Rate against baseline","type":"line","labels":["06:00","07:00","08:00","09:00","10:00"],"series":[{"name":"Line 82","values":[98,101,100,99,72]},{"name":"Line 7","values":[95,96,97,99,98]}],"unit":"%","xLabel":"Time"}'></div>
      <div class="ferry-card" style="border:1px solid var(--rule)" data-chart='{"title":"Stops by machine, last 4 weeks","type":"bar","labels":["Wk 40","Wk 41","Wk 42","Wk 43"],"series":[{"name":"Labeller","values":[9,7,4,2]},{"name":"Filler","values":[3,4,3,2]},{"name":"Packer","values":[2,1,2,1]}],"xLabel":"Week"}'></div>
    </div>
    <div class="ferry-table-wrap"><table class="ferry-table"><caption>Plan</caption><thead><tr><th>Time</th><th>Task</th><th>Area</th><th class="num">In (min)</th></tr></thead><tbody><tr><td class="ferry-num">10:30</td><td>Preform change 0.5 → 1.15 L</td><td>Preformer</td><td class="num">23</td></tr><tr><td class="ferry-num">11:15</td><td>VW 1.15 L production</td><td>Line</td><td class="num">68</td></tr><tr><td class="ferry-num">11:15</td><td>First-off quality check</td><td>Quality</td><td class="num">68</td></tr></tbody></table></div>
  </main>
  <aside style="border-left:1px solid var(--rule);background:var(--surface-paper);padding:24px;display:grid;gap:20px;align-content:start">
    <div style="display:flex;justify-content:space-between;align-items:center"><h2 class="ferry-h5">Line agent</h2><span class="ferry-badge">Asking</span></div>
    <div class="ferry-trace">
      <div class="ferry-trace-step"><span class="ferry-trace-time">10:07:00 · line agent</span>Monitoring Line 82: five machines, VW 0.5 L at 29,000 bph.</div>
      <div class="ferry-trace-step ferry-trace-step--event"><span class="ferry-trace-time">10:07:15</span><span class="ferry-trace-kind">Trigger</span><span class="ferry-trace-kind" style="color:var(--text-ink)">Line stop · Labeller</span></div>
      <div class="ferry-trace-call"><b>read</b> line_events · Labeller stop, reject bin</div>
      <div class="ferry-trace-step"><span class="ferry-trace-time">10:07:15 · line agent</span>Labeller stopped with bottles in the reject bin. Downstream will starve within seconds.</div>
      <div class="ferry-trace-call"><b>publish</b> operator screen · question</div>
    </div>
    <fieldset class="ferry-fieldset"><legend>What do you see on the rejected bottles?</legend><div class="ferry-choices" style="grid-template-columns:1fr">
      <label class="ferry-choice"><input type="radio" name="xd"><b>No labels</b><span>Bare bottles in the reject bin</span></label>
      <label class="ferry-choice"><input type="radio" name="xd" checked><b>Doubled labels</b><span>Two labels on one bottle</span></label>
      <label class="ferry-choice"><input type="radio" name="xd"><b>Labels falling off</b><span>Loose or peeling labels</span></label>
    </div></fieldset>
    <button class="ferry-btn" type="button" data-toast='{"title":"Answer sent to the line agent","tone":"success"}'>Send answer</button>
  </aside>
</div>"""
    css = "@media(max-width:1100px){.xd{grid-template-columns:64px minmax(0,1fr)!important}.xd>aside{grid-column:1/-1;border-left:0!important;border-top:1px solid var(--rule)}.xd-2{grid-template-columns:1fr!important}}@media(max-width:640px){.xd{grid-template-columns:minmax(0,1fr)!important}.xd>.ferry-rail{flex-direction:row;justify-content:flex-start;width:auto;height:auto;border-right:0;border-bottom:1px solid var(--rule);padding:10px 16px}.xd>.ferry-rail img{margin:0 8px 0 0!important}.xd>.ferry-rail a{flex:none}.xd>main{padding:20px 16px!important}}"
    example("dashboard", "Dashboard", "A product screen: the rail, a line overview with live tiles, two charts with table views, the plan, and the agent panel asking the operator a question.",
            note("Every value here is fictional, as in the product films. Charts switch to tables; the answer sends a toast."), dash, css)
