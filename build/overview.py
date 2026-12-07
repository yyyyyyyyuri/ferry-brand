"""Overview pages: the rules, shown."""
from kit import *

KEYC = [("Stone", "#F4F2EC", "--canvas", "The page. Most of every layout."), ("Ink", "#2B2C30", "--ink", "Text, primary buttons, dark sections."),
        ("Sage", "#A9B9A2", "--footer-field", "The footer, the CTA band, hover, one part in every drawing."), ("Terracotta", "#A46F51", "--annotation", "The engineer's pencil: notes, figure numbers, the lift shadow.")]
RAMPS = {"Stone": ["#FCFCF4", "#F4F2EC", "#ECE9E4", "#D0CAC4", "#B3AAA3", "#98918C", "#7D7875", "#615E5E", "#464547", "#2B2C30", "#101319"],
         "Sage": ["#F8FAF7", "#EFF3ED", "#DEE6DB", "#C6D2C1", "#A9B9A2", "#91A389", "#748B6A", "#5B6F53", "#41503A", "#2D3928", "#1D241A"],
         "Terracotta": ["#FBF8F6", "#F6EEEA", "#ECDDD5", "#DCC5B7", "#C8A692", "#B78A71", "#A46F51", "#83583F", "#5C3F2E", "#3F2D22", "#271C17"],
         "Dusty blue": ["#F7F9FA", "#ECF0F3", "#D9E1E7", "#BECBD5", "#9DB0BE", "#7E97A9", "#617E94", "#4C6475", "#374753", "#283239", "#1A1F23"]}
STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def swatch(name, hexv, token, use):
    return f'<div><div class="g-sw" style="background:{hexv}"></div><div class="g-swl"><b>{name}</b><button class="g-hex" type="button" data-copy-text="{hexv}">{hexv}</button></div><div class="g-meta">{token}</div><p class="ferry-small ferry-muted" style="margin-top:6px">{use}</p></div>'


def tokrows(rows):
    return table(["Token", "Light", "Dark", "Use"], [[f"<code>{t}</code>", f'<span class="g-chip" style="background:{l}"></span><span class="ferry-num">{l}</span>', (f'<span class="g-chip" style="background:{d}"></span><span class="ferry-num">{d}</span>' if d else "same"), u] for t, l, d, u in rows])


