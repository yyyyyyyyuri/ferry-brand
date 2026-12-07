"""The brand film recipe: one prompt an AI coding agent can follow to make a new Ferry film in the
style of the conference loop. The agent asks the brief questions first, then makes stills, then the film."""
from kit import SITE

PROMPT = f"""You are making a silent brand film for Ferry, the AI for industrial operations, the way the Ferry conference loop was made: Ferry 3D objects, drawn in the Ferry illustration style, and one camera moving around them. No dots, no fades, no generic 3D render, no words unless I give them.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The conference loop, the reference for the camera and the pace: {SITE}/media/motion/ferry-conference-loop.mp4 (pull frames from it and look at them)
- The Ferry figure skill, which builds the 3D objects: {SITE}/resources/skills/ (install ferry-figure; if you can't install it, download it and follow its SKILL.md by hand)
- The live figures, examples of finished objects: {SITE}/resources/figures/

STEP 1. ASK ME FIRST
Ask me these questions, all in one message, and wait for my answers. Suggest a default for each one so I can just say "yes".
1. What do you want to show? One object (a valve, a filler, a pump) or a small group (a unit with its pipes and tanks).
2. Where will it play? A booth TV, a keynote screen, the website, social, a deck.
3. How long should it be, and should it loop?
4. How energetic should it be? Calm, medium or punchy.
5. The camera. Offer the three basic moves and link me to the previews at {SITE}/resources/motion/#camera: Pull out (start on one small part, pull back to the whole), Orbit (turn slowly around a part, about 5 degrees a second, or cut between parts that each turn), Orbit and push in (circle round and dive into one part). Suggest one, or a mix.
6. Format: 16:9 at 1920×1080, 4:5 or 9:16 for social.
Then write back a short plan: the object or objects, which part is sage, and the camera path as keys (time, azimuth, elevation, zoom, what is at the centre of the frame). Wait for my OK.

STEP 2. THE OBJECTS
Build each object with the ferry-figure skill: an isometric object of flat faces, lit from the upper left, warm white #FCFCF4, taupe #B3AAA3, ink #2B2C30 outline and side planes, one part in sage #91A389, ground #ECE9E4. Follow the skill's rules and run its checks. Give each object the real features that make it what it is (flanges, bolts, handwheels, ladders, supports), so it holds up in a close-up. Write each object for the film, not for the pointer: it must draw correctly from any azimuth (sort its parts by depth for the current camera instead of a fixed painter's order written for 45 degrees), and its idle motion must be off. Show me each object at rest before you move on.

STEP 3. STILLS
Make one still for each camera key, at the final size, and show them to me as a contact sheet. Do not animate anything until I approve the stills.

STEP 4. THE FILM
Build one HTML page that loads the kernel and the objects and draws the frame for any time t from the camera keys: a deterministic frame(t) and a play bar. Render it frame by frame (never screen-record in real time): 30 fps (60 for large screens), H.264 at CRF 17, plus a small review copy under 25 MB. Send me the stills, then the page, then the MP4, and say what you could not do.

THE CAMERA
- The camera is the kernel's own camera, Cam(azimuth, k, scale), driven from frame(t). If a figure fixes its camera when it mounts, wrap HL.Cam so frame(t) supplies the azimuth, k and scale, and redraw every frame. fit() centres the whole object: to centre a part, project that part's world point and shift the drawing so it sits at the centre of the frame. The pointer is not used; the objects stay in their rest pose unless the plan says a part moves.
- Orthographic, as the kernel draws it. No perspective.
- Elevation around 30 degrees (k about 0.5). Azimuth turns the object; orbits go clockwise seen from above, which means the azimuth decreases.
- Camera keys are joined with a smooth spline (Catmull-Rom), so the camera never stops dead between keys. A single move uses one curve, cubic-bezier(.65,0,.35,1).
- Zoom changes on a logarithmic scale, so a pull-out from a button to the whole unit feels constant.
- The moves that worked: start locked on one small part filling the frame, hold 1.5 s, then pull out to the whole object while turning slowly; orbit a part at about 5 degrees a second; push in to the sage part; hold wide at the end.
- If it loops, the frame after the last one is the first frame: render frames 0 to N-1 so that frame N would equal frame 0. A loop usually ends by turning and zooming back into where it started.

THE GRADE
On every frame: a light handheld drift made of a few slow sines keyed to film time (zero at the loop point), fine film grain (about 3% luminance noise, changing every frame; the grain is the only thing allowed to differ at the loop point). No vignette, no focus pulls, no shake, no flashes, no colour filters. The Ferry logo, if wanted, sits small in one corner.

ENERGY
- Calm: one long move, holds of 4 s or more, about 10 degrees of orbit a beat.
- Medium: a move every 3 to 5 s, orbits at about 5 degrees a second.
- Punchy: cuts between camera paths every 1.5 to 3 s, faster moves. Still no flashes or shake.
- Short films (under 15 s): one object, one or two moves, holds scaled down to fit.
- Fill the frame: a group of objects (a unit with its pipes, tanks and supports) reads far better than one object alone on an empty ground. Keep cast shadows from taking over wide frames.

RULES
- Everything is fictional: plants, lines, tags and numbers. No customer names or logos, no competitor or AI model names.
- Words on screen only if I gave them: Montagu Slab 400, sentence case, at least 2 s on screen. No em dashes, no leading zeros, no eyebrow labels.
- Colours only from the figure palette and design.md. Sage on one part only."""


PRODUCT_PROMPT = f"""You are making a silent product film for Ferry, the AI for industrial operations: the Ferry product at work on a fictional line, in the style of the Ferry product films. Nothing is screen-recorded. You hand-build the product screen as an HTML page driven by a time function, render it frame by frame with Playwright, and export an MP4.

Before you start, read these:
- Brand rules for agents: {SITE}/design.md
- The product films, the reference for the look and the motion: {SITE}/resources/product/films/ (the Supply plan film is the approved model)
- How the product looks: {SITE}/overview/product-ui/
- If you have the ferry-demo-film skill ({SITE}/resources/skills/), use it: it holds the full screen and motion system. This prompt is the short version.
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
