"""Image library and image prompts: every Ferry image live on deployferry.io and careers.deployferry.io plus the
brand set, tagged, with where it is used and the gem that makes more like it."""
import json
from kit import *
from gems import GEMS, GEM_BY_STYLE, GEM_URL, full

USED = json.loads((ROOT / "build/library-used.json").read_text())

# key (file stem without ferry-), title, style, tags
_I = "illustration-"
RAW = [
    # cutaways
    (_I + "cutaway-01", "Control room building", "Cutaway", "control room"),
    (_I + "cutaway-02", "Labeller", "Cutaway", "packaging"),
    (_I + "cutaway-03", "Emergency stop", "Cutaway", "safety, controls"),
    (_I + "cutaway-04", "Motor and drive", "Cutaway", "drives"),
    (_I + "cutaway-05", "Turbine", "Cutaway", "energy"),
    (_I + "cutaway-06", "Rotary filler", "Cutaway", "bottling"),
    (_I + "cutaway-07", "Bottling line", "Cutaway", "bottling, packaging"),
    (_I + "cutaway-08", "Label printer", "Cutaway", "printing"),
    (_I + "cutaway-09", "Silos and elevator", "Cutaway", "process"),
    (_I + "cutaway-10", "Process column", "Cutaway", "process"),
    (_I + "cutaway-11", "Distribution centre", "Cutaway", "logistics"),
    (_I + "cutaway-11-a", "Labeller build, step 1", "Cutaway", "packaging, sequence"),
    (_I + "cutaway-11-b", "Labeller build, step 2", "Cutaway", "packaging, sequence"),
    (_I + "cutaway-11-c", "Labeller build, step 3", "Cutaway", "packaging, sequence"),
    (_I + "exploded-01", "Dosing hopper", "Exploded", "process"),
    (_I + "exploded-02", "Label printer", "Exploded", "printing"),
    (_I + "exploded-03", "Operator desk", "Exploded", "control room"),
    (_I + "exploded-04", "Filling module", "Exploded", "bottling"),
    (_I + "object-sensor", "Sensor", "Fine line", "measurement, field"),
    (_I + "object-gear-motor", "Gear motor", "Fine line", "drives"),
    (_I + "object-control-cabinet", "Control cabinet", "Fine line", "controls"),
    (_I + "object-field-backpack", "Field backpack", "Fine line", "field, team"),
    # icons
    ("icon-alarm", "Alarm", "Icon", "safety, alerts"),
    ("icon-cursor", "Cursor", "Icon", "software"),
    ("icon-document", "Document", "Icon", "documents"),
    ("icon-gauge", "Gauge", "Icon", "measurement, data"),
    ("icon-lock", "Lock", "Icon", "security"),
    ("icon-binder", "Binder", "Icon", "documents"),
    ("icon-server-stack", "Server stack", "Icon", "infrastructure, data"),
    ("icon-hard-hat", "Hard hat", "Icon", "safety, team"),
    ("icon-layered-frame", "Layered frame", "Icon", "infrastructure"),
    ("icon-bar-blocks", "Bar blocks", "Icon", "data"),
    ("icon-monitor-trend", "Monitor trend", "Icon", "data, software"),
    ("icon-magnifier", "Magnifier", "Icon", "data"),
    ("icon-governor", "Governor", "Icon", "controls, drives"),
    # photography
    ("photography-in-motion-01", "Bottling line walk", "In motion", "bottling"),
    ("photography-in-motion-02", "Lathe pass", "In motion", "machining"),
    ("photography-in-motion-03", "Robot cell", "In motion", "machining, automation"),
    ("photography-in-motion-04", "Process hall gangway", "In motion", "process"),
    ("photography-machine-shop-gangway", "Machine shop gangway", "In motion", "machining"),
    ("photography-kiln-walkway", "Kiln walkway", "In motion", "heavy industry, process"),
    ("photography-mill-gangway", "Mill gangway", "In motion", "heavy industry"),
    ("photography-control-room-day", "Control room, day", "In motion", "control room"),
    ("photography-site-walk-team", "Site walk", "In motion", "team, machining"),
    ("photography-team-on-the-floor", "Team on the floor", "In motion", "team, automation"),
    ("photography-machine-hall", "Machine hall", "Documentary", "machining"),
    ("photography-warehouse-forklift", "Warehouse forklift", "Documentary", "logistics"),
    ("photography-refinery-at-dusk", "Refinery at dusk", "Documentary", "energy, exterior"),
    ("photography-plant-hall-wide", "Plant hall", "Documentary", "heavy industry"),
    ("photography-valve-check-tablet", "Valve check", "Documentary", "process, data, field"),
    ("photography-machine-shop-crew", "Machine shop crew", "Documentary", "machining, team"),
    ("photography-line-walkthrough", "Line walkthrough", "Documentary", "team, process"),
    ("photography-control-room-night", "Control room, night", "Documentary", "control room, data"),
    ("photography-workshop-planning", "Workshop planning", "Documentary", "team, planning"),
    ("photography-site-visit", "Site visit", "Documentary", "team, automation"),
    ("photography-mezzanine-overview", "Mezzanine", "Documentary", "team, automation"),
    ("photography-dashboard-review", "Dashboard review", "Documentary", "data, field"),
    ("photography-whiteboard-sketch", "Whiteboard", "Documentary", "planning"),
    ("photography-floor-standup", "Floor stand-up", "Documentary", "team, automation"),
    ("photography-floor-briefing", "Floor briefing", "Documentary", "team, machining"),
    ("photography-coffee-conversation", "Coffee conversation", "Documentary", "team"),
    ("photography-archive-engine-house", "Engine house", "Archive", "heavy industry, history"),
]

