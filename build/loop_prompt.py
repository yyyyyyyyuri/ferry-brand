"""The brand film recipe: one prompt an AI coding agent can follow to make a new Ferry film in the
style of the conference loop. The agent asks the brief questions first, then makes stills, then the film."""
from kit import SITE
from gems import GEMS, usable

PROMPT = f"""You are making a silent brand film for Ferry, the AI for industrial operations, in the style of the Ferry conference loop. The film is made from Ferry illustrations and photographs, made with the Ferry image prompts below, and brought to life with code: a camera that moves over them, dissolves into dots, layers of data, and cuts. Nothing is filmed and nothing is a generic 3D render.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The conference loop, the reference for the look, the pace and the camera: {SITE}/media/motion/ferry-conference-loop.mp4 (pull frames from it and look at them)
- The image library, Ferry visuals you can reuse as they are: {SITE}/resources/library/
- Product films you can place on screens: {SITE}/resources/product/films/

STEP 1. ASK ME FIRST
Ask me these questions, all in one message, and wait for my answers. Suggest a default for each one so I can just say "yes".
1. What do you want to show? A place (a dairy plant, a refinery, a port), a story (a problem and how Ferry solves it), a product feature, or a mix.
2. What is it for and where will it play? A booth TV, a keynote screen, the website, social, a sales deck.
3. How long should it be, and should it loop?
4. How energetic should it be? Calm, medium or punchy.
5. Words on screen? The default is none: the pictures carry it. If I want words, I paste them.
6. Format: 16:9 at 1920×1080, 4:5 or 9:16 for social, or something else.
7. Anything it must include or avoid: product films, a logo end card, a call to action.
Then write back a short plan: the beats in order with rough timings, the camera move for each beat, and the visuals each beat needs. Wait for my OK.

STEP 2. THE VISUALS
List every visual the film needs. For each one, first look in the image library: reuse a Ferry image when one fits. For the rest, write the filled-in Ferry image prompt (from the end of this message: Cutaway, Exploded, Object, Icon or Photograph), with the subject in the square brackets.
- Ask before generating anything: generation costs credits. If you can make images, generate one first and show it to me before the rest. If you can't, give me the filled prompts and I will generate them (Gemini or another image model) and put the files in a folder for you.
- Plan the visuals for the camera: a wide cutaway of the whole place plus close-ups of the parts you will zoom into, drawn at the same angle so one can dissolve into the other; parts that will move or separate as their own images on plain stone so you can cut them out.
- Pick drawings that are mostly white and taupe with sage on one part; a drawing with sage everywhere reads too loud on screen.
- Every visual is in the Ferry style: isometric at 30 degrees, light from the upper left, warm white #FCFCF4, taupe #B3AAA3, ink #2B2C30, one part in sage. If a generated image misses the style, regenerate it; never restyle it with filters.

STEP 3. STILLS
Make one still frame for every beat from those visuals, at the final size, and show them to me as a contact sheet. Do not animate anything until I approve the stills.

STEP 4. THE FILM
Build a playable animatic in one HTML page: a deterministic frame(t) function, a play bar, and each section in its own block so one section can change length without moving the others. When I approve it, export it frame by frame (never screen-record in real time): 60 fps, H.264 at CRF 17, plus a small review copy under 25 MB. Send me the stills, then the animatic, then the MP4, and say what you could not do.

THE CAMERA
- The camera is a 2D transform over a large canvas where the visuals sit at their real relative sizes, so everything stays in the isometric angle of the drawings. No perspective, no tilting the drawings.
- Play with scale. The signature move: start locked on one small part (a button, a valve) filling the frame, hold, then pull out on a constant logarithmic zoom to the unit, the plant, the whole site. Use the close-up and the wide image and dissolve between them at the moment they line up. Never enlarge a drawing past about 1.5 times its own resolution: if the library has no close-up, the close-up is a visual to generate.
- Pans run along the isometric axes, never straight up or across.
- Jump cuts between parts of the place, about 2.5 s each, each part drifting slowly with its tag in DM Mono pinned at the centre of the frame.
- Depth: put cut-out parts on their own layers and move them slightly faster than the background; blur the layers far from the subject a little (7 px at most at 1080).
- Every move uses one curve, cubic-bezier(.65,0,.35,1), or a constant logarithmic zoom. No shake, no flashes.
- If it loops, the frame after the last one is the first frame: render frames 0 to N-1 so that frame N would equal frame 0 (the grain is the only thing allowed to differ). A loop usually ends by zooming back into the part it started on.

FROM THE PHYSICAL TO WHAT THE AI SEES
This is the heart of the Ferry film. Two worlds: paper (the illustrations, on stone) and ink (what Ferry sees, on ink #2B2C30).
- Dots: when the drawing turns into what Ferry sees, the ground turns from stone to ink and the drawing's pixels become small paper-coloured dots, so the picture dissolves into a drifting field and can rebuild into another picture. Keep the field sparse and varied (a few thousand dots, slightly different sizes and brightness), and give the drift a direction, never random noise.
- Wireframe: trace the edges of an illustration into fine paper lines on ink: the same place as a technical drawing.
- Layers of data on the wireframe, one at a time, each at its real position: instrument tags, flow along the pipes, control loops, alarms. Sage marks only what matters: the active tag, the path being traced.
- Cards (icon, title, one line) come in one at a time with a short sage sweep.
- Product films play full frame on a dark ground.

THE GRADE
A light handheld drift made of a few slow sines (zero at the loop point), a faint bloom on the lightest areas and fine film grain (about 3% luminance noise, changing every frame). No vignette, no focus pulls, no colour filters on the drawings. The Ferry logo sits small in one corner: dark on stone, light on ink, crossfading when the ground changes.

ENERGY
- Calm: holds of 4 s or more, slow pulls, cuts every 5 to 8 s.
- Medium: cuts every 3 to 5 s.
- Punchy: cuts every 1.5 to 3 s, faster pulls. Still no flashes or shake.
- Short films (under 15 s): one idea, one move or two, holds scaled down in proportion.

RULES
- Everything is fictional: plants, lines, tags and numbers. No customer names or logos, no real figures, no competitor or AI model names.
- Words on screen only if I gave them. Headlines in Montagu Slab 400, sentence case, fully on screen for at least 2 s. No em dashes, no leading zeros, no eyebrow labels.
- Colours only from design.md: ink is the darkest, sage is the one signal colour, red only means stopped.

THE FERRY IMAGE PROMPTS
Use these as they are; only replace the words in square brackets.
""" + "".join(f"\n--- {g['title'].upper()} ---\n{usable(g)}\n" for g in GEMS if g['key'] in ('cutaway', 'exploded', 'object', 'icon', 'photo'))


