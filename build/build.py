"""Build the Ferry brand guide.  python3 build/build.py [--artifact OUTDIR]"""
import sys, json, shutil, datetime
sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from kit import *
import kit
from components import build_components, write_component_md
from overview import build_overview
from resources import build_resources
from skills import build_skills
from library import build_library, LIB
LIB_BY_FILE = {p: x for x in LIB for p in (x['full'], x['preview'])}
from examples import build_examples_1, write_standalone
from examples2 import build_examples_2

TODAY = datetime.date.today().isoformat()

# what each folder is for, used by catalog.json and llms.txt
USES = [
    ("assets/logo/", "logo", "Logo and mark. dark = ink, for light grounds (default); light = for ink and photographs; green = one-colour sage."),
    ("assets/favicon/", "favicon", "Favicons and the Apple touch icon."),
    ("assets/icons/", "icons", "Drawn icons, isometric, heavy outline. -preview.webp is 1200px or less."),
    ("assets/illustrations/", "illustrations", "Cutaways (a process inside equipment) and exploded views (parts and how they fit). -preview.webp for screens."),
    ("assets/photography/", "photography", "Real plants in motion, portrait 4:5. .jpg full size, -preview.webp for screens."),
    ("assets/product/", "product", "Product stills of Ferry for Operations (fictional Line 82 data)."),
    ("assets/social/", "social", "Share image, 1200×630."),
    ("assets/templates/", "template-previews", "Slide and page previews of the templates."),
    ("figures/", "figures", "Live HTML figures that react to the pointer. Web only, one per screen."),
    ("media/motion/", "brand-films", "Brand films: conference loop, hero loop, 404 loop. Silent, loop."),
    ("media/camera/", "camera-moves", "The three basic camera moves for brand films, cut from the conference loop: pull out, orbit, orbit and push in."),
    ("media/films/", "product-films", "Product demo films for the website and the line scenarios."),
    ("media/posters/", "posters", "Poster frames for every film, 960px JPG."),
    ("downloads/templates/", "templates", "PowerPoint templates: decks, case study, LinkedIn post and banner."),
    ("downloads/fonts/", "fonts", "The three typefaces, zipped. All are also on Google Fonts."),
    ("downloads/colour/", "colour", "Colour tokens as CSS, Tailwind and JSON."),
    ("tools/", "tools", "Email signature generator."),
    ("examples/", "examples", "Standalone example pages built only with ferry.css and ferry.js."),
    ("components/", "components", "One markdown file per component, for agents."),
]
TOP = [("design.md", "rules", "The whole brand for agents. Read first."), ("ferry.css", "kit", "Tokens for light and dark, type, every component."),
       ("ferry.js", "kit", "Motion, lift, overlays, form controls, charts, toasts."), ("llms.txt", "rules", "Map of the site."), ("catalog.json", "rules", "Every file with its URL.")]


def agents_page():
    prompt = f"Read {SITE}/design.md and follow it. Build with {SITE}/ferry.css and {SITE}/ferry.js. Use only the components and tokens it describes, and only the files listed in {SITE}/catalog.json for logos, drawings and photographs."
    files = table(["File", "What it is", ""], [
        [f"<code>{p}</code>", u, openlink(p, "Open") + copytext(f"{SITE}/{p}", "Copy URL")] for p, _, u in TOP] + [
        ["<code>components/&lt;name&gt;.md</code>", f"{len(COMPONENTS)} files, one per component: the HTML, the specs, the rules.", openlink("components/button.md", "Example")],
        ["<code>examples/&lt;name&gt;.html</code>", "Whole pages built from the kit, to start from.", openlink("examples/website.html", "Example")]])
    tools = [
        ("Claude, ChatGPT and other chat tools", f"Paste the prompt above at the start of the conversation. For a page, ask for one HTML file. For a deck, ask for slides at 1920×1080 like {SITE}/examples/deck/."),
        ("Claude Code, Cursor and other coding agents", f"Save design.md into the project (for Claude Code, as a skill: <code>.claude/skills/ferry-brand/SKILL.md</code>) and link ferry.css and ferry.js in the page. Point the agent at the component markdown it needs."),
        ("Framer", "The website is built from Framer code components with the same names. Use them; the guide only tells you how they should look and behave."),
        ("Figma, Paper and Canva", "Use the hex values on the colour page, the three fonts, and the files on the resources pages. Make a light and a dark version."),
    ]
    md_src = (ROOT / "design.md").read_text()
    body = (sec("Quick start", f'<div class="g-prompt"><pre>{E(prompt)}</pre><div class="g-acts" style="margin:0">{copytext(prompt, "Copy prompt")}</div></div>')
            + sec("Files", files)
            + sec("By tool", rules([f"<b>{t}.</b> {d}" for t, d in tools]))
            + sec("Checks before you ship", rules(["Every colour comes from a token; nothing is hard-coded outside layout.", "Light, dark and a 375px phone all read.", "No em dashes, no leading zeros, no eyebrow labels, sentence case.", "Every number, name and quote is from the brief. Placeholders are visible as [like this].", "Logo, drawings and photographs are the files from the catalogue, not redrawn or generated."]))
            + sec("design.md", f'<div class="g-acts">{openlink("design.md", "Open")}{copysrc("design.md", "Copy all")}{dl("design.md", "MD")}</div><pre class="g-code g-doc">{E(md_src)}</pre>'))
    page("agents/", "For agents", "Start", "One prompt and a handful of files let any AI tool design and write like Ferry. Everything on this site is also written for machines to read.", body, kw="llm prompt claude cursor skill design.md")