TYPE = {"illustration": "Illustration", "icon": "Icon", "photography": "Photography"}
FOLDER = {"illustration": "illustrations", "icon": "icons", "photography": "photography"}


def _item(key, title, style, tags):
    kind = key.split("-")[0]
    folder = FOLDER[kind]
    ext = ".jpg" if kind == "photography" else ".webp"
    full_ = f"assets/{folder}/ferry-{key}{ext}"
    return dict(key=key, title=title, style=style, kind=kind, type=TYPE[kind], tags=[t.strip() for t in tags.split(",")],
                full=full_, preview=f"assets/{folder}/ferry-{key}-preview.webp", used=USED.get(key, []), gem=GEM_BY_STYLE.get(style))


LIB = [_item(*r) for r in RAW]
BY_KEY = {x["key"]: x for x in LIB}
TAGS = sorted({t for x in LIB for t in x["tags"]})


def _page_label(u):
    host, _, path = u.partition("/")
    if host.startswith("careers"):
        return "Careers" + (" / " + path.strip("/").replace("-", " ") if path.strip("/") else "")
    return path.strip("/").split("/")[-1].replace("-", " ").capitalize()[:42] or "Home"


def lib_tile(x, search=True):
    ground, ar, fill = ("", "4/3", True) if x["kind"] == "photography" else ("g-white" if x["key"].endswith(("backpack", "gear-motor", "control-cabinet")) else "g-stone", "1/1" if x["kind"] == "icon" else "4/3", False)
    m = meta(x["full"])
    size = f'{m["w"]}×{m["h"]}' if "w" in m else ""
    line = " · ".join(b for b in [x["style"], m["ext"], size, human(m["bytes"])] if b)
    tags = '<div class="g-tags">' + "".join(f"<span>{t}</span>" for t in x["tags"]) + "</div>"
    used = ""
    if x["used"]:
        links = ", ".join(f'<a class="ferry-link" href="https://{u}" target="_blank" rel="noopener">{_page_label(u)}</a>' for u in x["used"][:4])
        more = f" and {len(x['used']) - 4} more" if len(x["used"]) > 4 else ""
        used = f'<p class="g-used">Used on {links}{more}</p>'
    acts = dl(x["full"], "Full") + dl(x["preview"], "Preview")
    if x["gem"]:
        acts += f'<a class="g-pill" href="~/resources/prompts/#{x["gem"]}">Make one like this</a>'
    text = " ".join([x["title"], x["style"], x["type"], " ".join(x["tags"])]).lower()
    img = f'<img src="~/{x["preview"]}" alt="{E(x["title"])}" loading="lazy">'
    return (f'<div class="g-tile" data-item data-type="{x["kind"]}" data-tags="{" ".join(slug(t) for t in x["tags"])}" data-text="{E(text)}">'
            f'<div class="g-plate {ground} {"g-fill" if fill else ""}" style="--ar:{ar}">{img}</div>'
            f'<h3>{x["title"]}</h3><div class="g-meta">{line}</div>{tags}{used}<div class="g-acts">{acts}</div></div>')


def library_grid(items, c=3, filters=True, types=True):
    """A filterable grid: type chips, subject chips and a search field over library tiles."""
    head = ""
    if filters:
        kinds = sorted({x["kind"] for x in items}, key=list(TYPE).index)
        tags = sorted({t for x in items for t in x["tags"]})
        chip = lambda g, v, label, on=False: f'<button class="ferry-chip ferry-chip--plain" type="button" data-filter="{g}" data-value="{v}" aria-pressed="{str(on).lower()}">{label}</button>'
        type_row = ('<div class="ferry-chips" role="group" aria-label="Type">' + chip("type", "", "All", True) + "".join(chip("type", k, TYPE[k] + ("s" if k != "photography" else "")) for k in kinds) + "</div>") if types and len(kinds) > 1 else ""
        tag_row = '<div class="ferry-chips g-tagchips" role="group" aria-label="Subject">' + "".join(chip("tags", slug(t), t) for t in tags) + "</div>"
        head = (f'<div class="g-filters">{type_row}<input class="ferry-input" type="search" placeholder="Search by name, style or subject" aria-label="Search images" data-filter-q>'
                f'{tag_row}<p class="g-meta" data-filter-count aria-live="polite"></p></div>')
    return (f'<div data-filter-root>{head}<div class="g-grid" style="--c:{c}">{"".join(lib_tile(x) for x in items)}</div>'
            f'<p class="g-note" data-filter-empty hidden>Nothing matches. Clear a filter, or make one with the <a class="ferry-link" href="~/resources/prompts/">image prompts</a>.</p></div>')


