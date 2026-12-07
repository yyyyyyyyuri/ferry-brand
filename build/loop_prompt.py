"""The brand film recipe: one prompt an AI coding agent can follow to make a new Ferry film in the
style of the conference loop. The agent asks the brief questions first, then makes stills, then the film."""
from kit import SITE

PROMPT = f"""You are making a silent brand film for Ferry, the AI for industrial operations, in the style of the Ferry conference loop. You build everything in the browser with code: the 3D world, the graphics, the camera and the export. Nothing is filmed.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The conference loop, the reference for the look and the camera: {SITE}/media/motion/ferry-conference-loop.mp4
- Product films you can place on screens: {SITE}/resources/product/films/
- Drawings and icons: {SITE}/resources/library/

STEP 1. ASK ME FIRST
Ask me these questions, all in one message, and wait for my answers. Suggest a default for each one so I can just say "yes".
1. What do you want to show? A place (a dairy plant, a refinery, a port), a story (a problem and how Ferry solves it), a product feature, or a mix.
2. What is it for and where will it play? A booth TV, a keynote screen, the website, social, a sales deck.
3. How long should it be, and should it loop?
4. How energetic should it be? Calm and slow (long holds, slow pulls), medium, or punchy (faster cuts, quicker moves).
5. What should it say? Paste the headlines, or ask me to draft some for approval. Or no words at all.
6. Format: 16:9 at 1920×1080, 4:5 or 9:16 for social, or something else.
7. Anything it must include or avoid: product films, use cases, a call to action at the end.
Then write back a short plan: the beats in order with rough timings, the camera move for each beat, and the words on screen. Wait for my OK.

STEP 2. STILLS
Make one still frame for every beat, at the final size, and show them to me as a contact sheet. Do not animate anything until I approve the stills.

STEP 3. THE FILM
Build a playable animatic in one HTML page: a deterministic frame(t) function, a play bar, and each section in its own block so one section can change length without moving the others. When I approve it, export it frame by frame (never screen-record in real time): 60 fps, H.264 at CRF 17, plus a small review copy under 25 MB. Send me the stills, then the animatic, then the MP4, and say what you could not do.

THE LOOK
- The world is isometric 3D, built in three.js, drawn in the Ferry illustration style: warm white faces, taupe and ink shade, an ink outline, one sage part. Units, pipe runs and instruments at a believable scale.
- Two worlds: paper (the physical plant, in colour) and ink (what the AI sees: dots, wireframes, tags, data on the dark slate). Moving from one to the other is the main trick: the plant dissolves into dots, dots settle back into the plant, the plant turns into a wireframe and its software lands on it in layers.
- Graphics sit full screen on the dark scene, never in white panels. Cards come in one at a time with a short sage sweep.
- Product films play full frame, with a one-line caption at the bottom.
- Headlines in Montagu Slab 400, revealed word by word with a short lift. Body in Figtree, tags and labels in DM Mono capitals. The Ferry logo sits small in one corner the whole time.

THE CAMERA
- One continuous camera where you can. Orthographic only: perspective cameras and offline renderers gave seams and glitches every time we tried them.
- About 30 degrees up. Every move uses one curve, cubic-bezier(.65,0,.35,1), or a constant logarithmic zoom. Orbits go clockwise seen from above.
- The moves that worked: start locked on one small part and pull out to the whole site; jump cuts between real parts, orbiting each one slowly with its tag pinned at the centre; a slow orbit while something builds; a hold on the wide shot for the end card.
- Play with scale: a button, a valve, a plant, a district.
- If it loops, the last frame must be the first frame.
- Give the depth buffer 24 bits (stencil on), or close-ups get a saw-tooth edge.
- The grade on every 3D shot: natural depth of field focused on the centre of the screen, a light handheld drift made of a few slow sines keyed to film time (zero at the loop point), a soft glow and fine film grain. No vignette, no focus pulls, no camera shake, no flashes.

ENERGY
- Calm: holds of 4 s or more, slow pulls, cuts every 5 to 8 s.
- Medium: cuts every 3 to 5 s, orbits at about 5 degrees a second.
- Punchy: cuts every 1.5 to 3 s, faster pulls, jump cuts on the beat. Still no flashes or shake.
- Whatever the energy, leave reading time: about 3 s per headline line. Exits take about 0.9 s.

RULES
- Everything is fictional: plants, lines, tags and numbers. No customer names or logos, no real figures, no competitor or AI model names.
- Never invent copy and put it on screen as final. New lines are drafts until I approve them.
- No em dashes, no leading zeros, no eyebrow labels. Deployment always has two stages.
- Colours only from design.md: slate is the darkest, sage is the one signal colour, red only means stopped.
- Never make playback wait for every clip to download: load each clip shortly before it is needed."""


