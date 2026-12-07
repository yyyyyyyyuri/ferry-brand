"""Engine for the Ferry brand guide: page registry, shared chrome, helpers, and the agent files.
Pages hold root-relative links written as ~/path; render() rewrites them per page depth."""
import html, json, re, subprocess, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://brand.deployferry.io"
GITHUB = "https://yyyyyyyyuri.github.io/ferry-brand"  # GitHub Pages without the custom domain
DOMAIN_LIVE = False  # once brand.deployferry.io resolves: flip to True and put the CNAME file back (brand.deployferry.io)
SITE = DOMAIN if DOMAIN_LIVE else GITHUB
E = html.escape
PAGES = []          # dicts: path, title, group, desc, body, kw, short
COMPONENTS = []     # component definitions, also written as markdown
MODE = {"artifact": False}

# ---------------------------------------------------------------- tokens
LIGHT = """  --canvas: #F4F2EC; --surface-card: #FFFFFF; --surface-paper: #FCFCF4; --surface-sand: #E5DDD5; --surface-stone: #ECE9E4;
  --ink: #2B2C30; --ink-deep: #101319; --text-ink: #2B2C30; --text-muted: #615E5E; --disabled: #98918C; --text-on-dark: #FCFCF4;
  --rule: #ECE9E4; --border: #D0CAC4; --border-strong: #B3AAA3;
  --mark: #5B6F53; --mark-strong: #41503A; --mark-field: #5B6F53; --mark-wash: #EFF3ED; --mark-wash-border: #DEE6DB; --mark-on-ink: #A9B9A2;
  --brand-field: #748B6A; --footer-field: #A9B9A2;
  --annotation: #A46F51; --annotation-strong: #83583F; --note-wash: #F6EEEA; --note-border: #DCC5B7;
  --data: #617E94; --data-text: #4C6475; --info-wash: #ECF0F3; --info-border: #BECBD5;
  --state-success: #5B6F53; --state-warning: #83583F; --state-error: #9B3A2A; --error-wash: #F9EEEB;
  --action: #2B2C30; --action-text: #FCFCF4; --action-hover: #A9B9A2;
  --btn-bg: #2B2C30; --btn-fg: #FCFCF4; --btn-bg-hover: #A9B9A2; --btn-fg-hover: #2D3928;
  --btn2-bg: rgba(236, 233, 228, .5); --btn2-fg: #615E5E; --btn2-bg-hover: #ECE9E4; --btn2-fg-hover: #2B2C30;
  --btn3-fg: #83583F; --btn3-fg-hover: #5C3F2E; --btn-disabled-bg: #ECE9E4; --btn-disabled-fg: #98918C;
  --field-bg: #FFFFFF; --field-border: #B3AAA3; --field-border-hover: #2B2C30; --field-disabled-bg: #ECE9E4;
  --overlay-bg: #FFFFFF; --overlay-border: #ECE9E4; --overlay-shadow: 0 1px 2px rgba(16, 19, 25, .06), 0 8px 24px rgba(16, 19, 25, .10);
  --menu-hover: #F4F2EC; --tooltip-bg: #2B2C30; --tooltip-fg: #FCFCF4; --skeleton: #D0CAC4;
  --chart-1: #748B6A; --chart-2: #617E94; --chart-3: #A46F51; --chart-4: #B3AAA3; --chart-5: #C6D2C1; --chart-6: #BECBD5;
  --lift-shadow: #94634A;"""