def build_overview():
    # ------------------------------------------------------------ home
    vis_colour = '<div style="display:flex;width:100%;height:100%">' + "".join(f'<span style="flex:1;background:{c}"></span>' for c in ["#F4F2EC", "#ECE9E4", "#2B2C30", "#A9B9A2", "#5B6F53", "#A46F51"]) + "</div>"
    cards = [
        ("overview/logo/", '<img src="~/assets/logo/ferry-logo-dark.svg" alt="" style="max-width:52%">', "Logo", "The mark and wordmark, clear space, sizes and misuse.", "g-canvas"),
        ("overview/colour/", vis_colour, "Colour", "Stone, ink and one sage signal, as tokens for light and dark.", ""),
        ("overview/type/", '<span style="font:400 72px/1 var(--font-slab);letter-spacing:-.02em;color:#2B2C30">Aa</span>', "Type", "Montagu Slab, Figtree and DM Mono at the website's sizes.", "g-canvas"),
        ("overview/motion/", '<video src="~/media/motion/ferry-hero-loop.mp4" poster="~/media/posters/ferry-hero-loop.jpg" muted loop playsinline preload="none" data-autoplay></video>', "Motion", "Rise, mask, stagger, the lift, and the films.", "g-fill"),
        ("overview/illustration/", '<img src="~/assets/illustrations/ferry-illustration-cutaway-05-preview.webp" alt="">', "Illustration", "Isometric cutaways and exploded views, like a service manual.", "g-stone"),
        ("overview/photography/", '<img src="~/assets/photography/ferry-photography-in-motion-02-preview.webp" alt="">', "Photography", "Real plants, people in motion.", "g-fill"),
        ("components/", '<span style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center;padding:20px"><span class="ferry-btn" style="pointer-events:none">Talk to us</span><span class="ferry-badge">Investigating</span><span class="ferry-chip" aria-pressed="true" style="pointer-events:none">Line 82</span></span>', "Components", f"{len(COMPONENTS)} parts with live demos, code and rules.", "g-canvas"),
        ("resources/templates/", '<img src="~/assets/templates/ferry-deck-template-2-1.webp" alt="" style="max-width:86%;border-radius:2px">', "Templates", "Decks, case study, LinkedIn, letterhead, cards, signature.", "g-stone"),
        ("examples/dashboard/", '<img src="~/assets/product/ferry-operations-state-3-preview.webp" alt="">', "Examples", "Whole pages built with the kit: dashboard, deck, social, report.", "g-fill"),
    ]
    prompt = f"Read {SITE}/design.md and follow it for anything you design or write for Ferry. Build HTML with {SITE}/ferry.css and {SITE}/ferry.js."
    home_head = f"""<header class="g-head" data-motion="stagger">
<h1 class="ferry-display">Ferry brand guide</h1>
<p class="ferry-lead">Everything for making Ferry things: the logo, colour, type, drawings, photography and films, the components the website is built from, and the files to start from.</p>
</header>"""
    body = f"""<div class="g-prompt" style="margin-top:36px"><span class="ferry-label-sm" style="color:#B3AAA3">Quick start for agents</span><pre>{E(prompt)}</pre><div class="g-acts" style="margin:0">{copytext(prompt, "Copy prompt")}<a class="ferry-btn ferry-btn--secondary ferry-btn--sm" href="~/agents/">More for agents</a></div></div>
{sec("Explore", '<div class="g-cards">' + "".join(card(h, v, t, p, g) for h, v, t, p, g in cards) + "</div>")}
{sec("Everything else", '<div class="g-mini">' + "".join(mini(h, t, d) for h, t, d in [
        ("overview/rationale/", "Rationale", "Why Ferry looks and sounds the way it does."),
        ("overview/layout/", "Layout", "Grid, spacing, radius, shadow and textures."),
        ("overview/iconography/", "Iconography", "Drawn icons and interface glyphs."),
        ("overview/product-ui/", "Product UI", "How the product looks in films and mocks."),
        ("overview/data-viz/", "Data visualisation", "Charts, tables and numbers."),
        ("overview/voice/", "Tone of voice", "How Ferry writes."),
        ("resources/logos/", "Logo files", "SVG and PNG, every colourway, favicons."),
        ("resources/fonts/", "Fonts", "The three families to download."),
        ("resources/motion/", "Brand films", "The conference loop, its prompt, and the website loops."),
        ("resources/product/films/", "Product films", "Eighteen demo films with posters."),
        ("resources/social/", "Social", "Share image and post sizes."),
        ("resources/email-signature/", "Email signature", "Fill in your details and copy."),
    ]) + "</div>")}"""
    page("", "Ferry brand guide", "Start", "Everything for making Ferry things.", body, kw="home start")
    PAGES[-1]["custom_head"] = home_head

    # ------------------------------------------------------------ rationale
    body = "".join([
        sec("Ferry carries the work across", prose("Ferry brings frontier intelligence onto the plant floor. The mark says it in two parts: a pair of brackets, the software, and a boat with its wake, the work moving from one side to the other.") + '<div class="g-plate g-canvas" style="--ar:21/7;margin-top:20px"><img src="~/assets/logo/ferry-mark-dark.svg" alt="The Ferry mark" style="max-height:42%"></div>'),
        sec("Stone, ink and one sage part", prose("The ground is warm stone, the colour of a plant floor and a manual's paper. Type is ink. Sage is the signal: the hover, the footer, the one part in a drawing that matters. Terracotta is the engineer's pencil, for notes and figure numbers. Dusty blue is kept for data.")),
        sec("Drawn like a service manual", prose("Ferry explains machines, so it draws them the way engineers do: isometric, outlined, opened up in cutaways and pulled apart in exploded views. The drawings show that Ferry understands what is inside the equipment, not only the dashboards on top of it.") + '<div class="g-plate g-stone" style="--ar:21/8;margin-top:20px"><img src="~/assets/illustrations/ferry-illustration-exploded-03-preview.webp" alt="Exploded view of a production cell" style="max-height:88%"></div>'),
        sec("Real floors, real people", prose("Photography shows working plants with the people who run them, caught in motion. Nobody poses and nothing glows. Ferry works alongside these people; it does not replace them.")),
        sec("Motion that settles", prose("Things rise into place once and stay there, on one long ease. Hover lifts a card the way paper lifts off a desk, with a grainy shadow rather than a soft one. Films show the product doing real work on a fictional line, never a sizzle reel.")),
        sec("Plain words", prose("Ferry writes like an engineer who has spent time on the floor: short, concrete, sure. It names plants, shifts and constraints, and leaves the hype out.")),
    ])
    page("overview/rationale/", "Rationale", "Overview", "Why Ferry looks and sounds the way it does. Every rule in this guide comes back to one of these.", body, kw="idea principles mark name stone sage")

    # ------------------------------------------------------------ logo
    LOGOS = [("ferry-logo-dark", "Logo", "The default: ink on stone, paper or white.", "g-canvas", ["svg", "png"]),
             ("ferry-logo-light", "Logo, light", "On ink, ink deep and photographs.", "g-ink", ["svg", "png"]),
             ("ferry-logo-green", "Logo, sage", "One colour sage, for quiet places such as the email signature.", "g-canvas", ["svg", "png"]),
             ("ferry-mark-dark", "Mark", "Where \"ferry\" is written nearby or space is tight.", "g-canvas", ["svg"]),
             ("ferry-mark-light", "Mark, light", "The mark on dark grounds.", "g-ink", ["svg"]),
             ("ferry-mark-green", "Mark, sage", "One colour sage.", "g-canvas", ["svg"])]
    tiles = [tile(f"assets/logo/{f}.svg", n, facts(f"assets/logo/{f}.svg"), note_, copysrc(f"assets/logo/{f}.svg", "Copy SVG") + "".join(dl(f"assets/logo/{f}.{x}") for x in fm), g) for f, n, note_, g, fm in LOGOS]
    misuse = [("transform:scaleX(1.5)", "Don't stretch it"), ("filter:hue-rotate(160deg) saturate(4)", "Don't recolour it"), ("transform:rotate(-12deg)", "Don't rotate it"),
              ("filter:drop-shadow(4px 6px 4px rgba(0,0,0,.5))", "Don't add effects"), ("opacity:.35", "Don't fade it"), ("", "Don't put it on a busy photo")]
    mis = []
    for st, cap in misuse:
        if "photo" in cap:
            v = '<div class="g-plate g-fill" style="--ar:16/10"><img src="~/assets/photography/ferry-photography-in-motion-03-preview.webp" alt=""><img src="~/assets/logo/ferry-logo-light.svg" alt="" style="position:absolute;width:44%;height:auto;object-fit:contain;max-height:none;top:46%;left:28%"></div>'
        else:
            v = f'<div class="g-plate g-canvas" style="--ar:16/10"><img src="~/assets/logo/ferry-logo-dark.svg" alt="" style="max-width:52%;{st}"></div>'
        mis.append(f'<figure class="g-dofig no" style="margin:0">{v}<figcaption><b>{cap}</b></figcaption></figure>')
    grounds = "".join(f'<figure class="g-dofig" style="margin:0"><div class="g-plate {g}" style="--ar:16/10"><img src="~/assets/logo/{f}.svg" alt="" style="max-width:52%"></div><figcaption><b>{t}</b></figcaption></figure>' for g, f, t in [("g-canvas", "ferry-logo-dark", "Ink on stone"), ("g-white", "ferry-logo-dark", "Ink on white"), ("g-ink", "ferry-logo-light", "Light on ink"), ("g-sage", "ferry-logo-dark", "Ink on sage")])
    body = "".join([
        sec("Files", grid(tiles, 3), sub="SVG for anything on screen. The PNGs are transparent and 1200px wide. Every file is on the <a class=ferry-link href=~/resources/logos/>logo files</a> page with favicons and app icons."),
        sec("Clear space", '<div class="g-plate g-canvas" style="--ar:21/7"><span style="position:relative;display:inline-block;padding:28px;outline:1px dashed var(--annotation);outline-offset:0"><img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry logo with clear space" style="height:66px;display:block"></span></div>', sub="Keep space equal to the height of the \"f\" on every side. Nothing enters that box."),
        sec("Size", table(["Use", "#Logo", "#Mark"], [["Screen, at the least", "72px wide", "20px wide"], ["Website nav", "96px wide", ""], ["Favicon and app icon", "", "512 and 180px, on its own ground"], ["Print, at the least", "20mm wide", "6mm wide"]]), sub="Below the logo's minimum, use the mark alone."),
        sec("Grounds", grid([g for g in [grounds]], 1).replace('class="g-grid" style="--c:1"', 'class="g-grid" style="--c:4"')),
        sec("Misuse", f'<div class="g-grid" style="--c:3">{"".join(mis)}</div>'),
        sec("Rules", rules(["<b>The wordmark is lower case.</b> In text, write the name \"Ferry\".", "<b>Never</b> set \"ferry\" in another typeface beside the mark to make a new lockup.", "<b>On the website</b> the logo is the FerryLogo component: it links home and replays the mark on hover. The brackets draw first, then the boat slides out from behind them.", "<b>Partner lockups</b> put the partner's logo after a hairline, at the same optical height, with the Ferry clear space between. Ask the design team before using one."])),
    ])
    page("overview/logo/", "Logo", "Overview", "Two brackets and a boat, beside the lower case wordmark. Use these files; never redraw the logo or take it from a screenshot.", body, kw="mark wordmark svg png clear space misuse")

    # ------------------------------------------------------------ colour
    SURF = [("--canvas", "#F4F2EC", "#2B2C30", "The page"), ("--surface-card", "#FFFFFF", "#2B2C30", "Cards and panels. On ink a card takes a 1px border"), ("--surface-paper", "#FCFCF4", "#333438", "Quiet raised surface, metric tiles"), ("--surface-stone", "#ECE9E4", "#464547", "Plates behind drawings, the illustration card"), ("--surface-sand", "#E5DDD5", "#464547", "Warm band behind card modules"), ("--ink-deep", "#101319", "", "Deepest band, code, overlays on dark")]
    TEXT = [("--text-ink", "#2B2C30", "#FCFCF4", "All primary text"), ("--text-muted", "#615E5E", "#D0CAC4", "Standfirsts, captions, meta"), ("--disabled", "#98918C", "#7D7875", "Disabled and placeholders only"), ("--rule", "#ECE9E4", "#464547", "Hairlines between rows"), ("--border", "#D0CAC4", "#7D7875", "Card and table borders"), ("--border-strong", "#B3AAA3", "#98918C", "Field borders")]
    SIG = [("--btn-bg", "#2B2C30", "#FCFCF4", "Primary button"), ("--btn-bg-hover", "#A9B9A2", "#A9B9A2", "Primary hover, with sage 900 text"), ("--mark", "#5B6F53", "#A9B9A2", "Links and focus rings"), ("--mark-field", "#5B6F53", "#748B6A", "Checked, on, progress"), ("--mark-wash", "#EFF3ED", "#2D3928", "Toggle on, success wash"), ("--brand-field", "#748B6A", "", "Large flat colour, chart series 1. Never text"), ("--footer-field", "#A9B9A2", "", "Footer and CTA band"),
           ("--annotation", "#A46F51", "#C8A692", "Figure numbers, notes, 18px and up"), ("--annotation-strong", "#83583F", "#C8A692", "Notes at body size, tertiary button"), ("--note-wash", "#F6EEEA", "#3F2D22", "Warning wash"), ("--data", "#617E94", "#9DB0BE", "Charts and diagrams only"), ("--state-error", "#9B3A2A", "#D47A66", "Errors and destructive actions only")]
    pairs = [("Ink on stone", "#2B2C30", "#F4F2EC"), ("Muted on stone", "#615E5E", "#F4F2EC"), ("Muted on white", "#615E5E", "#FFFFFF"), ("Disabled on stone", "#98918C", "#F4F2EC"), ("Mark on stone", "#5B6F53", "#F4F2EC"), ("Paper on ink", "#FCFCF4", "#2B2C30"), ("Sage 400 on ink", "#A9B9A2", "#2B2C30"), ("Sage 900 on sage 400", "#2D3928", "#A9B9A2"), ("Ink on sage 400", "#2B2C30", "#A9B9A2"), ("Annotation strong on stone", "#83583F", "#F4F2EC"), ("Error on white", "#9B3A2A", "#FFFFFF"), ("Paper on brand field", "#FCFCF4", "#748B6A")]
    prow = []
    for n, f, b in pairs:
        r = contrast(f, b)
        verdict = '<span class="g-pass">Body text</span>' if r >= 4.5 else ('<span class="g-pass">Large text, 18px up</span>' if r >= 3 else '<span class="g-fail">Not for text</span>')
        prow.append([f'<span style="display:inline-grid;place-items:center;width:44px;height:28px;border-radius:3px;background:{b};color:{f};font:600 13px var(--font-sans);box-shadow:inset 0 0 0 1px rgba(16,19,25,.1);margin-right:10px;vertical-align:middle">Aa</span>{n}', f'<span class="ferry-num">{r:.2f}:1</span>', verdict])
    ramps = "".join(f'<div style="margin-bottom:18px"><div class="ferry-label-sm" style="margin-bottom:8px">{n}</div><div class="g-ramp">' + "".join(f'<div title="{n} {STEPS[i]} {h}"><span style="background:{h}"></span><small>{STEPS[i]}<br>{h}</small></div>' for i, h in enumerate(r)) + "</div></div>" for n, r in RAMPS.items())
    grounds = grid([f'<div class="g-tile"><div class="g-plate" style="--ar:16/9;background:{bg};box-shadow:inset 0 0 0 1px rgba(16,19,25,.06);place-items:start;padding:22px;align-content:start;gap:10px;display:grid"><span style="font:400 26px/1.1 var(--font-slab);color:{fg}">{t}</span><span style="font:400 14px var(--font-sans);color:{mu}">{d}</span></div><h3>{n}</h3><div class="g-meta">{bg}</div></div>' for n, bg, fg, mu, t, d in [
        ("Canvas", "#F4F2EC", "#2B2C30", "#615E5E", "Most of every page.", "Ink text, white cards, no stroke."), ("Stone", "#ECE9E4", "#2B2C30", "#615E5E", "Plates and bands.", "Behind drawings and card rows."), ("Ink", "#2B2C30", "#FCFCF4", "#D0CAC4", "A change of pace.", "Paper text, bordered cards."), ("Sage", "#A9B9A2", "#2B2C30", "#41503A", "The close.", "Footer and CTA band only.")]], 4)
    body = "".join([
        sec("Key colours", grid([swatch(*k) for k in KEYC], 4)),
        sec("Grounds", grounds, sub="Four grounds, and what sits on each. In HTML: <code>.ferry</code> is canvas; wrap sections in <code>.on-stone</code>, <code>.on-ink</code> or <code>.on-sage</code>."),
        sec("Surfaces", tokrows(SURF)),
        sec("Text and lines", tokrows(TEXT)),
        sec("Signals", tokrows(SIG)),
        sec("Contrast", table(["Pair", "#Ratio", "Use"], prow), sub="Measured with the WCAG formula. Body text needs 4.5:1, large text 3:1."),
        sec("Palette", ramps, sub="The ramps behind the tokens. Use a ramp step only to define a new token, never straight in a layout."),
        sec("Downloads", '<div class="g-acts" style="margin:0">' + dl("downloads/colour/ferry-colour.css", "CSS variables") + dl("downloads/colour/ferry-colour.tailwind.js", "Tailwind") + dl("downloads/colour/ferry-colour.tokens.json", "Tokens JSON") + dl("ferry.css", "ferry.css") + "</div>"),
        sec("Rules", rules(["<b>Most of any layout is stone.</b> Ink sections mark a change of pace. Sage closes the page.", "<b>Sage is never body text on light.</b> It is for links, focus and fills. On ink, sage 400 may be text.", "<b>Terracotta annotates.</b> Notes, figure numbers, the tertiary button and the lift shadow on light. Never a background or a heading.", "<b>Dusty blue is data.</b> Charts and diagrams only.", "<b>Yellow is only the Copy to come flag.</b> It never ships.", "<b>No gradients</b>, except the fade at the edge of a scrolling area.", "<b>Dark is ink</b> <code>#2B2C30</code>, never black or navy."])),
    ])
    page("overview/colour/", "Colour", "Overview", "Stone is the page, ink is the contrast, sage is the signal. Use the token names; the hex values are for tools that cannot read CSS. Click a value to copy it.", body, kw="palette tokens hex stone sage terracotta dusty blue dark contrast")

    # ------------------------------------------------------------ type
    TYPE = [("Display", "ferry-display", "Montagu Slab 400 · 64/64 · -0.02em · phone 36", "The applied AI laboratory for industrial operations."),
            ("H1", "ferry-h1", "Montagu Slab 400 · 48/48 · -0.04em · phone 36", "Our approach"),
            ("H2", "ferry-h2", "Montagu Slab 400 · 42/46 · -0.02em · phone 30", "Bring every constraint into view."),
            ("H3", "ferry-h3", "Montagu Slab 400 · 32/37 · -0.01em · phone 24", "Ferry for Supply Chains"),
            ("Stage H2", "ferry-stage-h2", "Montagu Slab 400 · 32/35 · -0.03em · phone 26", "Pursue the questions there was never time to ask."),
            ("H4", "ferry-h4", "Montagu Slab 600 · 24/28 · -0.02em · phone 18", "Read the record"),
            ("H5", "ferry-h5", "Montagu Slab 600 · 18/20 · -0.01em", "Trace the finding"),
            ("Lead", "ferry-lead", "Figtree 400 · 22/31 · phone 16", "Bringing frontier intelligence into the physical world, expanding what industrial teams can understand, decide and achieve."),
            ("Standfirst", "ferry-standfirst", "Figtree 400 · 18/25", "Ferry connects disparate systems, giving agents access to the data and engineering knowledge behind every operation."),
            ("Body", "ferry-body", "Figtree 400 · 16/24", "Every site carries decades of modification that no single person still holds in their head."),
            ("Article", "ferry-article", "Figtree 400 · 16/27", "Long reading, such as research notes and case studies, takes the looser 1.7 line height."),
            ("Small", "ferry-small", "Figtree 400 · 14/21", "Security and compliance"),
            ("Caption", "ferry-caption", "Figtree 500 · 13/20", "Fig. 3 · The Labeller, opened up"),
            ("Label", "ferry-label", "DM Mono 500 · 14/13 · 0.043em · capitals", "Talk to us"),
            ("Label SM", "ferry-label-sm", "DM Mono 500 · 12/16 · 0.045em · capitals", "Line 82 · Running")]
    specs = "".join(f'<div class="g-spec"><div><div style="font:500 15px var(--font-sans)">{n}</div><div class="g-meta">{m}<br>.{c}</div></div><div class="{c}">{s}</div></div>' for n, c, m, s in TYPE)
    fams = [("Montagu Slab", "var(--font-slab)", "Headings, titles, statements, big numbers. 400 for sizes over 24px, 600 for H4 and H5.", "https://fonts.google.com/specimen/Montagu+Slab", "montagu-slab", "-0.02em"),
            ("Figtree", "var(--font-sans)", "Leads, body, captions, form text. 400 and 500.", "https://fonts.google.com/specimen/Figtree", "figtree", "0"),
            ("DM Mono", "var(--font-mono)", "Labels, buttons, badges, tags, times and machine IDs. Always capitals at label sizes.", "https://fonts.google.com/specimen/DM+Mono", "dm-mono", "0")]
    ft = [f'<div class="g-tile"><div class="g-plate g-canvas" style="--ar:16/9"><span style="font:400 64px/1 {f};color:#2B2C30;letter-spacing:{ls}">Ag</span></div><h3>{n}</h3><p>{u}</p><div class="g-acts">{dl(f"downloads/fonts/ferry-font-{z}.zip", "Font files")}<a class="ferry-btn ferry-btn--secondary ferry-btn--sm" href="{l}" target="_blank" rel="noopener">Google Fonts<span aria-hidden="true">↗</span></a></div></div>' for n, f, u, l, z, ls in fams]
    body = "".join([
        sec("Families", grid(ft, 3), sub="All three are free under the SIL Open Font License, so use them everywhere: web, slides, documents and print."),
        sec("Scale", specs, sub="The website's text styles, with the phone size where it changes. The classes in ferry.css shrink between the two with a clamp."),
        sec("Rules", rules(["<b>Sentence case</b> for headings and body. Capitals only in the mono label styles.", "<b>Statements end with a full stop</b> (\"Bring every constraint into view.\"). Names don't (\"Ferry for Operations\").", "<b>No emphasis.</b> No italics, bold or colour to stress a word.", "<b>Never mono for a heading, never slab for body.</b>", "<b>Figures</b>: tabular in tables and live values (<code>.ferry-num</code>). Big numbers in Montagu Slab.", "<b>Line length</b>: body 40rem, lead and standfirst 36rem.", "<b>In slides and documents</b>: Montagu Slab for titles, Figtree for text, DM Mono for labels. Never substitute Inter, Arial or a system serif."])),
    ])
    page("overview/type/", "Type", "Overview", "Montagu Slab for headings, Figtree for reading, DM Mono for the small machine parts.", body, kw="fonts montagu slab figtree dm mono scale sizes")

    # ------------------------------------------------------------ layout
    space = "".join(f'<div style="display:grid;grid-template-columns:120px 80px 1fr;gap:16px;align-items:center;padding:8px 0;border-bottom:1px solid var(--rule)"><code class="g-meta">--space-{i}</code><span class="ferry-num ferry-small">{v}px</span><span style="height:12px;width:{v}px;max-width:100%;background:var(--chart-1);border-radius:2px"></span></div>' for i, v in enumerate([4, 8, 12, 16, 24, 32, 48, 64, 96, 120, 160], 1))
    radius = grid([f'<div class="g-tile"><div class="g-plate g-canvas" style="--ar:16/10"><span style="width:60%;height:56%;background:var(--surface-card);border:1px solid var(--border);border-radius:{r}"></span></div><h3>{n}</h3><p>{u}</p></div>' for n, r, u in [("4px", "4px", "Cards, buttons, fields, chips, tables, images, overlays. Nearly everything."), ("Pill", "999px", "The icon button, badges, the switch and avatars."), ("None", "0", "Full-bleed bands and photographs edge to edge.")]], 3)
    textures = grid([f'<div class="g-tile"><div class="g-plate g-canvas {c}" style="--ar:16/10">{inner}</div><h3>{n}</h3><p>{u}</p></div>' for n, c, inner, u in [
        ("Graph paper", "ferry-texture-grid", "", "Behind a hero or an empty state. Never behind body text. <code>.ferry-texture-grid</code>"),
        ("Hatching", "ferry-texture-hatch", "", "Placeholder regions and no-data areas in charts. <code>.ferry-texture-hatch</code>"),
        ("Figure numbers and ticks", "ferry-ticks", '<span class="ferry-fig-num" style="position:absolute;top:14px;left:16px">Fig. 3</span><img src="~/assets/illustrations/ferry-illustration-cutaway-06-preview.webp" alt="" style="max-height:70%">', "A terracotta mono number and corner ticks frame a drawing like a manual page.")]], 3)
    body = "".join([
        sec("Breakpoints", table(["Name", "Width", "#Section padding", "#Side gutter"], [["Desktop", "1200px and up", "120px", "72px"], ["Tablet", "810 to 1199px", "96px", "48px"], ["Phone", "Under 810px", "72px", "20px"]]), sub="The website's three breakpoints. Section padding and gutters come from the Framer blocks; <code>--section-y</code> and <code>--section-x</code> follow them in ferry.css."),
        sec("Grid", '<div style="display:grid;grid-template-columns:repeat(12,1fr);gap:24px;padding:24px;border:1px solid var(--rule);border-radius:var(--radius)">' + "".join('<span style="height:80px;background:var(--mark-wash);border-radius:2px"></span>' for _ in range(12)) + "</div>", sub="12 columns, 24px gutters, 1280px at most. Text stays within 40rem."),
        sec("Patterns", rules(["<b>Asymmetric split.</b> Heading in columns 1 to 4, detail in 6 to 12. The most Ferry layout.", "<b>Illustration card.</b> Drawing and copy in two halves.", "<b>Even grid.</b> Two, three or four equal cards.", "<b>Full-bleed band.</b> Ink or sage across the page, content back inside the container.", "<b>Editorial column.</b> Columns 3 to 9 for research and case studies."])),
        sec("Spacing", space, sub="A 4px base. Section header to content 64px, heading to body 24px, paragraph to paragraph 16px."),
        sec("Radius", radius),
        sec("Shadow", f'<div class="g-grid" style="--c:2"><div class="g-tile"><div class="g-plate g-canvas" style="--ar:16/9"><span style="width:56%;height:52%;background:#fff;border-radius:4px;box-shadow:0 1px 2px rgba(16,19,25,.06),0 8px 24px rgba(16,19,25,.10)"></span></div><h3>Overlay</h3><p>The only shadow: menus, popovers, tooltips, dialogs, toasts. <code>0 1px 2px rgba(16,19,25,.06), 0 8px 24px rgba(16,19,25,.10)</code></p></div><div class="g-tile"><div class="g-plate g-canvas" style="--ar:16/9"><a class="ferry-card ferry-lift" href="#" style="width:56%;height:52%;display:grid;place-items:center" onclick="return false"><span class="ferry-small">Hover me</span></a></div><h3>Lift</h3><p>Not a shadow at rest: the grainy hover shadow on linked cards. See <a class="ferry-link" href="~/components/lift/">Lift</a>.</p></div></div>', sub="Everything else is flat. Depth comes from the ground and a hairline."),
        sec("Textures and marks", textures, sub="Field-manual details. Two per screen at most, and none on a phone except graph paper in a hero."),
    ])
    page("overview/layout/", "Layout", "Overview", "The grid, spacing, corners, the one shadow and the field-manual textures.", body, kw="grid spacing radius shadow texture breakpoints container")

    # ------------------------------------------------------------ iconography
    ICONS = ["alarm", "cursor", "document", "gauge", "lock"]
    it = [tile(f"assets/icons/ferry-icon-{i}-preview.webp", i.capitalize(), facts(f"assets/icons/ferry-icon-{i}.webp"), "", dl(f"assets/icons/ferry-icon-{i}.webp", "WebP"), "g-stone", "1/1") for i in ICONS]
    glyphs = grid([f'<div class="g-tile"><div class="g-plate g-canvas" style="--ar:16/10"><span style="font:400 48px/1 var(--font-mono);color:#2B2C30">{g}</span></div><h3>{n}</h3><p>{u}</p><div class="g-acts">{copytext(g, "Copy glyph")}</div></div>' for g, n, u in [("→", "Go", "Calls to action, list rows, cards"), ("↓", "Scroll", "The scroll cue under a hero"), ("+", "Open", "A closed FAQ or step"), ("×", "Close", "Dialogs, sheets, toasts")]], 4)
    marks = demo("""
<span class="ferry-marker ferry-marker--live">Running</span>
<span class="ferry-marker ferry-marker--stopped">Stopped</span>
<span class="ferry-marker">Starved</span>
<span class="ferry-chip" aria-pressed="true" style="pointer-events:none">Selected</span>
<span class="ferry-badge">Status</span>""")
    body = "".join([
        sec("Drawn icons", grid(it, 5), sub="The same isometric style as the illustrations, at a heavier outline. One per idea, 96px or larger, beside the words it stands for."),
        sec("Interface glyphs", glyphs, sub="The controls use DM Mono characters in the text colour, so they scale and recolour with the label. There is no icon font."),
        sec("Status marks", marks, sub="Dots carry status in the product: a 6px dot in sage, signal red or stone, always with a word."),
        sec("Rules", rules(["<b>An icon names a thing.</b> It never decorates a heading or fills space.", "<b>Never recolour</b> a drawn icon or move its sage.", "<b>No stock icon sets</b> on the website or in decks. In dense product UI, if a control needs a pictogram, draw it from a 1.5px stroke at 16px and ask the design team.", "<b>New icons</b> come from the <a class=ferry-link href=~/resources/prompts/#icon>icon prompt</a>, or the /ferry-figure skill for a live one. The design team checks them before they ship."])),
    ])
    page("overview/iconography/", "Iconography", "Overview", "Drawn isometric icons, four interface glyphs and the status dots. Every drawn icon is in the image library.", body, kw="icons glyphs arrow alarm gauge lock cursor document")

    # ------------------------------------------------------------ illustration
    pal = grid([swatch(n, h, r, u) for n, h, r, u in [("Face", "#FCFCF4", "Stone 50", "The lit faces."), ("Shade", "#B3AAA3", "Stone 400", "Faces turned from the light."), ("Ink", "#2B2C30", "Stone 900", "Outlines and the deepest shade."), ("Part", "#91A389", "Sage 500", "The one part that matters.")]], 4)
    body = "".join([
        sec("Anatomy", pal + note("Light comes from the upper left. Heavy outline for icon-sized objects, fine outline for detailed ones. No text, gradients or glow in the drawing.")),
        sec("Cutaways", grid([tile(f"assets/illustrations/ferry-illustration-cutaway-{n}-preview.webp", f"Cutaway {int(n)}", "", "", "", "g-stone", "4/3") for n in ["01", "04", "07"]], 3), sub="Open a machine to show where something happens inside. Beside text about a process or a system."),
        sec("Exploded views", grid([tile(f"assets/illustrations/ferry-illustration-exploded-{n}-preview.webp", f"Exploded {int(n)}", "", "", "", "g-stone", "16/10") for n in ["01", "03"]], 2), sub="Pull a system apart to show its parts. Beside text about integration or building."),
        sec("Placement", f'<div class="g-grid" style="--c:3">'
            f'<figure class="g-dofig" style="margin:0"><div class="g-plate g-stone"><img src="~/assets/illustrations/ferry-illustration-cutaway-02-preview.webp" alt=""></div><figcaption><b>Do</b>Whole, on a stone plate or the canvas.</figcaption></figure>'
            f'<figure class="g-dofig no" style="margin:0"><div class="g-plate g-stone g-fill"><img src="~/assets/illustrations/ferry-illustration-cutaway-02-preview.webp" alt="" style="transform:scale(2.2) translate(10%,8%)"></div><figcaption><b>Don\'t crop through it</b>Show the object whole.</figcaption></figure>'
            f'<figure class="g-dofig no" style="margin:0"><div class="g-plate g-stone"><img src="~/assets/illustrations/ferry-illustration-cutaway-02-preview.webp" alt="" style="filter:hue-rotate(200deg) saturate(2.4)"></div><figcaption><b>Don\'t recolour it</b>The sage part stays sage.</figcaption></figure></div>'),
        sec("Making a new one", rules(["<b>Still drawings</b> come from the Ferry prompts for <a class=ferry-link href=~/resources/prompts/#cutaway>cutaways</a>, <a class=ferry-link href=~/resources/prompts/#exploded>exploded views</a> and <a class=ferry-link href=~/resources/prompts/#object>fine-line objects</a>. Copy the prompt, describe the object, then check the result against a drawing in the <a class=ferry-link href=~/resources/library/>image library</a> before it goes anywhere.", "<b>Live figures</b> (HTML that reacts to the pointer) are made with the <code>/ferry-figure</code> skill in Claude Code, on the Hairline engine. See <a class=ferry-link href=~/resources/figures/>live figures</a>.", "<b>Send new drawings to the design team</b> before they go on the website, so they join the library.", "<b>Sequences</b>: the labeller comes in three build steps for slides that assemble a machine."])),
    ])
    page("overview/illustration/", "Illustration", "Overview", "Isometric technical drawings in the style of a service manual: warm white faces, taupe and ink shade, one part in sage.", body, kw="drawings cutaway exploded isometric")

    # ------------------------------------------------------------ photography
    body = "".join([
        sec("In motion", grid([tile(f"assets/photography/ferry-photography-in-motion-{n}-preview.webp", f"In motion {int(n)}", "", "", "", "", "4/5", True) for n in ["01", "02", "03", "04"]], 4) + f'<p class="g-sub" style="margin-top:16px">Full files on the <a class="ferry-link" href="~/resources/photography/">photography resources</a> page.</p>'),
        sec("What makes a Ferry photograph", rules(["<b>A real plant, running.</b> People in hard hats and hi-vis cross the frame, blurred by movement; the machinery around them is sharp.", "<b>The Ferry grade.</b> Practical light only. Shadows lean warm terracotta, highlights lean slate, the whole frame desaturated and filmic. No green casts, no glow, no cold tech blue.", "<b>Portrait 4:5</b> beside a heading, or a full-bleed band.", "<b>Keep the movement.</b> The blur is the point: the plant is working."])),
        sec("Making new ones", rules(["<b>Use the <a class=ferry-link href=~/resources/prompts/#photo>photography prompt</a>.</b> Say who and where, pick the crop, and it carries the grade, the blur and the PPE rules.", "<b>Documentary frames</b> (the careers set) use the same grade without the motion blur.", "<b>Browse first.</b> The <a class=ferry-link href=~/resources/library/>image library</a> has every photograph on the website, with the pages that use it."])),
        sec("Best practices", dos(["One large image beside a heading, or one band.", "Crop to keep the person and the machine together.", "Credit the site only when the customer has agreed."], ["Stock offices, people at laptops, handshakes.", "Glowing data, robots with faces, cold blue tech grading.", "A grid of thumbnails, or a photo under body copy.", "A photo and an illustration competing on one screen."])),
    ])
    page("overview/photography/", "Photography", "Overview", "Working plants with the people who run them, caught in motion.", body, kw="photos images plant people")

    # ------------------------------------------------------------ motion
    presets = [
        ("Rise", "rise", '<div class="ferry-card" data-motion="rise" style="width:260px"><h3 class="ferry-h4">Rise</h3><p class="ferry-small ferry-muted">24px up and fade in.</p></div>', "24px up and from transparent, 0.9s on the Ferry ease. The default for blocks."),
        ("Fade", "fade", '<div class="ferry-card" data-motion="fade" style="width:260px"><h3 class="ferry-h4">Fade</h3><p class="ferry-small ferry-muted">Opacity only.</p></div>', "Opacity only. For media that should not move."),
        ("Mask rise", "mask", '<h2 class="ferry-h2" data-motion="mask">Bring every constraint into view.</h2>', "A clip from the bottom while the text rises 40% of its height. For big headings."),
        ("Scale in", "scale", '<img data-motion="scale" src="~/assets/photography/ferry-photography-in-motion-04-preview.webp" alt="" style="width:240px;border-radius:4px;display:block">', "From 104% to 100% while it fades, 1.3 times as long. For images."),
        ("Draw border", "draw", '<div data-motion="draw" style="width:280px;padding:28px;border-radius:4px"><h3 class="ferry-h4">Draw border</h3><p class="ferry-small ferry-muted">The outline draws itself.</p></div>', "A 1px outline traces round the box over 1.6 times the duration, starting 0.25s in."),
        ("Stagger", "stagger", '<div data-motion="stagger" style="display:grid;gap:14px"><h2 class="ferry-h2">Ferry for Operations</h2><p class="ferry-lead ferry-muted">Connect every site, system and shift.</p><a class="ferry-btn" href="#" onclick="return false" style="justify-self:start">Talk to us</a></div>', "Children enter 0.1s apart. H1 and H2 children mask-rise; the rest rise. Under 1200px each child enters as it reaches the screen."),
        ("Text by line", "lines", '<p class="ferry-h3" data-motion="lines" style="max-width:30rem">Every site carries decades of modification that no single person still holds in their head.</p>', "The paragraph is split into its lines, each mask-rising 0.09s after the last."),
    ]
    psecs = "".join(sec(n, demo(h, replay=True, grounds=True), sub=d + f' <code>data-motion="{k}"</code>', id=f"preset-{k}") for n, k, h, d in presets)
    body = "".join([
        sec("Principles", rules(["<b>Rise once.</b> Things enter as they scroll into view and then stay. Nothing loops on a content page.", "<b>One long ease.</b> <code>cubic-bezier(.22, 1, .36, 1)</code> for everything, 0.9s for entrances, 0.12s for colour, 0.22s for overlays.", "<b>Native scroll.</b> No snapping, no wheel takeover, no smooth-scroll library. Only the homepage stage pins.", "<b>Reduced motion</b> shows the final state at once. ferry.css and ferry.js handle it."])),
        sec("Timing", table(["Token", "Value", "Use"], [["Ease", "<code>cubic-bezier(.22, 1, .36, 1)</code>", "Every movement"], ["Duration", "0.9s", "Entrances"], ["Stagger", "0.1s", "Between children"], ["Line step", "0.09s", "Between lines of text"], ["Trigger", "8% above the bottom of the screen", "When an entrance starts. Once only"], ["Colour", "120ms ease", "Buttons, chips, fields"], ["Overlay", "0.22s", "Dialogs, menus, toasts"], ["Lift", "0.5s rise · shadow 450ms in, 350ms out", "Linked cards"], ["Failsafe", "0.35s", "Content shows if scripts are slow"]])),
        sec("Set up", code(f"""<!-- in <head>: hide entrances until ferry.js runs, show everything if it is slow -->
<script>document.documentElement.classList.add('ferry-motion');setTimeout(function(){{if(!window.Ferry)document.documentElement.classList.remove('ferry-motion')}},350)</script>
<link rel="stylesheet" href="{SITE}/ferry.css">

<!-- before </body> -->
<script src="{SITE}/ferry.js"></script>

<!-- then mark what enters -->
<section data-motion="stagger">...</section>"""), sub="The presets are ported from FerryMotion.tsx on the website, with the same timings."),
        psecs,
        sec("Lift", demo('<a class="ferry-card ferry-lift" href="#" onclick="return false" style="display:grid;gap:12px;width:280px"><h3 class="ferry-h4">Hover me</h3><p class="ferry-small ferry-muted">4px up over a grainy shadow.</p><span class="ferry-btn ferry-btn--tertiary">Explore</span></a>'), sub="The hover for whole-card links. Details on the <a class=ferry-link href=~/components/lift/>Lift</a> page."),
        sec("Films", grid([tile("", "Conference loop", facts("media/motion/ferry-conference-loop.mp4"), "The booth film. <a class=ferry-link href=~/resources/motion/#make>Make one for another event</a>.", "", "", "16/9", True, video="media/motion/ferry-conference-loop.mp4", poster="media/posters/ferry-conference-loop.jpg"),
                               tile("", "Product film", facts("media/films/ferry-operations.mp4"), "The product at work on a fictional line.", "", "", "16/9", True, video="media/films/ferry-operations.mp4", poster="media/posters/ferry-operations.jpg")], 2)
            + rules(["<b>Product films</b> are screen-recording style: slow zooms into the part that matters, a drawn cursor, and a seamless loop. Every line, plant and number is fictional.", "<b>Brand films</b> use one continuous isometric camera on slow, eased moves and loop with no seam. No camera shake, no flashes.", "<b>No sound</b> on the website. Films autoplay muted and pause when off screen.", "All files are on <a class=ferry-link href=~/resources/motion/>Brand films</a> and <a class=ferry-link href=~/resources/product/films/>Product films</a>."])),
    ])
    page("overview/motion/", "Motion", "Overview", "Rise once on one long ease, lift on hover, films that show real work. Every preset here runs on ferry.js with the website's timings.", body, kw="animation ease stagger rise mask lift reduced motion films video")

    # ------------------------------------------------------------ product UI
    stills = grid([tile(f"assets/product/ferry-operations-state-{i}-preview.webp", t, "", d, "", "g-white", "16/9", True) for i, t, d in [(1, "Running", "All five machines on baseline. The agent is monitoring."), (2, "Stop", "The Labeller stops; the agent reads the events."), (3, "Question", "The agent asks the operator what they see."), (4, "Plan", "The answer turns into a three-step recovery.")]], 2)
    body = "".join([
        sec("The product at work", stills, sub="Stills from the Operations film. The same screens appear in every product film, deck and mock."),
        sec("The parts", '<div class="g-mini">' + "".join(mini(f"components/{s}/", t, d) for s, t, d in [("metric", "Metric tile", "Machine, state, live value"), ("trace", "Agent trace", "What the agent saw and did"), ("choice-cards", "Choice cards", "The agent's question"), ("table", "Table", "The plan and the schedule"), ("marker", "Marker", "Running, stopped, starved"), ("message-thread", "Message thread", "Operator and agent"), ("sidebar", "Sidebar rail", "Product navigation"), ("chart", "Chart", "Rates and stops")]) + "</div>"),
        sec("Rules for mocks and films", rules(["<b>Fictional only.</b> Lines, plants, machines and numbers are made up: Line 82, Line 3 Cereal, Line 7 Snack, Line 14 Tray. Never a customer's name, logo or real figure.", "<b>Paper and stone, ink type.</b> The product is light. Dark is for the agent panel only when it sits on an ink slide.", "<b>Machine IDs in mono</b> (\"1110 Labeller\"), names in Figtree, live values in Montagu Slab with the unit in mono.", "<b>Red means stopped.</b> Signal red is kept for a stop or an error; warnings are terracotta.", "<b>Real words.</b> The agent speaks in short sentences that name the machine and the cause."])),
    ])
    page("overview/product-ui/", "Product UI", "Overview", "How the Ferry product looks in films, decks and mocks: paper panels, mono machine IDs, slab numbers, one red for a stop.", body, kw="app screens mock dashboard agent trace")

    # ------------------------------------------------------------ data viz
    body = "".join([
        sec("Series colours", grid([f'<div><div class="g-sw" style="background:var(--chart-{i})"></div><div class="g-swl"><b>Series {i}</b><span class="g-hex">--chart-{i}</span></div></div>' for i in range(1, 7)], 6), sub="In this order, every time. Light and dark each have their own set; the tokens switch with the ground."),
        sec("Bars", demo("""<div style="width:100%" data-chart='{"title":"Stops by machine, last 4 weeks","type":"bar","labels":["Wk 40","Wk 41","Wk 42","Wk 43"],"series":[{"name":"Labeller","values":[9,7,4,2]},{"name":"Filler","values":[3,4,3,2]},{"name":"Packer","values":[2,1,2,1]}],"xLabel":"Week"}'></div>""")),
        sec("Stacked", demo("""<div style="width:100%" data-chart='{"title":"Downtime by cause, hours","type":"bar","stacked":true,"labels":["Line 3","Line 7","Line 14","Line 82"],"series":[{"name":"Changeover","values":[6,4,5,3]},{"name":"Breakdown","values":[3,5,2,1]},{"name":"Starved","values":[2,1,3,1]}],"xLabel":"Line"}'></div>"""), sub="Stacked bars keep a 2px gap between parts."),
        sec("Lines", demo("""<div style="width:100%" data-chart='{"title":"Rate against baseline","type":"line","labels":["06:00","08:00","10:00","12:00","14:00"],"series":[{"name":"Line 82","values":[98,101,72,99,100]},{"name":"Line 7","values":[95,96,97,99,98]},{"name":"Line 3","values":[90,93,95,96,97]}],"unit":"%","xLabel":"Time"}'></div>"""), sub="Up to three lines, labelled at their ends."),
        sec("Up and down", demo("""<div style="width:100%" data-chart='{"title":"Change in rate after the fix","type":"bar","signed":true,"labels":["Line 3","Line 7","Line 14","Line 82"],"series":[{"name":"Change","values":[4.2,-1.1,2.6,6.4]}],"unit":"%","xLabel":"Line"}'></div>"""), sub="Sage up, terracotta down."),
        sec("Rules", rules(["<b>Every chart</b> has a legend or direct labels, a hover tooltip and a table view.", "<b>One y axis.</b> Bars start at zero.", "<b>Pie</b>: six parts at most. <b>Radar</b>: two series at most. Prefer bars to both.", "<b>Numbers</b>: thousands with a comma (29,000), units after a space (29,000 bph), percentages with one decimal when they are close (99.3%).", "<b>Titles state the finding</b> when the chart makes one point: \"Labeller stops fell every week\".", "<b>No 3D, gradients, shadows or rounded bar ends.</b>"])),
    ])
    page("overview/data-viz/", "Data visualisation", "Overview", "Charts in the brand series order, with labels, a tooltip and a table view. All of these are the Chart component.", body, kw="charts graphs data tables numbers", short="Data visualisation")

    # ------------------------------------------------------------ voice
    pairs = [("Bring every constraint into view.", "Unlock end-to-end visibility across your value chain with AI."), ("Pursue the questions there was never time to ask.", "Revolutionise decision-making with cutting-edge analytics."),
             ("Ferry connects disparate systems, giving agents access to the data and engineering knowledge behind every operation.", "Ferry seamlessly integrates with your tech stack, no rip and replace needed!"), ("Labeller stopped at 0:15. Downstream will starve within seconds.", "Uh oh! Something went wrong on your line.")]
    tn = "".join(f'<div class="g-dos" style="margin-bottom:16px"><div class="g-do"><h4 class="ferry-marker">Ferry</h4><p class="ferry-h4" style="margin:0;font-weight:400">{y}</p></div><div class="g-dont"><h4 class="ferry-marker ferry-marker--note">Not Ferry</h4><p class="ferry-h4 ferry-muted" style="margin:0;font-weight:400">{n}</p></div></div>' for y, n in pairs)
    body = "".join([
        sec("Principles", rules(["<b>Name real things.</b> Plants, sites, shifts, constraints, materials, capacity.", "<b>One idea per sentence.</b> Cut adjectives before cutting facts.", "<b>Say what the reader can do.</b> \"Investigate complex questions in minutes\", not \"unlock insights\".", "<b>Respect the people on the floor.</b> Ferry works alongside them."])),
        sec("House rules", rules(["<b>No em dashes.</b> Rewrite with a comma or a full stop.", "<b>No leading zeros.</b> \"1\", never \"01\", in steps, lists and slide numbers.", "<b>No eyebrow labels over sections.</b> The only ones: Data, Workflows and Agents on Platform, and \"Mission statement\".", "<b>Deployment has two stages</b>: Proof of Concept and Deployment. Name them exactly.", "<b>Each page gets its own images.</b> Never reuse an image across pages."]), sub="Signed off in the website review. They apply to every page, deck and post."),
        sec("This, not that", tn),
        sec("Names and formats", table(["Thing", "Write", "Not"], [["The company", "Ferry", "FERRY, ferry.ai, Ferry AI"], ["Products", "Ferry for Operations, Ferry for Supply Chains", "Ferry Ops, FfO"], ["Platform", "Mainframe OS", "the Mainframe, MainframeOS"], ["Stages", "Proof of Concept, Deployment", "POC, pilot, rollout"], ["Dates", "29 Oct 2026", "10/29/2026, Oct 29th"], ["Times", "10:07, 14:00", "10.07am, 2pm"], ["Numbers", "29,000 bph · 1.15 L · 99.3%", "29k, 29000BPH"], ["Steps", "1, 2, 3", "01, 02, 03"]])),
        sec("Calls to action", rules(["<b>Talk to us</b> for the main conversion.", "<b>Explore</b> on a product card. <b>Read our research</b>, <b>Read the case study</b>, <b>View role</b> for their pages.", "Never \"Learn more\", \"Get started\", \"Book a demo\" or \"Click here\"."])),
        sec("Words to avoid", '<p class="g-prose">' + ", ".join(f"<span style='text-decoration:line-through;text-decoration-color:var(--annotation)'>{w}</span>" for w in ["unlock", "revolutionise", "seamless", "cutting-edge", "game-changing", "leverage", "empower", "next-gen", "AI-powered", "synergy", "supercharge", "magic"]) + "</p>"),
    ])
    page("overview/voice/", "Tone of voice", "Overview", "Ferry writes like an engineer who has spent time on the floor. Short, concrete, sure.", body, kw="writing copy rules em dash words", short="Tone of voice")
