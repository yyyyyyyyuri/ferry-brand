---
name: "ferry-demo-film"
description: "Build a Ferry product demo film (Screen Studio style: zooms, isolation, drawn cursor, seamless loop) from a storyline. Use when someone asks for a Ferry product film, demo film or product video, or runs /ferry-demo-film."
---

# Ferry demo film

Makes a looping 1920×1080 H.264 film of a Ferry product screen, built on the client-approved design and motion system of `ferry_supply_plan_v15.mp4` (Supply Chain page). The screen is a hand-built HTML page driven by a time function, rendered frame by frame with Playwright. No screen recording, no After Effects.

The content (screen, data, story) changes for every film. The look and the motion (sections 4 and 5) do not: the client approved them, so every film must look and move like v15.

## 0. Read first

1. Watch the reference: https://yyyyyyyyuri.github.io/ferry-brand/media/films/ferry-supply-plan.mp4 (the approved film). Pull frames from it with ffmpeg and look at them before you build.
2. Read the brand rules for agents: https://yyyyyyyyuri.github.io/ferry-brand/design.md. Sections 3 to 5 below override it for films (squares instead of circles, the film easing, the film colours).
3. Build the screen from sections 3 and 4 and the engine notes in section 5. Keep the components and the engine identical from film to film; only the layout, data and timeline change.

## 0b. Ask first

Before anything else, ask in one message, with a suggested default for each: what to show (a product area, a moment or a feature), which fictional line or plant, the story beat by beat (or offer to draft it), where it will play, how long (usually 12 to 20 s), how energetic (calm, medium or punchy), and the format. Wait for the answers.

## 1. Rules

- Never invent final copy. Use the client's storyline and any reference video/screens attached. Anything you had to write (labels, agent messages, detail rows) gets flagged in the reply as yours.
- Made-up product codes, SKUs, order numbers, plant names and customers (format like 418-207, A-4471, Plant 4). Never real client data.
- No bottling or bottle-line scenes.
- No em dashes in any on-screen text. US English. Separate inline facts with " · ".
- No decorative dividers, no circles anywhere (markers, avatars, chart points, ripples are squares, 1 to 2px radius), darkest colour is slate #2B2C30 (no black).
- Headlines bolder than the website default: Montagu Slab 600 for h1/h2/panel titles/big numbers in overlays and buttons, 500 for KPI numbers.

## 2. Setup

You need Node, ffmpeg and a Chromium browser (Chrome or Brave). Use `playwright-core` with `chromium.launch({ executablePath: <path to the browser> })`; ask before downloading a browser. Load Montagu Slab, Figtree and DM Mono from Google Fonts (or the @fontsource npm packages if Google Fonts is blocked). Keep `plan.html` (the screen and its `frame(t)`) and `rec.cjs` (the renderer) in one folder for the film.

## 3. Tokens

- Surfaces: canvas #F4F2EC, card #FFF, panel #EFEDE7, sidebar #F1EFE9, feed well #E6E3DC, border #D0CAC4.
- Text: ink #2B2C30, body grey #45464B, muted #615E5E, faint #8C8782.
- Brand: sage #4C6145, olive #8C9563, mark #5B6F53, mark-wash #E3EBDD (border #B9C7B1).
- State: data blue #617E94 (wash #E2EAF0, border #A9BBC9), annotation copper #A46F51 (wash #EFE3D2, border #D1B79A), error #9B3A2A (wash #F4DEDA, border #E3B9B0), neutral grey-wash #E9E7E2, forecast mustard #8B7B3F.
- Type: Montagu Slab (display), Figtree (body), DM Mono (labels and all numbers in tables/chips; 12px uppercase at .045em).
- Radii: 4px cards/panels/chips, 3px tags/cells/messages, 1 to 2px markers and Gantt blocks.

## 4. Design system (from v15, client-approved)

**Frame.** Page 1600×900 rendered at 1.2× (1920×1080). Grid: main area 1222px + right sidebar 378px. Everything sits on the warm canvas; no browser chrome.