DARK = """  --canvas: #2B2C30; --surface-card: #2B2C30; --surface-paper: #333438; --surface-sand: #464547; --surface-stone: #464547;
  --text-ink: #FCFCF4; --text-muted: #D0CAC4; --disabled: #7D7875;
  --rule: #464547; --border: #7D7875; --border-strong: #98918C;
  --mark: #A9B9A2; --mark-strong: #DEE6DB; --mark-field: #748B6A; --mark-wash: #2D3928; --mark-wash-border: #41503A;
  --annotation: #C8A692; --annotation-strong: #C8A692; --note-wash: #3F2D22; --note-border: #5C3F2E;
  --data: #9DB0BE; --data-text: #9DB0BE; --info-wash: #283239; --info-border: #4C6475;
  --state-success: #A9B9A2; --state-warning: #C8A692; --state-error: #D47A66; --error-wash: #3A2620;
  --action: #FCFCF4; --action-text: #2B2C30; --action-hover: #A9B9A2;
  --btn-bg: #FCFCF4; --btn-fg: #2B2C30; --btn-bg-hover: #A9B9A2; --btn-fg-hover: #2D3928;
  --btn2-bg: rgba(252, 252, 244, .12); --btn2-fg: #D0CAC4; --btn2-bg-hover: rgba(252, 252, 244, .2); --btn2-fg-hover: #FCFCF4;
  --btn3-fg: #C8A692; --btn3-fg-hover: #DCC5B7; --btn-disabled-bg: #464547; --btn-disabled-fg: #7D7875;
  --field-bg: #101319; --field-border: #7D7875; --field-border-hover: #FCFCF4; --field-disabled-bg: #464547;
  --overlay-bg: #101319; --overlay-border: #7D7875; --overlay-shadow: 0 1px 2px rgba(0, 0, 0, .30), 0 8px 24px rgba(0, 0, 0, .40);
  --menu-hover: #2B2C30; --tooltip-bg: #FCFCF4; --tooltip-fg: #2B2C30; --skeleton: #464547;
  --chart-1: #A9B9A2; --chart-2: #9DB0BE; --chart-3: #C8A692; --chart-4: #7D7875; --chart-5: #748B6A; --chart-6: #617E94;
  --lift-shadow: #A8BAA3;"""


def build_css():
    tpl = (ROOT / "build/ferry.tpl.css").read_text()
    out = tpl.replace("/*LIGHT*/", LIGHT).replace("/*DARK*/", DARK)
    (ROOT / "ferry.css").write_text(out)
    return out


# ---------------------------------------------------------------- asset facts
_META_FILE = ROOT / "build/.meta.json"
_meta = json.loads(_META_FILE.read_text()) if _META_FILE.exists() else {}


def human(n):
    return f"{n/1048576:.1f} MB" if n >= 1048576 else f"{max(1, round(n/1024))} KB"


def meta(rel):
    """Facts about a file in the guide: kind, size, pixel size, duration."""
    p = ROOT / rel
    key = f"{rel}:{p.stat().st_mtime_ns}"
    if key in _meta:
        return _meta[key]
    m = {"bytes": p.stat().st_size, "ext": p.suffix[1:].upper()}
    if p.suffix in (".png", ".jpg", ".webp"):
        from PIL import Image
        with Image.open(p) as im:
            m["w"], m["h"] = im.size
    elif p.suffix == ".svg":
        vb = re.search(r'viewBox="([\d.\s-]+)"', p.read_text()).group(1).split()
        m["w"], m["h"] = round(float(vb[2])), round(float(vb[3]))
    elif p.suffix == ".mp4":
        o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(p)], capture_output=True, text=True).stdout
        j = json.loads(o)
        s = j["streams"][0]
        a, b = s["r_frame_rate"].split("/")
        m.update(w=s["width"], h=s["height"], fps=round(int(a) / int(b)), dur=round(float(j["format"]["duration"]), 1))
    _meta[key] = m
    return m


def save_meta():
    _META_FILE.write_text(json.dumps(_meta, indent=0))


def facts(rel, extra=""):
    m = meta(rel)
    bits = [m["ext"]]
    if "w" in m:
        bits.append(f"{m['w']}×{m['h']}")
    if "dur" in m:
        bits.append(f"{m['dur']:g}s · {m['fps']} fps")
    bits.append(human(m["bytes"]))
    if extra:
        bits.append(extra)
    return " · ".join(bits)


# ---------------------------------------------------------------- html helpers
def page(path, title, group, desc, body, kw="", short=None, head_actions=""):
    PAGES.append(dict(path=path, title=title, group=group, desc=desc, body=body, kw=kw, short=short or title, head_actions=head_actions))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def sec(title, body, sub=None, id=None):
    i = id or slug(title)
    return f'<section class="g-sec g-anchor" id="{i}"><h2 class="ferry-h3"><a href="#{i}">{title}</a></h2>{f"<p class=g-sub>{sub}</p>" if sub else ""}{body}</section>'


def h3(t):
    return f'<h3 class="g-h">{t}</h3>'


def prose(*ps):
    return '<div class="g-prose">' + "".join(f"<p>{p}</p>" for p in ps) + "</div>"


def rules(items):
    return '<ul class="g-rules">' + "".join(f"<li>{r}</li>" for r in items) + "</ul>"


def note(t):
    return f'<p class="g-note">{t}</p>'


