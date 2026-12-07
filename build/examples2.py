"""Examples, part 2: deck slides, social formats and a report, at exact pixel sizes."""
from kit import *
from examples import STANDALONE

LOGO_D = '<img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:{h}px;display:block">'
LOGO_L = '<img src="~/assets/logo/ferry-logo-light.svg" alt="Ferry" style="height:{h}px;display:block">'


def slide(bg, fg, inner, logo="d", num=""):
    lg = (LOGO_L if logo == "l" else LOGO_D).format(h=30)
    return (f'<div style="position:relative;width:1920px;height:1080px;background:{bg};color:{fg};overflow:hidden;font-family:var(--font-sans)">{inner}'
            f'<div style="position:absolute;left:96px;bottom:72px">{lg}</div>'
            f'<div style="position:absolute;right:96px;bottom:76px;font:500 20px var(--font-mono);opacity:.6">{num}</div></div>')


def gallery(items, w, h, c=2):
    return '<div class="g-grid" style="--c:%d">' % c + "".join(
        f'<figure class="g-dofig" style="margin:0">{frame(w, h, art)}<figcaption><b>{t}</b>{d}</figcaption></figure>' for t, d, art in items) + "</div>"


def build_examples_2():
    H = "font:400 {s}px/1.05 var(--font-slab);letter-spacing:-.02em;margin:0"
    P = "font:400 {s}px/1.45 var(--font-sans);margin:0"
    M = "font:500 20px/1 var(--font-mono);letter-spacing:.045em;text-transform:uppercase;margin:0"
    slides = [
        ("Cover", "Sage field, the line in paper, one drawing. The first slide only.",
         slide("#A9B9A2", "#2B2C30", f'<div style="position:absolute;left:96px;top:96px;width:900px;display:grid;gap:32px"><h1 style="{H.format(s=96)}">Automated intelligence for the world’s hardest operations.</h1><p style="{P.format(s=32)};color:#41503A">Ardleigh · Proof of Concept review · 29 Oct 2026</p></div><img src="~/assets/illustrations/ferry-illustration-exploded-03-preview.webp" alt="" style="position:absolute;right:40px;top:140px;width:880px">', num="1")),
        ("Section", "Ink, one line. Opens each part of a deck.",
         slide("#2B2C30", "#FCFCF4", f'<h2 style="{H.format(s=120)};position:absolute;left:96px;top:380px;width:1300px">What we found on Line 82.</h2>', "l", "2")),
        ("Statement and text", "A heading that makes the point, and two columns of evidence.",
         slide("#F4F2EC", "#2B2C30", f'<div style="position:absolute;left:96px;top:96px;right:96px;display:grid;gap:56px"><h2 style="{H.format(s=72)};max-width:1400px">Ferry reads the plant the way an engineer would, without running out of time.</h2><div style="display:grid;grid-template-columns:1fr 1fr;gap:96px"><p style="{P.format(s=30)};color:#615E5E">Every site carries decades of modification that no single person still holds in their head. Control logic written by engineers who have long since left.</p><p style="{P.format(s=30)};color:#615E5E">What comes back is not a score but a finding: the tag, the logic and the procedure, with the reasoning attached.</p></div></div>', num="3")),
        ("Numbers", "Three figures at most, each with what it means.",
         slide("#A9B9A2", "#2B2C30", f'<div style="position:absolute;left:96px;top:96px;right:96px;display:grid;gap:56px"><h2 style="{H.format(s=64)}">One reactor, one afternoon.</h2><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:32px">' + "".join(f'<div style="background:#FCFCF4;border-radius:4px;padding:48px;display:grid;gap:120px"><p style="font:400 160px/1 var(--font-slab);margin:0">{n}</p><p style="{P.format(s=26)};color:#615E5E">{t}</p></div>' for n, t in [("900", "Alarms a shift, read in order."), ("11", "Days to root cause before."), ("40", "Minutes with Ferry.")]) + "</div></div>", num="4")),
        ("Product", "A product still or film in a frame, beside what it shows.",
         slide("#2B2C30", "#FCFCF4", f'<div style="position:absolute;left:96px;top:96px;width:620px;display:grid;gap:32px"><p style="{M};color:#A9B9A2">Ferry for Operations</p><h2 style="{H.format(s=64)}">The agent asks the operator, not the dashboard.</h2><p style="{P.format(s=28)};color:#D0CAC4">A stop is read, a question is asked, and the answer becomes a plan.</p></div><div style="position:absolute;right:96px;top:150px;width:1040px;border-radius:4px;overflow:hidden;border:1px solid #7D7875"><img src="~/assets/product/ferry-operations-state-3-preview.webp" alt="" style="display:block;width:100%"></div>', "l", "5")),
        ("Closing", "One action and the drawing. The last slide only.",
         slide("#A9B9A2", "#2B2C30", f'<div style="position:absolute;left:96px;top:96px;width:800px;display:grid;gap:40px;justify-items:start"><h2 style="{H.format(s=120)}">Ready to scale?</h2><p style="{P.format(s=32)};color:#41503A">Turn complexity into clarity and solve your most critical operational challenges.</p><span style="font:500 24px/1 var(--font-mono);letter-spacing:.6px;text-transform:uppercase;background:#2B2C30;color:#FCFCF4;padding:26px 40px 24px;border-radius:4px">deployferry.io</span></div><img src="~/assets/illustrations/ferry-illustration-cutaway-08-preview.webp" alt="" style="position:absolute;right:60px;top:90px;width:820px">', num="6")),
    ]
    body = note("Slides are 1920×1080, shown scaled. The real files are the <a class=ferry-link href=~/resources/templates/>PowerPoint templates</a>; use this page to build a deck in HTML or to brief an agent.") + sec("Layouts", gallery(slides, 1920, 1080)) + sec("Rules", rules(["Cover and closing are sage; sections are ink; content slides are canvas. Never two ink slides in a row.", "One idea per slide; the heading states it.", "Numbers 1, 2, 3 in the corner, never 01.", "Logo bottom left, 30px tall at 1920 wide, on every slide."]))
    STANDALONE["deck"] = ("Slide deck", '<div style="display:grid;gap:40px;padding:40px;background:#ECE9E4">' + "".join(f'<section style="width:1920px">{s[2]}</section>' for s in slides) + "</div>", "")
    page("examples/deck/", "Slide deck", "Examples", "Six slide layouts built with ferry.css at 1920×1080: cover, section, statement, numbers, product, closing.", body, head_actions=openlink("examples/deck.html", "Open alone") + dl("examples/deck.html", "HTML"))

    # ------------------------------------------------------------ social
    quote = "“Nine hundred alarms a shift. Somewhere in there is the one that matters.”"
    attr = "Site process engineering lead, Ardleigh"
    def post(bg, fg, mu, logo):
        lg = (LOGO_L if logo == "l" else LOGO_D).format(h=44)
        return (f'<div style="position:relative;width:1080px;height:1350px;background:{bg};color:{fg};overflow:hidden"><div style="position:absolute;left:72px;top:80px;right:72px;display:grid;gap:28px"><p style="{H.format(s=64)}">{quote}</p><p style="{M};font-size:18px;color:{mu}">{attr}</p></div>'
                f'<img src="~/assets/illustrations/ferry-illustration-cutaway-02-preview.webp" alt="" style="position:absolute;left:90px;right:90px;bottom:150px;width:900px"><div style="position:absolute;left:72px;bottom:64px">{lg}</div></div>')
    og = f'<div style="position:relative;width:1200px;height:630px;background:#F4F2EC;color:#2B2C30;overflow:hidden"><div style="position:absolute;left:64px;top:56px">{LOGO_D.format(h=40)}</div><h1 style="{H.format(s=56)};position:absolute;left:64px;bottom:64px;width:560px">The applied AI laboratory for industrial operations.</h1><img src="~/assets/illustrations/ferry-illustration-exploded-03-preview.webp" alt="" style="position:absolute;right:-40px;top:40px;width:680px"></div>'
    sq = f'<div style="position:relative;width:1080px;height:1080px;background:#2B2C30;color:#FCFCF4"><div style="position:absolute;left:72px;top:72px;right:72px;display:grid;gap:24px"><p style="{M};color:#A9B9A2">Line 82 · Proof of Concept</p><p style="font:400 320px/1 var(--font-slab);margin:0;letter-spacing:-.03em">40</p><p style="{P.format(s=44)};color:#D0CAC4">Minutes from a Labeller stop to its root cause, with the working shown.</p></div><div style="position:absolute;left:72px;bottom:64px">{LOGO_L.format(h=44)}</div></div>'
    li_banner = f'<div style="position:relative;width:1128px;height:191px;background:#A9B9A2;overflow:hidden"><p style="{H.format(s=34)};position:absolute;left:300px;top:58px;width:520px;color:#2B2C30">Automated intelligence for the world’s hardest operations.</p><img src="~/assets/illustrations/ferry-illustration-exploded-03-preview.webp" alt="" style="position:absolute;right:-30px;top:-60px;width:360px"></div>'
    li_personal = f'<div style="position:relative;width:1584px;height:396px;background:#F4F2EC;overflow:hidden" class="ferry-texture-grid"><div style="position:absolute;right:96px;top:80px;width:620px;display:grid;gap:24px">{LOGO_D.format(h=40)}<p style="{H.format(s=44)};color:#2B2C30">The applied AI laboratory for industrial operations.</p></div><img src="~/assets/illustrations/ferry-illustration-cutaway-05-preview.webp" alt="" style="position:absolute;left:440px;top:20px;height:360px"></div>'
    x_header = f'<div style="position:relative;width:1500px;height:500px;background:#2B2C30;overflow:hidden"><p style="{H.format(s=60)};position:absolute;right:96px;top:140px;width:640px;color:#FCFCF4">Bring every constraint into view.</p><img src="~/assets/illustrations/ferry-illustration-exploded-01-preview.webp" alt="" style="position:absolute;left:60px;top:30px;height:440px;background:#ECE9E4;border-radius:4px;padding:10px"></div>'
    body = note("Each format at its exact size, shown scaled. Quotes need sign-off; this one is sample copy from the LinkedIn template.") + "".join([
        sec("Link preview, 1200×630", gallery([("Open Graph", "The default share image for every page.", og)], 1200, 630, 1)),
        sec("LinkedIn post, 1080×1350", gallery([("Ink", "", post("#2B2C30", "#FCFCF4", "#A9B9A2", "l")), ("Sage", "", post("#A9B9A2", "#2B2C30", "#41503A", "d")), ("Canvas", "", post("#F4F2EC", "#2B2C30", "#615E5E", "d"))], 1080, 1350, 3)),
        sec("Square post, 1080×1080", gallery([("One number", "A finding in one figure, with what it means.", sq)], 1080, 1080, 2)),
        sec("Banners", gallery([("LinkedIn company, 1128×191", "Keep the left 280px clear for the page logo.", li_banner), ("LinkedIn personal, 1584×396", "Keep the left third clear for the profile photo.", li_personal), ("X header, 1500×500", "Keep the lower left clear for the avatar.", x_header)], 1584, 396, 1).replace('data-w="1584" data-h="396"><div><div style="position:relative;width:1128px', 'data-w="1128" data-h="191"><div><div style="position:relative;width:1128px').replace('data-w="1584" data-h="396"><div><div style="position:relative;width:1500px', 'data-w="1500" data-h="500"><div><div style="position:relative;width:1500px')),
    ])
    STANDALONE["social"] = ("Social images", '<div style="display:grid;gap:40px;padding:40px;background:#ECE9E4;justify-items:start">' + og + post("#2B2C30", "#FCFCF4", "#A9B9A2", "l") + post("#A9B9A2", "#2B2C30", "#41503A", "d") + post("#F4F2EC", "#2B2C30", "#615E5E", "d") + sq + li_banner + li_personal + x_header + "</div>", "")
    page("examples/social/", "Social images", "Examples", "Templates for the share image, LinkedIn posts, banners and the X header, each at its exact size, on canvas, ink and sage.", body, head_actions=openlink("examples/social.html", "Open alone") + dl("examples/social.html", "HTML"))

    # ------------------------------------------------------------ report
    A4W, A4H = 794, 1123
    pg = lambda inner, n: f'<div style="position:relative;width:{A4W}px;height:{A4H}px;background:#FFFFFF;color:#2B2C30;padding:72px 72px 96px;box-sizing:border-box;font:400 13px/1.6 var(--font-sans)">{inner}<div style="position:absolute;left:72px;right:72px;bottom:40px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #ECE9E4;padding-top:14px;font:500 10px var(--font-mono);letter-spacing:.045em;text-transform:uppercase;color:#615E5E"><span>Ferry · Line 82 review · 29 Oct 2026</span><span>{n}</span></div></div>'
    p1 = pg(f"""{LOGO_D.format(h=22)}
<p style="font:500 11px var(--font-mono);letter-spacing:.045em;text-transform:uppercase;color:#615E5E;margin:56px 0 12px">Proof of Concept review</p>
<h1 style="font:400 40px/1.05 var(--font-slab);letter-spacing:-.03em;margin:0 0 18px">Labeller stops on Line 82 fell from nine a week to two.</h1>
<p style="font:400 17px/1.45 var(--font-sans);color:#615E5E;margin:0 0 28px">Six weeks of read-only access to the historian and the alarm log, with the bottling team at Ardleigh.</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:28px">{"".join(f'<div style="border-top:2px solid #748B6A;padding-top:10px"><p style="font:400 34px/1 var(--font-slab);margin:0 0 6px">{a}</p><p style="margin:0;color:#615E5E;font-size:12px">{b}</p></div>' for a, b in [("2", "Labeller stops a week, from 9"), ("40 min", "To root cause, from 11 days"), ("+6.4%", "Line rate after the fix")])}</div>
<h2 style="font:600 17px/1.2 var(--font-slab);margin:0 0 8px">What we found</h2>
<p style="margin:0 0 12px">Doubled labels in the reject bin pointed to the pickup taking two labels at once. Glue built up on the pallets between cleaning cycles, and the interval in the maintenance plan had drifted from the one in the manual.</p>
<p style="margin:0 0 12px">The agent traced every stop to the same three tags and the same paragraph of the standard operating procedure, and the team confirmed it on the floor.</p>
<img src="~/assets/illustrations/ferry-illustration-cutaway-04-preview.webp" alt="" style="display:block;width:70%;margin:18px auto 0">""", 1)
    p2 = pg(f"""<h2 style="font:600 17px/1.2 var(--font-slab);margin:0 0 12px">Stops by machine</h2>
<div data-chart='{{"title":"","type":"bar","labels":["Wk 40","Wk 41","Wk 42","Wk 43"],"series":[{{"name":"Labeller","values":[9,7,4,2]}},{{"name":"Filler","values":[3,4,3,2]}},{{"name":"Packer","values":[2,1,2,1]}}],"xLabel":"Week"}}' style="margin-bottom:24px"></div>
<h2 style="font:600 17px/1.2 var(--font-slab);margin:0 0 8px">What changed</h2>
<table style="width:100%;border-collapse:collapse;margin-bottom:24px;font-size:12px"><thead><tr>{"".join(f'<th style="text-align:{al};font:500 10px var(--font-mono);letter-spacing:.045em;text-transform:uppercase;color:#615E5E;padding:8px 0;border-bottom:1px solid #D0CAC4">{h}</th>' for h, al in [("Change", "left"), ("Owner", "left"), ("Effect", "right")])}</tr></thead><tbody>{"".join(f'<tr><td style="padding:9px 0;border-bottom:1px solid #ECE9E4">{a}</td><td style="padding:9px 0;border-bottom:1px solid #ECE9E4">{b}</td><td style="padding:9px 0;border-bottom:1px solid #ECE9E4;text-align:right;font-family:var(--font-mono)">{c}</td></tr>' for a, b, c in [("Pallet cleaning every 4 h, from 8 h", "Maintenance", "−5 stops/wk"), ("Restart at 27,500 bph after a stop", "Shift leads", "+1.2%"), ("First-off check on every changeover", "Quality", "−1 stop/wk")])}</tbody></table>
<h2 style="font:600 17px/1.2 var(--font-slab);margin:0 0 8px">Next</h2>
<p style="margin:0 0 12px">Deployment across the four bottling lines from January, with the same team and the agent writing to the shift handover.</p>
<p style="margin:0;padding:12px 14px;background:#F6EEEA;border-left:2px solid #A46F51;font-size:12px;color:#5C3F2E">All figures in this example are fictional.</p>""", 2)
    body = note("Two A4 pages at 96 dpi (794×1123), shown scaled. Print from the standalone file with your browser's Save as PDF, margins off.") + sec("Pages", gallery([("Page 1", "Title as the finding, three numbers, the story, one drawing.", p1), ("Page 2", "A chart with its own title, a table of changes, the next step.", p2)], A4W, A4H, 2)) + sec("Rules", rules(["The title states the finding, not the topic.", "White paper, ink type, one sage rule over the numbers.", "Notes and caveats in the terracotta note box.", "Footer in DM Mono with the date as 29 Oct 2026."]))
    STANDALONE["report"] = ("Report", f'<div style="display:grid;gap:24px;padding:24px;background:#ECE9E4;justify-items:center">{p1}{p2}</div>', "@media print{body>div{padding:0!important;gap:0!important;background:none!important}body>div>div{break-after:page}}@page{size:A4;margin:0}")
    page("examples/report/", "Report", "Examples", "A two-page A4 report built with ferry.css: the finding, the numbers, a chart and the next step.", body, head_actions=openlink("examples/report.html", "Open alone") + dl("examples/report.html", "HTML"))