**Top bar (74px, bottom border).** Left: small outlined Ferry mark (slate line icon), mono breadcrumb in muted ("PLANT 4 · SUPPLY PLAN"), then the page title in Montagu Slab 600 30px. Right: a row of white chips (1px border, 4px radius, mono 12px uppercase): version chips and a live clock that ticks in real seconds through the film. A chip that has been updated turns mark-wash.

**KPI row.** 5 equal white cards, 24px gap, small grey chevron between cards to show flow. Each card: title Figtree 500 18px; value Montagu Slab 500 36px with a mono uppercase unit next to it; full-width status badge (32px tall, mono 12px, square 9px marker) whose wash colour states the status (grey neutral, sage ok, blue incoming, copper changing, red broken). An empty value is a short slate bar, not text.

**Main card.** One big white card. Top: situation headline Montagu Slab 600 31px and a 17px grey sub-line. The headline is the story's narrator: calm statement at the start, a question when something breaks, the result when resolved. Below it, a 2-column grid of panels.

**Panels.** Two kinds: grey panels (#EFEDE7, no border) for working data such as tables and Gantt, white cards with 1px border for charts and lists. Panel title Montagu Slab 600 20px top-left; a status tag top-right (white, bordered, mono uppercase, turns red/sage/blue wash by state).

**Tables.** Mono numbers centred, Figtree row labels left, mono day headers in muted. Empty cells show a light "·". Status rows (like cover) sit in boxed cells with a wash. Incoming values in data blue, failing cells red wash, changed cells copper wash. Fixed table layout so columns never shift.

**Gantt.** Day columns with faint 1px gridlines, row labels left. Blocks in sage, olive or ink with cream mono codes, 2px radius; changeovers are thin blue-grey slivers; inbound deliveries are white outlined chips, sage outline when new. A row being changed has its label turn copper.

**Charts.** Slate 2px lines; actuals solid with filled square points, forecast dashed with hollow square points; sage confidence band; a copper/red band for an added effect; dotted vertical divider between actual and forecast; mono uppercase axis labels below. Callouts are small blue-wash mono chips near the point; effect labels in red mono.

**Lists with changes.** Columns NOW and NEW in mono muted headers. A changed value is struck through in faint grey; the new value appears beside it in a sage-wash chip with a sage border. A new item gets a tiny mono "NEW" after its name.

**Primary action button.** Large sage block (73px tall): "OK" in Montagu Slab 600 44px, title Figtree 500 19px, mono sub-line listing what it will do ("+8,500 UNITS · 3 POS · 2 CHANGEOVERS"). Shown at 42% opacity until the plan is ready, full when ready. Done state: mark-wash background, sage border, sage slab word ("Released") with a two-line mono confirmation.

**Right sidebar "Ferry agents".** Left border, #F1EFE9 background. Title Montagu Slab 600 25px with a status pill (sage "WATCHING" when idle, copper "WORKING" while acting). Filter chips row (one per agent, square colour dot). Feed in a darker well, bottom-aligned, newest at the bottom, items slide up into place. Two item types: an event line (mono uppercase muted with a square colour marker and time) and an agent turn (18px coloured square avatar, mono agent name and time, then a white bordered message box in Figtree 15px, indented). Agent colours: Orders blue, Forecast mustard, Planning sage, Procurement copper. At the bottom: input field "Message the agents" and a slate SEND button with mono label.

**Event overlay card.** When something new arrives: a white card centred on screen, 1.5px border in the event's colour, long soft shadow, over a canvas veil (rgba(244,242,236,.78)). Inside: mono header with square marker ("NEW ORDER · A-4471 · 07:41:09"), the headline fact in Montagu Slab 600 44px, one grey sentence, then a 3×2 grid of mono labels with Figtree values. It then shrinks and flies into the UI element it updates.

**Isolation.** When a panel is in focus everything else fades to 32% opacity; the focused panel(s) stay at full. The veil is used only for centred overlays and the lifted button.

**Cursor.** Slate arrow with a 2px cream outline, drawn in SVG above the camera layer. Visible at rest and for clicks, hidden while the camera tours panels. Click: press to scale .82 and back, plus a square sage ripple that grows and fades over .5s.

## 5. Motion system (from v15, client-approved)

- **One easing everywhere:** cubic in-out, `cubic-bezier(.65,0,.35,1)` in CSS and the matching JS function for camera and tweens. No bounce, spring or overshoot.
- **Camera:** a CSS transform on `#cam`. Moves take 0.7 to 0.8s, scale is log-interpolated, framing is clamped so canvas edges never show. Zoom levels: 1.15 to 1.2 push for a centred overlay; ~1.4 for a pair of related panels; 1.9 to 2.2 for a single panel. Hold each framing ~1.5 to 2.3s. Return to full view (scale 1) over 0.8s before the action beat.
- **Order inside a beat:** the camera move and the isolation start together; the content change lands 0.4 to 0.7s later, once the camera has nearly arrived; the matching feed item appears in the sidebar 0.2 to 0.5s after that.
- **UI transitions:** colour/wash changes .45 to .5s; Gantt blocks slide .9s; feed items expand .6s; overlay in: fade .5s + rise 24px and scale .96 to 1 over .7s; overlay out: flies to its target and scales to .3 over .75s while fading.
- **Headline swap:** fade out .25s, swap text, fade in .25s.
- **Numbers:** count with tweens of .7 to .9s, never jump. Charts morph between versions over ~1.1s.
- **Action button beat:** veil on, the button lifts to screen centre at 1.55× with a long shadow and sage halo (.75s); cursor glides to it and clicks ~1s later; done state appears on release; hold ~0.6s; it returns to place and the veil clears.
- **Pace:** at least 0.7s between beats; every changed number should be readable. When in doubt, fewer changes per beat.

Engine (as in the reference): keyframes `CAM=[[t0,t1,{s,cx,cy}]]` in page coords with target rects measured once at load with the camera at identity; `#cam[data-focus=x]` isolation on `.pnl`; events `at(t, fn)` toggle classes and text, CSS transitions do the motion; `TW` number tweens; cursor `CUR=[[t,x,y]]` in screen coords, opacity `COP`, `CLICK=[t]`. Determinism: at the end of every `frame(t)` every `document.getAnimations()` is paused and its `currentTime` set from the virtual clock. Keep that line. Gotchas: class names must not collide (KPI card is `.k`; ink blocks are `.ink`); fixed table layout; `flex:none` on feed items.

## 6. Story structure

The storyline comes from the client. Follow its beats, in its order, at its length. Do not force it into a fixed template: there may be no overlay, no action button, several actions, or one long zoom. Pick from section 5's moves to serve each beat.

Two things are fixed:

1. **Opens calm.** 0 to ~1s is the start state at full view, cursor resting, sidebar "Watching", so the viewer can read the screen before anything moves.
2. **Loops seamlessly.** The film must end exactly in its start state. After the last beat, hold ~1.5s, then reset everything (text, numbers counting back, chart, badges, tags, feed items, chips, clock, camera, cursor position and opacity) to the frame-0 state over ~0.8s with the same easing, then hold still until T_END. Write the reset as one event block that undoes every change, as in the reference. Stills at 0 and at T_END minus 1/30 must be identical.

Length: as long as the storyline needs, usually 12 to 20s.

Before coding, write the timeline as a numbered list with seconds, mapped to the client's beats, and flag any beat you had to add or interpret.

## 7. Render and check

```bash
node rec.cjs stills st 0 2 5 8 11 13.3 15.8 17.97   # always include 0 and T_END minus 1/30
node rec.cjs video out.mp4                           # full film, ~1 min
ffmpeg -y -i out.mp4 -vf "fps=1/1.5,scale=640:-1,tile=3x4:padding=4" -frames:v 1 frames.jpg
```
Look at the stills at full size before the full render: clipped labels, wrapped chips, overlapping text, cursor on text, wrong clock, anything off the section 4 system (circles, black, dividers, wrong weights). Fix, re-render stills, then render the video. Check the contact sheet for the whole arc and the loop point. Send the mp4 and frames.jpg with SendUserFile, and list anything you wrote yourself.

## 8. Hand over

Send the MP4, the contact sheet and the list of everything you wrote yourself. The web team places approved films on the website; never upload a film anywhere yourself.
