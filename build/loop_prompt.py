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
