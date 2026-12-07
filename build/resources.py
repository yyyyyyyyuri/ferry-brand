"""Resources: every file with its purpose, exact size, format and download."""
import json
from kit import *


def vid(path, poster, controls=True):
    return f'<video class="g-video" src="~/{path}" poster="~/{poster}" {"controls " if controls else ""}muted loop playsinline preload="none" data-autoplay></video>'


def film_tile(name, title, use, controls=False):
    p = f"media/{name}.mp4"
    po = f"media/posters/{Path(name).name}.jpg"
    return (f'<div class="g-tile">{vid(p, po, controls)}<h3>{title}</h3><div class="g-meta">{facts(p)}</div><p>{use}</p>'
            f'<div class="g-acts">{dl(p, "MP4")}{dl(po, "Poster")}</div></div>')


def build_resources():
    # ------------------------------------------------------------ logos
    L = [("ferry-logo-dark", "Logo, ink", "Default, on stone, paper and white.", "g-canvas"), ("ferry-logo-light", "Logo, light", "On ink and photographs.", "g-ink"), ("ferry-logo-green", "Logo, sage", "One-colour sage.", "g-canvas")]
    M = [("ferry-mark-dark", "Mark, ink", "g-canvas"), ("ferry-mark-light", "Mark, light", "g-ink"), ("ferry-mark-green", "Mark, sage", "g-canvas")]
    logos = [tile(f"assets/logo/{f}.svg", n, f"SVG · {meta(f'assets/logo/{f}.svg')['w']}×{meta(f'assets/logo/{f}.svg')['h']} · {human(meta(f'assets/logo/{f}.svg')['bytes'])}<br>PNG · {meta(f'assets/logo/{f}.png')['w']}×{meta(f'assets/logo/{f}.png')['h']} · {human(meta(f'assets/logo/{f}.png')['bytes'])}", u, copysrc(f"assets/logo/{f}.svg", "Copy SVG") + dl(f"assets/logo/{f}.svg") + dl(f"assets/logo/{f}.png"), g) for f, n, u, g in L]
    marks = [tile(f"assets/logo/{f}.svg", n, facts(f"assets/logo/{f}.svg"), "", copysrc(f"assets/logo/{f}.svg", "Copy SVG") + dl(f"assets/logo/{f}.svg"), g) for f, n, g in M]
    fav = [tile("assets/favicon/ferry-favicon-dark-512.png", "Favicon, ink", facts("assets/favicon/ferry-favicon-dark-512.png"), "Browser tabs on light browsers, app icons.", dl("assets/favicon/ferry-favicon-dark-512.png"), "g-canvas", "1/1"),
           tile("assets/favicon/ferry-favicon-light-512.png", "Favicon, light", facts("assets/favicon/ferry-favicon-light-512.png"), "Dark browser themes.", dl("assets/favicon/ferry-favicon-light-512.png"), "g-ink", "1/1"),
           tile("assets/favicon/ferry-apple-touch-180.png", "Apple touch icon", facts("assets/favicon/ferry-apple-touch-180.png"), "Home screen icon on iPhone and iPad.", dl("assets/favicon/ferry-apple-touch-180.png"), "g-canvas", "1/1")]
    body = "".join([sec("Logo", grid(logos, 3)), sec("Mark", grid(marks, 3)), sec("Favicons and app icons", grid(fav, 3)),
                    sec("Use", code(f"""<link rel="icon" href="{SITE}/assets/favicon/ferry-favicon-dark-512.png">
<link rel="apple-touch-icon" href="{SITE}/assets/favicon/ferry-apple-touch-180.png">
<img src="{SITE}/assets/logo/ferry-logo-dark.svg" alt="Ferry" height="24">"""), sub="The rules for using them are on the <a class=ferry-link href=~/overview/logo/>Logo</a> page.")])
    page("resources/logos/", "Logo files", "Resources", "Every logo and mark file, with favicons and app icons. SVG for screens, PNG where a tool cannot take SVG.", body, kw="logo svg png favicon icon download", short="Logos")

    # ------------------------------------------------------------ fonts
    rows = [["Montagu Slab", "400 Regular, 600 SemiBold (16pt and 144pt optical sizes)", "Headings, numbers", dl("downloads/fonts/ferry-font-montagu-slab.zip", f"ZIP · {human(meta('downloads/fonts/ferry-font-montagu-slab.zip')['bytes'])}")],
            ["Figtree", "400 Regular, 500 Medium, 600 SemiBold", "Text", dl("downloads/fonts/ferry-font-figtree.zip", f"ZIP · {human(meta('downloads/fonts/ferry-font-figtree.zip')['bytes'])}")],
            ["DM Mono", "400 Regular, 500 Medium", "Labels, buttons, data", dl("downloads/fonts/ferry-font-dm-mono.zip", f"ZIP · {human(meta('downloads/fonts/ferry-font-dm-mono.zip')['bytes'])}")]]
    body = "".join([
        sec("Families", table(["Family", "Weights Ferry uses", "For", ""], rows), sub="Each zip has every weight the foundry ships, as TTF or OTF. All three are under the SIL Open Font License: free to install, embed and share."),
        sec("On the web", code("""<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Figtree:wght@400;500;600&family=Montagu+Slab:opsz,wght@16..144,400;16..144,600&display=swap" rel="stylesheet">"""), sub="ferry.css already loads them. Use this only when you are not using ferry.css."),
        sec("In Google Slides and Docs", rules(["All three are in the Google Fonts menu: choose More fonts and search for each name.", "In PowerPoint and Word on a laptop, install the zips first, then open the templates."])),
    ])
    page("resources/fonts/", "Fonts", "Resources", "Montagu Slab, Figtree and DM Mono, to install or load from Google Fonts.", body, kw="typeface download ttf otf google fonts")

    # ------------------------------------------------------------ colour files
    css_prev = (ROOT / "downloads/colour/ferry-colour.css").read_text()[:1400]
    body = "".join([
        sec("Files", table(["File", "Format", "For", ""], [
            ["ferry.css", f"CSS · {human(meta('ferry.css')['bytes'])}", "The whole system: tokens for every ground, type and components", dl("ferry.css", "CSS") + copysrc("ferry.css")],
            ["ferry.js", f"JS · {human(meta('ferry.js')['bytes'])}", "Overlays, tabs, the calendar, charts, motion and the lift", dl("ferry.js", "JS") + copysrc("ferry.js")],
            ["ferry-colour.css", "CSS variables", "Palette ramps and semantic tokens on :root", dl("downloads/colour/ferry-colour.css", "CSS") + copysrc("downloads/colour/ferry-colour.css")],
            ["ferry-colour.tailwind.js", "Tailwind config", "The palette as a Tailwind theme extension", dl("downloads/colour/ferry-colour.tailwind.js", "JS") + copysrc("downloads/colour/ferry-colour.tailwind.js")],
            ["ferry-colour.tokens.json", "Design tokens JSON", "Figma Tokens Studio and Style Dictionary", dl("downloads/colour/ferry-colour.tokens.json", "JSON") + copysrc("downloads/colour/ferry-colour.tokens.json")]])),
        sec("ferry-colour.css", code(css_prev + "\n/* … */", lang="css")),
        sec("Tailwind", code("""// tailwind.config.js
const ferry = require('./ferry-colour.tailwind.js')
module.exports = { theme: { extend: ferry } }""", lang="js")),
    ])
    page("resources/colour/", "Colour tokens", "Resources", "The colours as files: CSS variables, a Tailwind theme and design tokens, plus the full ferry.css and ferry.js.", body, kw="tokens css tailwind json download variables", short="Colour tokens")

    # ------------------------------------------------------------ illustrations, icons, photography: views of the image library
    from library import LIB, library_grid
    pick = lambda kind: [x for x in LIB if x["kind"] == kind]
    more = lambda what: note(f"Need {what} that isn't here? Make one with the <a class=ferry-link href=~/resources/prompts/>image prompts</a>, then send it to the design team. Everything is also in the <a class=ferry-link href=~/resources/library/>image library</a>.")
    page("resources/illustrations/", "Illustrations", "Resources", "Every isometric drawing: cutaways, exploded views and fine-line objects, at full size and as a screen preview.",
         library_grid(pick("illustration"), 3, types=False) + more("a drawing"), kw="drawings cutaway exploded webp download")
    page("resources/icons/", "Icons", "Resources", "Every drawn icon. Interface glyphs are characters, on the <a class=ferry-link href=~/overview/iconography/>Iconography</a> page.",
         library_grid(pick("icon"), 4, types=False) + more("an icon"), kw="icon download webp")
    page("resources/photography/", "Photography", "Resources", "Every photograph on the website and the careers site: in motion, documentary and archive.",
         library_grid(pick("photography"), 3, types=False) + note("Each page of the website uses its own photograph. Check the used-on line before you place one.") + more("a photograph"), kw="photos jpg download")

    # ------------------------------------------------------------ figures
    FIGS = [("rack", "Rack"), ("cabinet", "Cabinet"), ("shredder", "Shredder"), ("survey", "Survey"), ("multitool", "Multitool")]
    figs = [f'<div class="g-tile"><iframe src="~/figures/ferry-{f}.html?embed&amp;theme=light" data-theme-src="~/figures/ferry-{f}.html?embed&amp;theme=" title="{n}, live figure" loading="lazy" style="width:100%;aspect-ratio:1;border:0;border-radius:4px;background:var(--surface-stone);display:block"></iframe><h3>{n}</h3><div class="g-meta">{facts(f"figures/ferry-{f}.html")}, self-contained</div><div class="g-acts">{dl(f"figures/ferry-{f}.html", "HTML")}{openlink(f"figures/ferry-{f}.html")}</div></div>' for f, n in FIGS]
    body = sec("Figures", grid(figs, 2), sub="Move the pointer over a figure. Each file is one self-contained HTML page; add <code>?embed&amp;theme=dark</code> for an embed on ink.") + sec("Placing one", code(f"""<iframe src="{SITE}/figures/ferry-rack.html?embed&theme=light"
        title="Rack" style="width:100%;aspect-ratio:1;border:0"></iframe>""") + rules(["On the website use the FerryFigure component.", "New figures come from the <code>/ferry-figure</code> skill in Claude Code."]))
    page("resources/figures/", "Live figures", "Resources", "The drawings as live HTML that react to the pointer.", body, kw="interactive hairline figure html pointer")

    # ------------------------------------------------------------ motion films
    from loop_prompt import PROMPT
    conf = film_tile("motion/ferry-conference-loop", "Conference loop", "The booth film from Düsseldorf: one camera from a valve button out to the whole plant and back, about 3.5 minutes. For a TV on a stand. Big file.", controls=True)
    loops = [film_tile("motion/ferry-hero-loop", "Hero loop", "The homepage hero background, 10 seconds, loops cleanly."),
             film_tile("motion/ferry-404-loop", "404 loop", "The not-found page. A wide strip for a banner or an error state.")]
    cp = copytext(PROMPT, "Copy prompt").replace("data-copy-text", 'data-copy-label="Prompt copied" data-copy-text', 1)
    pr = f'<div class="g-prompt g-prompt--full"><div class="g-acts" style="margin:0">{cp}</div><pre>{E(PROMPT)}</pre></div>'
    body = (sec("Conference loop", conf, sub="Silent, 1920×1080, loops with no seam: the last frame is the first.")
            + sec("Camera moves", grid([
                film_tile("camera/ferry-camera-pull-out", "Pull out", "Start locked on one small part, then pull back to the whole plant on a steady zoom while turning slowly. The opener."),
                film_tile("camera/ferry-camera-orbit-cuts", "Orbit", "Cut between parts; each one turns slowly, about 5 degrees a second, with its tag held at the centre."),
                film_tile("camera/ferry-camera-orbit-push-in", "Orbit and push in", "Circle round and dive into one part until it fills the frame. The ending that closes the loop.")], 3),
                sub="The three basic moves, cut from the conference loop. Pick one or mix them when the skill asks how the camera moves.", id="camera")
            + sec("Make a film like it", '<p class="g-lede">This prompt is how the conference loop was made: Ferry 3D objects, built with the <a class=ferry-link href=~/resources/skills/>ferry-figure skill</a>, and one camera moving around them. Copy it and paste it into Claude Code or another AI coding agent, or install the ferry-brand-film skill, which holds the same recipe. It asks what to show, how long and how energetic the film should be and how the camera moves, then shows the objects and stills for your approval before the film.</p>' + pr
                  + rules(["<b>Stills first.</b> The agent shows a contact sheet before any animation. Approve the look, then the motion.",
                                                      "<b>Words are drafts</b> until the brand team approves them.",
                           "<b>Check it on the real screen</b> before the event: headlines should read from 5 metres."]),
                  sub="Copy the prompt, paste it into an AI coding agent, answer its questions.", id="make")
            + sec("Website loops", grid(loops, 2), sub="Silent loops. They play on this page when you scroll to them.")
            + sec("Rules", rules(["Loop them muted. Never add music on the website.", "Never cut them into a montage or speed them up.", "For a booth or a screen, use the conference loop at 1920×1080."])))
    page("resources/motion/", "Brand films", "Resources", "The conference loop and the website loops, with the prompt that makes a new film like them.", body, kw="video mp4 animation loop conference booth event prompt camera", short="Brand films")

    # ------------------------------------------------------------ product films
    main = [film_tile("films/ferry-supply-plan", "Supply plan", "Ferry for Supply Chains: a plan built against every constraint."),
            film_tile("films/ferry-operations", "Operations", "Ferry for Operations: a line stop read, asked about and recovered."),
            film_tile("films/ferry-supply-chain", "Supply chain", "The supply chain card on the Platform page."),
            film_tile("films/ferry-platform-1", "Platform 1", "Platform page, first frame: data."),
            film_tile("films/ferry-platform-2", "Platform 2", "Platform page, second frame: workflows."),
            film_tile("films/ferry-platform-3", "Platform 3", "Platform page, third frame: agents.")]
    lines = []
    for ln, lt in [("line3-cereal", "Line 3 · Cereal"), ("line7-snack", "Line 7 · Snack"), ("line14-tray", "Line 14 · Tray")]:
        tiles = [film_tile(f"films/ferry-{ln}-{v}", f"{lt} · {t}", u) for v, t, u in [("v1-stop-diagnose", "Stop and diagnose", "The agent reads a stop."), ("v2-guided-recovery", "Guided recovery", "Step by step back to rate."), ("v3-repeat-fix", "Repeat fix", "The same fault, fixed for good."), ("v4-interval-change", "Interval change", "A maintenance interval moved.")]]
        lines.append(h3(lt) + grid(tiles, 4))
    from loop_prompt import PRODUCT_PROMPT
    cp2 = copytext(PRODUCT_PROMPT, "Copy prompt").replace("data-copy-text", 'data-copy-label="Prompt copied" data-copy-text', 1)
    make = sec("Make a film like these", '<p class="g-lede">This prompt holds everything we learned making the product films: the screen, the camera, the motion and the way of working. Copy it and paste it into Claude Code or another AI coding agent, or install the <a class=ferry-link href=~/resources/skills/>ferry-demo-film skill</a>, which holds the full version. It asks what to show, the story, how long and how energetic the film should be, then makes stills for your approval, then the film.</p>'
                + f'<div class="g-prompt g-prompt--full"><div class="g-acts" style="margin:0">{cp2}</div><pre>{E(PRODUCT_PROMPT)}</pre></div>'
                + rules(["<b>Stills first.</b> The agent shows key frames before the full render. Approve the look, then the motion.", "<b>Words are drafts</b> until the brand team approves them.", "<b>Fictional only.</b> Every line, plant and number is made up."]),
                sub="Copy the prompt, paste it into an AI coding agent, answer its questions.", id="make")
    body = sec("Website films", grid(main, 2), sub="Screen-recording style: zooms, a drawn cursor, a seamless loop. All lines and numbers are fictional.") + sec("Line scenarios", "".join(lines), sub="Twelve short films: three lines, four situations each. For decks, sales follow-ups and social.") + make + sec("Rules", rules(["Each film has its own place on the website; check before reusing one there.", "In a deck, put the film in the Browser frame layout and let it loop.", "Never record the real product with customer data for marketing."]))
    page("resources/product/films/", "Product films", "Resources", "The product at work: six website films and twelve line scenarios, each with a poster frame.", body, kw="video demo mp4 product film line agent", short="Product films")

    # ------------------------------------------------------------ product stills
    st = [tile(f"assets/product/ferry-operations-state-{i}-preview.webp", t, f"Full {facts(f'assets/product/ferry-operations-state-{i}.png')}<br>Preview {facts(f'assets/product/ferry-operations-state-{i}-preview.webp')}", u, dl(f"assets/product/ferry-operations-state-{i}.png", "Full PNG") + dl(f"assets/product/ferry-operations-state-{i}-preview.webp", "Preview"), "g-white", "16/9", True) for i, t, u in [(1, "Running", "Line 82 on baseline; the agent monitoring."), (2, "Labeller stop", "The stop and the agent reading it."), (3, "The question", "The agent asks what the operator sees."), (4, "The plan", "A three-step recovery from the answer.")]]
    page("resources/product/stills/", "Product stills", "Resources", "Four screens of the product at 3200×1800, for slides and documents.", sec("Operations, Line 82", grid(st, 2)), kw="screenshot png app ui", short="Product stills")

    # ------------------------------------------------------------ social
    og = tile("assets/social/ferry-og.png", "Share image", facts("assets/social/ferry-og.png"), "The default link preview for deployferry.io.", dl("assets/social/ferry-og.png", "PNG"), "", "1200/630", True)
    sizes = table(["Format", "#Pixels", "Ratio", "Start from"], [
        ["Link preview (Open Graph)", "1200×630", "1.91:1", "The share image above"],
        ["LinkedIn post, portrait", "1080×1350", "4:5", "<a class=ferry-link href=~/resources/templates/#linkedin-post>LinkedIn post template</a>"],
        ["LinkedIn post, square", "1080×1080", "1:1", "<a class=ferry-link href=~/examples/social/>Social examples</a>"],
        ["LinkedIn company banner", "1128×191", "5.9:1", "<a class=ferry-link href=~/resources/templates/#linkedin-banner>LinkedIn banner template</a>"],
        ["LinkedIn personal banner", "1584×396", "4:1", "<a class=ferry-link href=~/examples/social/>Social examples</a>"],
        ["X header", "1500×500", "3:1", "<a class=ferry-link href=~/examples/social/>Social examples</a>"],
        ["Video for social", "1080×1350 or 1920×1080", "4:5 or 16:9", "<a class=ferry-link href=~/resources/motion/>Brand films</a>"]])
    body = sec("Share image", grid([og], 2)) + sec("Sizes", sizes) + sec("Rules", rules(["One idea per post, in Montagu Slab, on canvas, ink or sage.", "Quotes need the person's sign-off. Use the role and site, never a name, unless they agreed.", "A photograph or a drawing, never both."]))
    page("resources/social/", "Social", "Resources", "The share image and the sizes for every post, cover and banner.", body, kw="linkedin og open graph banner post twitter x")

    # ------------------------------------------------------------ templates
    def slides(n, count, ar):
        return '<div class="g-grid" style="--c:4">' + "".join(f'<div class="g-plate g-fill" style="--ar:{ar}"><img src="~/assets/templates/{n}-{i}.webp" alt="Slide {i}" loading="lazy"></div>' for i in range(1, count + 1)) + "</div>"
    T = [("deck-1", "Deck template 1", "ferry-deck-template-1", 6, "16/9", "PowerPoint, 16:9", "A short sales or partner deck: cover, sections, text and image, closing."),
         ("deck-2", "Deck template 2", "ferry-deck-template-2", 20, "16/9", "PowerPoint, 16:9, 1920×1080", "Every layout: contents, sections on ink and sage, quotes, numbers, team, product screens in frames, closing."),
         ("case-study", "Case study", "ferry-case-study-template", 6, "16/9", "PowerPoint, 16:9", "A customer story in six slides: the site, the problem, the work, the numbers. Sample copy is fictional."),
         ("linkedin-post", "LinkedIn post", "ferry-linkedin-post-template", 12, "4/5", "PowerPoint, 1080×1350", "Quote posts on ink, sage and canvas, with a photograph or a drawing."),
         ("linkedin-banner", "LinkedIn banner", "ferry-linkedin-banner-template", 6, "1128/191", "PowerPoint, 1128×191", "Company and personal banners.")]
    parts = []
    for i, t, f, n, ar, fmt, use in T:
        p = f"downloads/templates/{f}.pptx"
        parts.append(f'<section class="g-sec g-anchor" id="{i}"><h2 class="ferry-h3"><a href="#{i}">{t}</a></h2><p class="g-sub">{use}</p><div class="g-dlrow"><a class="ferry-btn ferry-btn--secondary" href="~/{p}" download data-dl>Download PPTX<span aria-hidden="true">↓</span></a><span class="g-meta">{fmt} · {n} slides · {human(meta(p)["bytes"])}</span></div>{slides(f, n, ar)}</section>')
    bc = f'<div class="g-grid" style="--c:2"><div class="g-tile"><div class="g-plate g-fill" style="--ar:85/55"><img src="~/assets/templates/ferry-business-card-front.webp" alt="Business card front"></div><h3>Front</h3><p>The line in Montagu Slab on a sage field, the light logo bottom left.</p></div><div>{table(["Spec", "Value"], [["Size", "85×55 mm, 3 mm bleed"], ["Front", "Sage field, the line in Montagu Slab in paper, the light logo"], ["Back", "The same field with the front line showing through faintly; name and role in Montagu Slab, phone, email and web in DM Mono"], ["File", "InDesign and PDF, from the design team"]])}</div></div>'
    lh = table(["Spec", "Value"], [["Size", "A4, 210×297 mm"], ["Versions", "Two layouts, A and B"], ["Type", "Montagu Slab titles, Figtree text, DM Mono labels"], ["Footer", "Phone, email and deployferry.io in DM Mono"], ["Files", "Word and Google Docs, from the design team"]])
    body = "".join(parts) + sec("Letterhead", lh, sub="Documents A and B are kept by the design team because their footer holds a named contact. Ask for a copy with your own details.", id="letterhead") + sec("Business cards", bc, sub="The print file holds each person's own details, so it is not published. Ask the design team for yours.", id="business-cards") + sec("Email signature", f'<p class="g-sub">A generator that builds the signature from your details. <a class="ferry-link" href="~/resources/email-signature/">Open it</a>.</p>', id="email-signature-link")
    page("resources/templates/", "Templates", "Resources", "Start from these instead of a blank file. Every slide is shown; the previews are rendered from the files.", body, kw="deck powerpoint pptx slides case study linkedin letterhead business card word")

    # ------------------------------------------------------------ email signature
    body = f'<div class="g-acts" style="margin:0 0 20px">{openlink("tools/email-signature.html", "Open full screen")}{dl("tools/email-signature.html", "HTML")}</div><iframe src="~/tools/email-signature.html" title="Email signature generator" style="width:100%;height:1100px;border:1px solid var(--rule);border-radius:4px;background:#fff"></iframe>' + sec("Rules", rules(["Use the generator; never build a signature by hand.", "One phone number and your work email. No quotes, banners or social icons beyond LinkedIn.", "The sample details in the form are fictional."]))
    page("resources/email-signature/", "Email signature", "Resources", "Fill in your details, then copy the signature into Gmail, Outlook or Apple Mail.", body, kw="signature email gmail outlook generator")