PRODUCT_PROMPT = f"""You are making a silent product film for Ferry, the AI for industrial operations: the Ferry product at work on a fictional line, in the style of the Ferry product films. Nothing is screen-recorded. You hand-build the product screen as an HTML page driven by a time function, render it frame by frame with Playwright, and export an MP4.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The product films, the reference for the look and the motion: {SITE}/resources/product/films/ (the Supply plan film is the approved model)
- How the product looks: {SITE}/overview/product-ui/
- The Ferry mark for the top bar: {SITE}/assets/logo/ferry-mark-dark.svg

STEP 1. ASK ME FIRST
Ask me these questions, all in one message, and wait for my answers. Suggest a default for each one so I can just say "yes".
1. What do you want to show? A product area (operations, maintenance, supply chain, quality), a moment (a line stops, an order arrives, a plan changes) or a feature.
2. Which line or plant? It must be fictional, like Line 7 Snack or Plant 04. What does it make?
3. What is the story? The beats in order: what happens, what Ferry's agents do, what the person approves, how it ends. Or ask me to draft it for approval.
4. Where will it play? The website, a deck, a sales follow-up, social.
5. How long should it be? Usually 12 to 20 seconds. Under 12 seconds, keep one change per beat and shorten the holds to about a second.
6. How energetic should it be? Calm (long holds, one change at a time), medium, or punchy (quicker camera, more changes per beat).
7. Format: 16:9 at 1920×1080, or 4:5 or 9:16 for social.
Then write back the timeline as a numbered list with seconds, one line per beat, with the camera move and what changes on screen. Flag every label, message or number you wrote yourself. Wait for my OK.

STEP 2. STILLS
Render stills at the key moments, always including frame 0, the busiest middle frame and the last frame, and show them to me at full size. Fix anything clipped, wrapped or overlapping before the full render. Do not render the film until I approve the stills.

STEP 3. THE FILM
Render the MP4 at 1920×1080, 30 fps, H.264, no audio, faststart, plus a contact sheet of frames every 1.5 s so I can check the whole arc and the loop point.

THE SCREEN
- A 1600×900 page rendered at 1.2× to 1920×1080, on the warm canvas, no browser chrome.
- Top bar: a small Ferry mark, a mono breadcrumb ("PLANT 4 · SUPPLY PLAN"), the page title in Montagu Slab, and chips on the right, including a live clock that ticks through the film.
- A row of KPI cards: title, a big number in Montagu Slab with a mono unit, and a status badge whose wash says the state.
- One main card with a headline that narrates the story: calm at the start, a question when something breaks, the result when it is solved. Under it, panels: tables, charts, a Gantt or a list of changes.
- A right sidebar, "Ferry agents": a status pill (Watching when idle, Working while acting) and a feed where agents post short messages that name the machine and the cause.
- Colours, type and radii from design.md, with these film colours: canvas #F4F2EC, cards #FFFFFF, panels #EFEDE7, border #D0CAC4, ink #2B2C30, sage #4C6145 (wash #E3EBDD), data blue #617E94 (wash #E2EAF0), copper #A46F51 (wash #EFE3D2), red #9B3A2A (wash #F4DEDA). Montagu Slab for titles and big numbers, Figtree for text, DM Mono for labels and every number in a table or chip. Data blue for incoming, copper for changing, red only for stopped or broken, sage for done.
- No circles anywhere in films (this overrides design.md, which allows round dots on the website): markers, avatars and chart points are small squares. Slate is the darkest colour, never black. No decorative dividers.

THE MOTION
- One easing for everything: cubic-bezier(.65,0,.35,1). This is the film curve; the website UI curve in design.md does not apply to films. No bounce, spring or overshoot.
- The camera is a CSS transform over the page. Moves take 0.7 to 0.8 s. Zoom about 1.2 for a centred card, 1.4 for two related panels, 2 for one panel. Hold each framing 1.5 to 2.3 s, then return to the full view before the action.
- When a panel is in focus, everything else fades to about a third.
- Inside a beat: the camera and the fade start together, the content changes once the camera has nearly arrived, and the matching agent message lands in the sidebar just after.
- Numbers count up, they never jump. Charts morph between versions. Colour changes take about half a second.
- New events arrive as a card centred over a soft veil, then shrink and fly into the part of the screen they update.
- The action: the approve button, a large sage block with a Montagu Slab word and a mono line of what it will do, lifts to the centre, a drawn cursor glides to it and clicks, it shows its done state, then goes back to its place.
- The cursor is a slate arrow with a cream outline. It is visible at rest and for clicks, hidden while the camera tours panels. A click presses the arrow and leaves a small square sage ripple.
- Pace: at least 0.7 s between beats, and every changed number must be readable. When in doubt, fewer changes per beat.
- It opens calm: about a second of the start state before anything moves. It loops: after the last beat, hold, then reset everything to the start state over about 0.8 s, so the first and last frames are identical. Numbers and the clock count back during the reset.
- Rendering: drive everything from one virtual clock. At the end of every frame, pause every running animation and set its time from that clock, or frames will drift.

RULES
- Everything is fictional: lines, plants, products, codes, order numbers, customers and figures. Never a customer's name, logo or real data. No bottling lines.
- Never invent final copy. Use my story, and flag anything you wrote yourself.
- No em dashes, no leading zeros, no eyebrow labels. Separate inline facts with " · ". Deployment always has two stages."""
