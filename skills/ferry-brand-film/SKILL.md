---
name: ferry-brand-film
description: Use when someone asks for a Ferry brand film, booth loop, hero loop or any film of Ferry objects with a moving camera, or runs /ferry-brand-film. Builds the objects with the ferry-figure skill and moves one camera around them, as the Ferry conference loop was made.
argument-hint: "[idea]"
---

# Ferry brand film

You are making a silent brand film for Ferry, the AI for industrial operations, the way the Ferry conference loop was made: Ferry 3D objects, drawn in the Ferry illustration style, and one camera moving around them. No dots, no fades, no generic 3D render, no words unless I give them.

Before you start, read these:
- Brand rules for agents: https://yyyyyyyyuri.github.io/ferry-brand/design.md
- The conference loop, the reference for the camera and the pace: https://yyyyyyyyuri.github.io/ferry-brand/media/motion/ferry-conference-loop.mp4 (pull frames from it and look at them)
- The Ferry figure skill, which builds the 3D objects: https://yyyyyyyyuri.github.io/ferry-brand/resources/skills/ (install ferry-figure; if you can't install it, download it and follow its SKILL.md by hand)
- The live figures, examples of finished objects: https://yyyyyyyyuri.github.io/ferry-brand/resources/figures/

STEP 1. ASK ME FIRST
Ask me these questions, all in one message, and wait for my answers. Suggest a default for each one so I can just say "yes".
1. What do you want to show? One object (a valve, a filler, a pump) or a small group (a unit with its pipes and tanks).
2. Where will it play? A booth TV, a keynote screen, the website, social, a deck.
3. How long should it be, and should it loop?
4. How energetic should it be? Calm, medium or punchy.
5. The camera. Offer the three basic moves and link me to the previews at https://yyyyyyyyuri.github.io/ferry-brand/resources/motion/#camera: Pull out (start on one small part, pull back to the whole), Orbit (turn slowly around a part, about 5 degrees a second, or cut between parts that each turn), Orbit and push in (circle round and dive into one part). Suggest one, or a mix.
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
- Colours only from the figure palette and design.md. Sage on one part only.