def write_design_md(out):
    lines = []
    for cat in COMPONENT_CATS:
        cs = [c for c in COMPONENTS if c["cat"] == cat]
        lines.append(f"**{cat}.** " + ", ".join(f"[{c['title']}]({SITE}/components/{c['slug']}.md)" for c in cs))
    t = (ROOT / "build/design.tpl.md").read_text().replace("{{SITE}}", SITE).replace("{{COMPONENTS}}", "\n\n".join(lines))
    (Path(out) / "design.md").write_text(t)


def write_llms(out):
    groups = {}
    for p in PAGES:
        groups.setdefault(p["group"], []).append(p)
    o = ["# Ferry brand guide", "", "> The brand guide for Ferry, the applied AI laboratory for industrial operations: logo, colour, type, illustration, motion, components, templates and writing rules, with every file to download.", "",
         f"Start with {SITE}/design.md. Build with {SITE}/ferry.css and {SITE}/ferry.js. Every file is listed with its URL, size and format in {SITE}/catalog.json.", "", "## Kit", ""]
    o += [f"- {SITE}/{p}: {u}" for p, _, u in TOP] + ["", "## Files", ""] + [f"- {SITE}/{p}: {u}" for p, _, u in USES] + [""]
    for g in ["Start", "Overview", "Resources", "Components", "Examples"]:
        o += [f"## {g}", ""]
        for p in groups.get(g, []):
            extra = f" Markdown: {SITE}/{p['path'].rstrip('/')}.md" if g == "Components" and p["path"] != "components/" else ""
            o.append(f"- [{p['title']}]({SITE}/{p['path']}): {re.sub('<[^>]+>', '', p['desc'])}{extra}")
        o.append("")
    (Path(out) / "llms.txt").write_text("\n".join(o))


def write_catalog(out):
    out = Path(out)
    files = []
    for p, g, u in TOP:
        files.append(dict(path=p, group=g, bytes=(out / p).stat().st_size if p != "catalog.json" else None, use=u, url=f"{SITE}/{p}"))
    for pre, g, u in USES:
        base = out if (out / pre).exists() else ROOT
        d = base / pre
        if not d.exists():
            continue
        for f in sorted(d.rglob("*")):
            if f.is_file() and not f.name.startswith("."):
                rel = f.relative_to(base).as_posix()
                m = meta(rel) if base == ROOT and f.suffix.lower() in (".png", ".jpg", ".webp", ".svg", ".mp4") else {"bytes": f.stat().st_size}
                e = dict(path=rel, group=g, format=f.suffix[1:].lower(), bytes=m.get("bytes", f.stat().st_size), use=u, url=f"{SITE}/{rel}")
                for k in ("w", "h", "dur", "fps"):
                    if m.get(k):
                        e[{"w": "width", "h": "height", "dur": "seconds", "fps": "fps"}[k]] = m[k]
                lib = LIB_BY_FILE.get(rel)
                if lib:
                    e.update(title=lib["title"], style=lib["style"], tags=lib["tags"], used_on=["https://" + u for u in lib["used"]], prompt=f"{SITE}/resources/prompts/#{lib['gem']}" if lib["gem"] else None)
                files.append(e)
    (out / "catalog.json").write_text(json.dumps(dict(name="Ferry brand guide", version=2, updated=TODAY, site=SITE, files=files), indent=1, ensure_ascii=False))


def main():
    out = ROOT
    if "--artifact" in sys.argv:
        kit.MODE["artifact"] = True
        out = Path(sys.argv[sys.argv.index("--artifact") + 1]).resolve()
    build_css()
    write_design_md(ROOT)
    build_components()
    build_overview()
    build_resources()
    build_library()
    build_skills()
    build_examples_1()
    build_examples_2()
    agents_page()
    write_site(out)
    write_component_md(out)
    write_standalone(out)
    if out != ROOT:
        for f in ["ferry.css", "ferry.js", "guide.css", "guide.js", "design.md"]:
            shutil.copy(ROOT / f, out / f)
    write_llms(out)
    write_catalog(out)
    save_meta()
    print(f"{len(PAGES)} pages, {len(COMPONENTS)} components -> {out}")


if __name__ == "__main__":
    main()