def _gem_json():
    data = {g["key"]: dict(name=g["name"], url=GEM_URL + g["id"], prompt=g["prompt"], slots=[dict(id=a, label=b, eg=c) for a, b, c in g["slots"]], accent=g.get("accent", False)) for g in GEMS}
    return json.dumps(data).replace("</", "<\\/")


def build_library():
    n_site = sum(1 for x in LIB if x["used"])
    body = "".join([
        f'<p class="g-lede">{len(LIB)} images: the brand set plus every drawing, icon and photograph live on deployferry.io and careers.deployferry.io. Filter by type or subject, then download the full file or a screen preview. Under each image, Make one like this opens the prompt that made it.</p>',
        library_grid(LIB, 3),
        sec("Before you use one", rules([
            "<b>Use the preview</b> (1200px wide at most) on screens and the full file in print.",
            "<b>One image per idea.</b> A photo and an illustration never compete on one screen.",
            "<b>Reuse is fine.</b> An image already on the website can go in a deck or a post. Check the used-on pages so two pieces side by side don't repeat one.",
            "<b>The engine house</b> is an archive photograph. Use it only for history and mission copy."])),
    ])
    page("resources/library/", "Image library", "Resources", "Every Ferry drawing, icon and photograph, tagged, with where it is used and the prompt that makes more.", body,
         kw="images library photos illustrations icons tags download generated ai gemini", short="Image library")

    # ------------------------------------------------------------ prompts
    chips = "".join(f'<button class="ferry-chip" type="button" data-gem="{g["key"]}" aria-pressed="{str(i == 0).lower()}">{g["title"]}</button>' for i, g in enumerate(GEMS))
    builder = (f'<div class="g-builder" data-builder><div class="ferry-chips" role="group" aria-label="Style">{chips}</div><div class="g-slots" data-slots></div>'
               f'<div class="g-prompt"><pre data-out></pre><div class="g-acts" style="margin:0"><button class="g-pill" type="button" data-copy-text="" data-out-copy>Copy prompt</button>'
               f'<a class="g-pill" data-out-gem href="#" target="_blank" rel="noopener">Open the gem ↗</a></div></div></div>'
               f'<script type="application/json" id="g-gems">{_gem_json()}</script>')
    secs = []
    for g in GEMS:
        ex = [BY_KEY[k] for k in g["examples"] if k in BY_KEY]
        thumbs = '<div class="g-grid" style="--c:4">' + "".join(
            f'<div class="g-plate {"g-fill" if x["kind"] == "photography" else ("g-white" if x["key"].endswith(("backpack", "gear-motor", "control-cabinet")) else "g-stone")}" style="--ar:{"4/3" if x["kind"] != "icon" else "1/1"}"><img src="~/{x["preview"]}" alt="{E(x["title"])}" loading="lazy"></div>' for x in ex) + "</div>"
        text = full(g)
        blanks = ", ".join(f"<b>{lab}</b> (for example, {eg})" for _, lab, eg in g["slots"])
        info = (f'<dl class="g-facts"><dt>Makes</dt><dd>{g["makes"]}</dd><dt>Use it for</dt><dd>{g["use"]}</dd><dt>Fill in</dt><dd>{blanks}{". Leave the sage line out when the icon has no working part." if g.get("accent") else ""}</dd>'
                f'<dt>Gem</dt><dd><a class="ferry-link" href="{GEM_URL + g["id"]}" target="_blank" rel="noopener">{g["name"]}</a></dd></dl>')
        pr = f'<details class="g-full"><summary>Full prompt</summary><div class="g-prompt"><pre>{E(text)}</pre><div class="g-acts" style="margin:0">{copytext(text, "Copy full prompt")}</div></div></details>'
        secs.append(sec(g["title"], thumbs + info + pr, id=g["key"]))
    body = "".join([
        f'<p class="g-lede">Every Ferry drawing, icon and photograph in the <a class="ferry-link" href="~/resources/library/">image library</a> was made with one of five Gemini gems. Use the gem if it is shared with you. If not, copy its prompt into Gemini or another image model and fill in the blanks.</p>',
        sec("Make a prompt", builder, sub="Pick a style, describe the subject, copy the prompt."),
        *secs,
        sec("Before you publish a generated image", rules([
            "<b>Check it against a library image</b> of the same style, side by side. Palette, light from the upper left and line weight should match.",
            "<b>One part in sage.</b> Drawings with sage on more than one part, or no sage, go back.",
            "<b>No text in the image.</b> Not in drawings, and no legible signs or screens in photographs.",
            "<b>Hard hats and hi-vis</b> worn correctly on every person on a plant floor.",
            "<b>No real customer sites or logos.</b> Generated plants stay anonymous.",
            "<b>Send new images to the design team</b> before they go on the website, so they join the library with tags."])),
    ])
    page("resources/prompts/", "Image prompts", "Resources", "The five Gemini gems behind every Ferry image, with full prompts you can copy and a builder that fills in the blanks.", body,
         kw="prompts gemini gem ai generate image photography illustration icon midjourney", short="Image prompts")