def dos(do, dont):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return f'<div class="g-dos"><div class="g-do"><h4 class="ferry-marker">Do</h4><ul>{li(do)}</ul></div><div class="g-dont"><h4 class="ferry-marker ferry-marker--note">Don\'t</h4><ul>{li(dont)}</ul></div></div>'


def table(head, rows, cls=""):
    th = "".join(f'<th{" class=num" if h.startswith("#") else ""}>{h.lstrip("#")}</th>' for h in head)
    num = [h.startswith("#") for h in head]
    tb = "".join("<tr>" + "".join(f'<td{" class=num" if num[i] else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="ferry-table-wrap {cls}"><table class="ferry-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'


def hl(src):
    """Tiny HTML and CSS highlighter for code blocks."""
    s = E(src)
    s = re.sub(r"(&lt;!--.*?--&gt;)", r'<span class="c">\1</span>', s, flags=re.S)
    s = re.sub(r"(&lt;/?)([a-zA-Z][\w-]*)", r'\1<span class="t">\2</span>', s)
    s = re.sub(r'(\s)([:@\w-]+)=(&quot;.*?&quot;)', r'\1<span class="a">\2</span>=<span class="s">\3</span>', s)
    return s


def clean(src):
    return textwrap.dedent(src).strip("\n")


def code(src, lang="html", copy=True):
    src = clean(src)
    body = hl(src) if lang == "html" else E(src)
    btn = '<button class="g-pill g-copy" type="button" data-copy-code>Copy</button>' if copy else ""
    return f'<div class="g-codeblock">{btn}<pre class="g-code" data-lang="{lang}">{body}</pre></div>'


GROUNDS = [("", "Page"), ("on-light", "Light"), ("on-ink", "Dark"), ("on-sage", "Sage")]


def demo(src, layout="", ground="", show_code=True, grounds=True, replay=False, open_code=False, style="", source=None):
    """A live example on a plate, with its own ground switch and its code."""
    src = clean(src)
    shown = (clean(source) if source else src).replace("~/", SITE + "/")
    gb = ""
    if grounds:
        gb = '<div class="g-grounds" role="group" aria-label="Ground">' + "".join(
            f'<button class="g-pill" type="button" data-ground="{g}" aria-pressed="{"true" if g == ground else "false"}">{n}</button>' for g, n in GROUNDS) + "</div>"
    tools = ""
    if replay:
        tools += '<button class="g-pill" type="button" data-replay>Replay</button>'
    if show_code:
        tools += f'<button class="g-pill" type="button" data-show-code aria-pressed="{str(open_code).lower()}">{"Hide code" if open_code else "Show code"}</button><button class="g-pill" type="button" data-copy-code>Copy code</button>'
    bar = f'<div class="g-bar">{gb or "<span></span>"}<div class="g-tools">{tools}</div></div>' if (gb or tools) else ""
    pre = f'<pre class="g-code"{"" if open_code else " hidden"}>{hl(shown)}</pre>' if show_code else ""
    cls = " ".join(["g-stage", ground] + [f"g-{x}" for x in layout.split()])
    return f'<div class="g-demo"><div class="{cls}" style="{style}">{src}</div>{bar}{pre}</div>'


def dl(path, label=None):
    label = label or Path(path).suffix[1:].upper()
    return f'<a class="ferry-btn ferry-btn--secondary ferry-btn--sm" href="~/{path}" download data-dl>{label}<span aria-hidden="true">↓</span></a>'


def openlink(path, label="Open"):
    return f'<a class="ferry-btn ferry-btn--secondary ferry-btn--sm" href="~/{path}" target="_blank" rel="noopener">{label}<span aria-hidden="true">↗</span></a>'


def copysrc(path, label="Copy"):
    return f'<button class="ferry-btn ferry-btn--secondary ferry-btn--sm" type="button" data-copy-src="~/{path}" data-copy-label="Copied">{label}</button>'


def copytext(text, label="Copy"):
    return f'<button class="ferry-btn ferry-btn--secondary ferry-btn--sm" type="button" data-copy-text="{E(text)}">{label}</button>'


def tile(img, title, meta_line="", note_="", acts="", ground="", ar="16/10", fill=False, alt=None, video=None, poster=None):
    if video:
        media = f'<video src="~/{video}" poster="~/{poster}" muted loop playsinline preload="none" data-autoplay></video>'
    else:
        media = f'<img src="~/{img}" alt="{E(alt if alt is not None else title)}" loading="lazy">'
    return (f'<div class="g-tile"><div class="g-plate {ground} {"g-fill" if fill else ""}" style="--ar:{ar}">{media}</div>'
            f'<h3>{title}</h3>{f"<div class=g-meta>{meta_line}</div>" if meta_line else ""}{f"<p>{note_}</p>" if note_ else ""}'
            f'{f"<div class=g-acts>{acts}</div>" if acts else ""}</div>')


def grid(items, c=3):
    return f'<div class="g-grid" style="--c:{c}">' + "".join(items) + "</div>"


def card(href, visual, title, text, ground=""):
    return f'<a class="g-card" href="~/{href}"><div class="g-plate {ground}">{visual}</div><h3>{title}</h3><p>{text}</p></a>'


def mini(href, title, text):
    return f'<a href="~/{href}"><b>{title}</b><span>{text}</span></a>'


def frame(w, h, inner, cls=""):
    """Exact-size artwork scaled to the column."""
    return f'<div class="g-frame {cls}" data-w="{w}" data-h="{h}"><div>{inner}</div></div>'


# ---------------------------------------------------------------- navigation
NAV = [
    ("Start", ["", "agents/"]),
    ("Overview", ["overview/rationale/", "overview/logo/", "overview/colour/", "overview/type/", "overview/layout/", "overview/iconography/", "overview/illustration/", "overview/photography/", "overview/motion/", "overview/product-ui/", "overview/data-viz/", "overview/voice/"]),
    ("Resources", ["resources/logos/", "resources/fonts/", "resources/colour/", "resources/library/", "resources/prompts/", "resources/illustrations/", "resources/icons/", "resources/photography/", "resources/figures/", "resources/motion/", "resources/product/films/", "resources/product/stills/", "resources/skills/", "resources/social/", "resources/templates/", "resources/email-signature/"]),
    ("Components", "COMPONENTS"),
    ("Examples", ["examples/kit/", "examples/website/", "examples/dashboard/", "examples/deck/", "examples/social/", "examples/report/"]),
]
COMPONENT_CATS = ["Foundations", "Actions", "Forms", "Feedback", "Overlays", "Display", "Product", "Website"]


def nav_html(current):
    by = {p["path"]: p for p in PAGES}
    out = ['<nav class="g-nav" aria-label="Guide">']
    for g, items in NAV:
        out.append(f"<div><h4>{g}</h4><ul>")
        if items == "COMPONENTS":
            out.append(_li("components/", "All components", current))
            for cat in COMPONENT_CATS:
                cs = [c for c in COMPONENTS if c["cat"] == cat]
                if not cs:
                    continue
                op = any(current == f"components/{c['slug']}/" for c in cs)
                out.append(f'<li><details{" open" if op else ""}><summary>{cat}</summary><ul>' + "".join(_li(f"components/{c['slug']}/", c["title"], current) for c in cs) + "</ul></details></li>")
        else:
            for p in items:
                if p in by:
                    out.append(_li(p, by[p]["short"], current))
        out.append("</ul></div>")
    out.append("</nav>")
    return "".join(out)


def _li(path, title, current):
    cur = ' aria-current="page"' if path == current else ""
    return f'<li><a href="~/{path}"{cur}>{E(title)}</a></li>'


# ---------------------------------------------------------------- render
SEARCH_DIALOG = """<dialog class="ferry-command" id="g-search" aria-label="Search the guide">
<input class="ferry-command-input" placeholder="Search pages, components and files" aria-label="Search">
<div class="ferry-command-list"></div>
<div class="ferry-command-foot"><span><span class="ferry-kbd ferry-kbd--key">↑</span> <span class="ferry-kbd ferry-kbd--key">↓</span> to move</span><span><span class="ferry-kbd ferry-kbd--key">↵</span> to open</span><span><span class="ferry-kbd ferry-kbd--key">esc</span> to close</span></div>
</dialog>"""

EARLY = """<script>(function(){var b=document.body,m='system';try{m=localStorage.getItem('ferry-mode')||'system'}catch(e){}var h=document.documentElement.getAttribute('data-theme');var t=m==='system'?(h==='dark'||h==='light'?h:null):m;if(t)b.classList.add(t);if(!matchMedia('(prefers-reduced-motion: reduce)').matches){document.documentElement.classList.add('ferry-motion');setTimeout(function(){if(!window.Ferry)document.documentElement.classList.remove('ferry-motion')},350)}})()</script>"""


def relink(s, depth):
    pre = "../" * depth

    def rep(m):
        attr, rest = m.group(1), m.group(2)
        if MODE["artifact"] and rest.startswith("downloads/") and rest.endswith((".pptx", ".zip")):
            return f'{attr}="{SITE}/{rest}'  # binary downloads stay on the Pages site
        if MODE["artifact"] and (rest == "" or rest.endswith("/")) and not rest.startswith(("assets", "media", "downloads")):
            rest += "index.html"
        return f'{attr}="{pre}{rest}'
    s = re.sub(r'(href|src|poster|data-copy-src|data-src|data-theme-src)="~/([^"#?]*)', rep, s)
    return s


def render_page(p, index_js_ver="1"):
    depth = p["path"].count("/")
    crumbs = "" if p["path"] == "" else f'<ol class="ferry-breadcrumb"><li><a href="~/">Guide</a></li><li>{E(p["group"])}</li></ol>'
    title = "Ferry brand guide" if p["path"] == "" else f'{p["title"]} · Ferry brand guide'
    head = p.get("custom_head")
    hero = head if head else f'<header class="g-head">{crumbs}<h1 class="ferry-h1">{E(p["title"])}</h1><p class="ferry-lead">{p["desc"]}</p>{f"<div class=g-head-actions>{p["head_actions"]}</div>" if p["head_actions"] else ""}</header>'
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(re.sub('<[^>]+>', '', p['desc']))}">
<meta property="og:title" content="{E(title)}">
<meta property="og:image" content="{SITE}/assets/social/ferry-og.png">
<link rel="icon" href="~/assets/favicon/ferry-favicon-dark-512.png">
<link rel="apple-touch-icon" href="~/assets/favicon/ferry-apple-touch-180.png">
<link rel="stylesheet" href="~/ferry.css">
<link rel="stylesheet" href="~/guide.css">
</head>
<body class="ferry system" data-root="{'../' * depth}"{' data-mode="artifact"' if MODE['artifact'] else ''}>
{EARLY}
<div class="g-shell">
<aside class="g-side">
<a class="g-brand" href="~/" aria-label="Ferry brand guide home"><img class="g-logo-l" src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry"><img class="g-logo-d" src="~/assets/logo/ferry-logo-light.svg" alt="Ferry"><span>Brand guide</span></a>
<button class="g-search" type="button" data-search aria-label="Search the guide"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="7" cy="7" r="4.75"/><path d="M10.5 10.5 14 14"/></svg><span>Search</span><span class="ferry-kbd">⌘K</span></button>
<button class="g-pill g-menu" type="button" aria-expanded="false">Menu</button>
{nav_html(p['path'])}
<div class="g-modes" role="group" aria-label="Colour mode"><button type="button" data-mode="system" aria-label="Match the system" title="Match the system"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="8" cy="8" r="5.5"/><path d="M8 2.5v11a5.5 5.5 0 0 0 0-11z" fill="currentColor" stroke="none"/></svg></button><button type="button" data-mode="light" aria-label="Light" title="Light"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="8" cy="8" r="2.75"/><path d="M8 1.5v1.5M8 13v1.5M1.5 8H3M13 8h1.5M3.4 3.4l1.06 1.06M11.54 11.54l1.06 1.06M3.4 12.6l1.06-1.06M11.54 4.46l1.06-1.06"/></svg></button><button type="button" data-mode="dark" aria-label="Dark" title="Dark"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M13.2 9.6A5.5 5.5 0 1 1 6.4 2.8a4.5 4.5 0 0 0 6.8 6.8z"/></svg></button></div>
</aside>
<main class="g-main" id="main">
{hero}
{p['body']}
</main>
</div>
{SEARCH_DIALOG}
<script src="~/search-index.js"></script>
<script src="~/ferry.js"></script>
<script src="~/guide.js"></script>
</body>
</html>
"""
    return relink(doc, depth)


def write_site(out_root=None):
    out_root = Path(out_root or ROOT)
    for p in PAGES:
        d = out_root / p["path"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(render_page(p))
    idx = [dict(t=p["title"], g=p["group"], u=p["path"], k=re.sub("<[^>]+>", "", p["desc"] + " " + p["kw"])[:240], s=p["group"] if p["group"] != "Components" else next((c["cat"] for c in COMPONENTS if f"components/{c['slug']}/" == p["path"]), "")) for p in PAGES]
    (out_root / "search-index.js").write_text("window.FERRY_INDEX=" + json.dumps(idx, ensure_ascii=False) + ";\n")