PRODUCT_PROMPT = f"""You are making a silent product film for Ferry, the AI for industrial operations: the Ferry product at work on a fictional line, in the style of the Ferry product films. Nothing is screen-recorded. You hand-build the product screen as an HTML page driven by a time function, render it frame by frame with Playwright, and export an MP4.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The product films, the reference for the look and the motion: {SITE}/resources/product/films/ (the Supply plan film is the approved model)
- How the product looks: {SITE}/overview/product-ui/

STEP 1. ASK ME FIRST
Ask me these questions, all in one message, and wait for my answers. Suggest a default for each one so I can just say "yes".
1. What do you want to show? A product area (operations, maintenance, supply chain, quality), a moment (a line stops, an order arrives, a plan changes) or a feature.
2. Which line or plant? It must be fictional, like Line 7 Snack or Plant 04. What does it make?
3. What is the story? The beats in order: what happens, what Ferry's agents do, what the person approves, how it ends. Or ask me to draft it for approval.
4. Where will it play? The website, a deck, a sales follow-up, social.
5. How long should it be? Usually 12 to 20 seconds.
6. How energetic should it be? Calm (long holds, one change at a time), medium, or punchy (quicker camera, more changes per beat).
7. Format: 16:9 at 1920×1080, or 4:5 or 9:16 for social.
Then write back the timeline as a numbered list with seconds, one line per beat, with the camera move and what changes on screen. Flag every label, message or number you wrote yourself. Wait for my OK.

STEP 2. STILLS
Render stills at the key moments, always including frame 0 and the last frame, and show them to me at full size. Fix anything clipped, wrapped or overlapping before the full render. Do not render the film until I approve the stills.

STEP 3. THE FILM
Render the MP4 at 1920×1080, 30 fps, H.264, no audio, faststart, plus a contact sheet of frames every 1.5 s so I can check the whole arc and the loop point.

THE SCREEN
- A 1600×900 page rendered at 1.2× to 1920×1080, on the warm canvas, no browser chrome.
- Top bar: a small Ferry mark, a mono breadcrumb ("PLANT 04 · SUPPLY PLAN"), the page title in Montagu Slab, and chips on the right, including a live clock that ticks through the film.
- A row of KPI cards: title, a big number in Montagu Slab with a mono unit, and a status badge whose wash says the state.
- One main card with a headline that narrates the story: calm at the start, a question when something breaks, the result when it is solved. Under it, panels: tables, charts, a Gantt or a list of changes.
- A right sidebar, "Ferry agents": a status pill (Watching when idle, Working while acting) and a feed where agents post short messages that name the machine and the cause.
- Colours, type and radii only from design.md. Montagu Slab for titles and big numbers, Figtree for text, DM Mono for labels and every number in a table or chip. Data blue for incoming, copper for changing, red only for stopped or broken, sage for done.
- No circles anywhere: markers, avatars and chart points are small squares. Slate is the darkest colour, never black. No decorative dividers.

THE MOTION
- One easing for everything: cubic-bezier(.65,0,.35,1). No bounce, spring or overshoot.
- The camera is a CSS transform over the page. Moves take 0.7 to 0.8 s. Zoom about 1.2 for a centred card, 1.4 for two related panels, 2 for one panel. Hold each framing 1.5 to 2.3 s, then return to the full view before the action.
- When a panel is in focus, everything else fades to about a third.
- Inside a beat: the camera and the fade start together, the content changes once the camera has nearly arrived, and the matching agent message lands in the sidebar just after.
- Numbers count up, they never jump. Charts morph between versions. Colour changes take about half a second.
- New events arrive as a card centred over a soft veil, then shrink and fly into the part of the screen they update.
- The action: the approve button lifts to the centre, a drawn cursor glides to it and clicks, it shows its done state, then goes back to its place.
- The cursor is a slate arrow with a cream outline. It is visible at rest and for clicks, hidden while the camera tours panels. A click presses the arrow and leaves a small square sage ripple.
- Pace: at least 0.7 s between beats, and every changed number must be readable. When in doubt, fewer changes per beat.
- It opens calm: about a second of the start state before anything moves. It loops: after the last beat, hold, then reset everything to the start state over about 0.8 s, so the first and last frames are identical.
- Rendering: drive everything from one virtual clock. At the end of every frame, pause every running animation and set its time from that clock, or frames will drift.

RULES
- Everything is fictional: lines, plants, products, codes, order numbers, customers and figures. Never a customer's name, logo or real data. No bottling lines.
- Never invent final copy. Use my story, and flag anything you wrote yourself.
- No em dashes, no leading zeros, no eyebrow labels. Separate inline facts with " · ". Deployment always has two stages."""
