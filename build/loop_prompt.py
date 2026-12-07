"""The conference loop recipe: one prompt an AI coding agent can follow to make a new booth film
for another event or another place, with the same structure, cameras and grade as the Düsseldorf loop.
Blanks are [[id|default]], filled by the builder on the Brand films page (guide.js)."""
from kit import SITE

SLOTS = [
    ("event", "Event", "Hannover Messe 2027"),
    ("place", "Place to show", "a dairy plant with spray dryers and silos"),
    ("part", "Part the film starts on", "the push button on a steam valve positioner"),
    ("cuts", "Five parts for the jump cuts", "boiler, spray dryers, milk silos, power house, steam valve"),
    ("screen", "Screen", "a 55 inch TV at 1920×1080, landscape"),
]

PROMPT = f"""You are making a silent booth film for Ferry, the AI for industrial operations, to loop on [[screen|SCREEN]] at [[event|EVENT]]. It follows the Ferry conference loop shot for shot, but in a new place: [[place|PLACE]]. Build it in the browser with code, render it frame by frame, and export an MP4.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The original film, to match shot for shot: {SITE}/media/motion/ferry-conference-loop.mp4
- Product films for the screen shots: {SITE}/resources/product/films/
- Drawings and icons: {SITE}/resources/library/
- Fonts: Montagu Slab 400 for headlines, Figtree for body, DM Mono for tags (Google Fonts)

WORK IN THIS ORDER
1. Still frames first. Make one 1920×1080 still for every shot below and show them to me as a contact sheet. Do not animate anything until I approve the stills.
2. Then a playable animatic in one HTML page: a deterministic frame(t) function, a play bar, and each act in its own block so one act can change length without moving the others.
3. Then the export: step frame(t) frame by frame (never screen-record in real time), 1920×1080 at 60 fps, H.264 at CRF 17, plus a 1280 wide review copy under 25 MB.

THE WORLD AND THE CAMERA
- Build [[place|PLACE]] as one isometric 3D world in three.js: every unit, pipe run and instrument at a believable scale, drawn in the Ferry illustration style (warm white faces, taupe and ink shade, an ink outline, one sage part).
- One continuous camera for the whole film. Orthographic only: perspective cameras and offline renderers gave seams and glitches every time we tried them.
- Elevation 30 degrees. Every move uses one curve, cubic-bezier(.65,0,.35,1), or a constant logarithmic zoom. Orbits always go clockwise seen from above.
- Give the depth buffer 24 bits (stencil on), or close-ups get a saw-tooth edge.
- The grade on every 3D shot: natural depth of field focused on the depth at the centre of the screen (sharp up to 10% of the depth range, full blur at 60%, 7 px blur at most), a light handheld drift made of a few slow sines keyed to film time so it carries across cuts, a soft glow, fine film grain. No vignette, no focus pulls, no camera shake, no flashes.
- The last frame must be the first frame, so the loop has no seam. Ease the handheld drift to zero at the seam.

THE FILM, ABOUT 3 MINUTES
Use these headlines word for word and add no others. Headlines are Montagu Slab 400, white on the dark scene, revealed word by word with a short lift; section titles sit top left at 60 px. Short captions in Figtree sit on a soft gradient at the bottom. The Ferry logo sits small in a bottom corner the whole time. No eyebrow labels, no lower thirds, no URL.

Opener (0:00 to 0:25)
- Start locked on [[part|PART]], filling the frame, in full colour. Hold 1.5 s, then pull out on a constant logarithmic zoom through the unit, the plant and the whole site.
- Title, centred: "The Future of" / "Autonomous Operations".

Act 1, context (0:25 to 0:55)
- The site dissolves into points that stream right and become one drifting field of round dots. Centred: "Today's AI is a generalist."
- Full page: "The gap is context."
- Title "Your plant, in depth." Three context cards, one at a time, each sliding in from the right with a sage sweep: Drawings, Control logic, Live plant data. Each one changes the dots: Drawings gives them shape (they snap into the plant layout), Control logic gives them connections (links along the real pipe runs), Live plant data gives them life (packets and values).
- The dots settle into the plant in waves while the camera orbits about 12 degrees. Top left: "Start with the physical." Caption: "Ferry builds a tagged map of how material really moves through the plant."

Act 2, the map (0:55 to 1:40)
- Jump cuts, about 2.5 s each, to five real parts: [[cuts|FIVE PARTS]]. The camera orbits each one clockwise at 5 degrees a second, with its tag in DM Mono pinned at the centre of the frame.
- "Then overlay its digital counterpart." The plant turns into a faint wireframe and the software side lands on it in layers, each at its real position: instruments with P&ID symbols, flow along the pipes, control loops, interlocks with a lock, alarms, then the logic as code. The camera turns 60 degrees and slowly pulls out.
- "Tie the map to how the plant runs today."
- Bridge: "Ferry builds use cases on your physical & digital footprint." Four equal cards land one by one with a sage sweep: Root cause analysis, Line troubleshooting, Maintenance, Supply chain.

Act 3, at work (1:40 to 2:40)
- "One command." A full-screen terminal types: "Run a root cause analysis on the steam turbine system".
- "A full root cause analysis." A live chart: solid actuals with square points, a dashed forecast with a widening band, the camera following the line. The answer cards land one by one, labelled Forecast, Sensor anomaly and Automated RCA. The headline becomes "Your best process engineer, watching every unit."
- A laptop lid opens at eye level, then a jump cut to the product films full frame, each with a one-line caption and a sage use case badge in the logo's corner. Captions: "A stop, diagnosed with the operator." "Guided recovery, one step at a time." "The repeat fault, found and fixed." "Optimise the when and where of maintenance." "Predict and plan end-to-end supply chains." At the end, pull back to the laptop and close the lid.

Close (2:40 to 3:00)
- Hold wide on the whole site for about 4.5 s with the end card, centred: "Bringing Frontier Intelligence" / "into the physical world".
- Then orbit clockwise and zoom back in to [[part|PART]], landing exactly on the first frame.

RULES
- Everything is fictional: plants, lines, tags and numbers. No customer names or logos, no real figures, no competitor or AI model names.
- No em dashes, no leading zeros, no eyebrow labels. Deployment always has two stages.
- Colours only from design.md: slate is the darkest, sage is the one signal colour, red only means stopped.
- Leave reading time: about 3 s per headline, longer for two lines. Exits take about 0.9 s.
- Never make playback wait for every clip to download: load each clip shortly before it is needed.
- Send me the stills, then the animatic link, then the MP4. Say what you could not do."""
