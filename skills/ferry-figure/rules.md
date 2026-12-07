# The ten rules

Rules 01 to 03, 07 and 08 are Hairline's, from the study behind the package (lucasmarkes.com/lab/hairline), and say how a figure moves. Rules 04, 05, 06, 09 and 10 are Ferry's, from the brand's illustration prompts, and say how it looks. Each has what it says, how to keep it with the kernel, and what gets a figure rejected.

## 01 · hit: hit areas don't move

Test the pointer against the rest pose, or the target pose, never the pose on screen. Otherwise the geometry lifts out from under the pointer, the hover drops, the geometry falls back, and the hover returns: a flicker loop.

- **Keep it:** `unproj(C, sx, sy, 0)` puts the pointer on the ground plane, which never moves; pick by world coordinates (Terrain). For items, test static bands along their resting edges (Riffle). When a choice depends on a moving value, read the spring's target (`.t`), not its position (`.x`).
- **Keep it, when parts stand at different heights or rise when chosen:** one fixed plane is not enough. The pointer over a raised top lands on that plane behind the part, and between parts at different heights it finds no part at all. Test each part's rest pose instead, as Riffle's bands do. For a single row, take the part whose rest centre, `P(…)[0]`, is nearest the pointer's screen x. For stepped parts, `unproj` onto each part's own rest top, `z` its height, and take the part that puts the pointer nearest its middle.
- **Rejected when:** the pointer held still on a moving edge makes the figure oscillate; picking reads a spring's current value; one fixed plane picks the part behind a raised one, or reads `rest` in the gap between parts at different heights; the figure measures the DOM (`getBoundingClientRect`, `elementFromPoint`, `:hover`) or adds its own pointer listeners.

## 02 · order: stagger by distance

`delay = |i − a| × step`. The motion spreads out from the pointer instead of running down a list.

- **Keep it:** `tset(tween, target, now, Math.abs(i - a) * step)`, with a step of 30–60ms so it reads as one gesture.
- **Rejected when:** items move in index order whatever was touched; all move at once when the concept is a spread; a step so long the last item starts after the first has landed and the gesture reads as a queue.

## 03 · reach: clamp the reach

The answer has a far end, and the figure is still composed there.

- **Keep it:** a falloff that reaches a floor (Terrain's is 1 → .31 at 42% of the radius → .09 beyond); `clamp` every lift, gap and lean; fit the camera to the most extreme pose (`fit` with the lifted points), so nothing leaves the 400 × 320 frame at intensity 1.
- **Rejected when:** at the slider's far end the figure comes apart, overlaps itself or leaves the frame; an unclamped value follows the pointer without limit.

## 04 · accent: three tones, one sage part, and it stays put

The palette is strict, five hex codes and no others: warm white `#FCFCF4` for every lit surface; dark charcoal `#2B2C30` for every outline and every side plane and under-plane; taupe `#B3AAA3`, sparingly, for an in-between depth plane or an inner structure; muted sage `#91A389` as the accent; off-white beige `#ECE9E4` for the ground and nothing else. All flat, no gradient. The kernel's classes are those colours, so a figure that sets none of its own cannot leave the palette.

Sage is minimal and strategic: it goes on the single key part, the focal point, where the object's real work happens: the needle of a gauge, the shackle of a lock, the tab of a file. It is chosen when the figure is drawn and never moves to another part. The pointer is answered with motion, not with colour.

- **Keep it:** name the sage part in the concept, before building. Give it `acc` at mount: `solid(g, "acc")`, `skin(g, extruded, "acc")`, or `class: "acc"` on a flat piece; its face turned from the light is `acc shade`, which the kernel sets for you: charcoal in a thin figure, like every other side plane. Keep the sage part small against the whole: a node, not a third of the drawing. Everything else takes its tone from where it faces (rule 09). A figure may also carry no sage at all, when it is one of a set and another figure in the set carries it: say so at hand-over.
- **Rejected when:** two parts are sage; the sage part is the biggest thing in a thin figure; taupe covers more than a plane or two; sage marks what the pointer chose, or moves, or is switched on and off; sage is decoration on a part that does nothing; the figure sets any colour, fill, opacity, gradient, filter, glow or stroke width of its own; a tone is used against the light (a lit face in taupe because it looked better).

## 05 · rest: rest is designed, never flat

Leaving returns the figure to a composition: a dune, a lean, a slight explode. The still frame is the thumbnail, so it has to hold up alone.

- **Keep it:** give every part a rest value that is not zero and not uniform (Terrain's dune is two Gaussians; Riffle's cards lean back 12°; Lock's shackle sits a little proud). The sage part is where the eye starts, so compose rest around it.
- **Keep it, when emptiness is the concept:** an empty state shows an object holding nothing. That is right when the object itself is composed, uneven and whole, and the sage part says where to look. The tray is empty; the drawing is not.
- **Rejected when:** at rest the figure is a flat grid, a tray left empty because nothing was drawn in it, a perfectly regular row; at rest nothing says what the figure is about; rest and "nothing rendered yet" look alike.

## 06 · honesty: one light, opaque faces, painted back to front

The light is at the upper left and never moves. Every face is opaque and follows it; a nearer shape covers a farther one; a shadow falls to the right of what throws it.

- **Keep it:** append back to front (Terrain walks its grid diagonal by diagonal from the far corner). Let `block` and `extrude` choose lit or shade; for a face you build yourself, ask `lit(sample)` or reason from the light: tops and walls facing +y are lit, walls facing +x and undersides are in shade. A thin figure throws one shadow, its base's, with `cast` or `drop`, of class `shadow`, appended first; parts that lift may move it. A thick figure throws none. When depth order changes, move the group (`a.after(b)`), do not redraw.
- **Rejected when:** a far edge shows through a near solid; paint order is the order the code happened to make things in; two faces with the same facing have different tones; a shadow falls toward the light, or lies over a part instead of under it; a line is drawn on the ground with no face behind it; a reflection, a glow or a blurred shadow appears anywhere.

## 07 · cost: loops sleep offscreen

Only ambient motion runs without input, and only while visible.

- **Keep it:** all motion happens inside `register(stage, tick)`. Return `true` from `tick` only while something is still moving; call `wake()` after input. The loop stops when every figure has settled, sleeps offscreen, and lands springs and tweens at once under reduced motion.
- **Rejected when:** the figure has a timer, a `requestAnimationFrame` or a CSS animation of its own; `tick` always returns `true` in a figure that is not ambient; a path is rewritten on frames where its value did not change (keep the last drawn value and skip).

## 08 · clock: two clocks

A discrete change (which item) gets a long ease-out: 700ms on `(.32, .72, 0, 1)`. A continuous input (where the pointer is) gets a spring, `k 100 · c 18 · m 1`, because its target moves every frame and a timed ease would always be chasing it.

- **Keep it:** `tween` / `tset` / `tval` for which; `spring` / `stepS` for where. Use the defaults unless the figure has a reason you can state.
- **Rejected when:** a tween follows the pointer's position; a spring animates a choice between items; durations or spring constants are invented; anything is linear.

## 09 · faces: build it from faces, at one of two weights

A solid is a lit top, a lit wall and a wall in shade, each a flat fill inside an ink outline. Corners are built, not rounded: an edge is drawn wherever two faces meet at a real corner, and nowhere on a surface that only curves. The weight follows the size of the idea.

- **Thick** is the icon. One object of two or three parts, drawn with a heavy outline, to be read at 48px. Shade is taupe and ink is kept for recesses (`deep`). No detail lines, no rulings, no dots, no shadow. Choose it when the idea is a single familiar thing: a lock, a bell, a flag, a cursor.
- **Thin** is the illustration, and the brand's main style: an analytical, structural diagram of the object, precise and clean-lined. An object with parts, or several objects, drawn with a crisp fine outline. Shade is charcoal, so every side plane and under-plane is a stark, hard-edged dark shape that works as the drawing's shadow and gives it its depth: this contrast is the defining feature, so a thin figure needs enough side planes in sight to carry it; taupe (`mid`) is used sparingly for an inner or in-between plane; fine lines (`nf lo`) may rule a face; the base throws one ink shadow. Choose it when the idea needs parts to be told apart: a tray of cards, a field, a stack, a gauge with its ticks.
- **Keep it:** say the weight in the concept and in `hairline({ weight })`. Build boxes and cylinders with `block(P, C, ring, z0, z1)` into `solid(parent)` with `put`; use `rrect` with a radius of 0 to 1 for a built corner, and a larger one only for a part that is round in life. Build anything with a profile (an arch, an arrow, a hook, a letter-like mark) as a flat outline given depth: `extrude(P, C, points, offset)` into a group with `skin`. A recess on a face is a flat shape of class `deep` on that face.
- **Rejected when:** a thick figure has rulings, dots, a shadow or more than about three parts; a thin figure has no side plane in ink; a box has soft, pillowed corners; a curved wall is cut into facets by lines; a part is a plain block with none of the features that make it what it is; a solid shows a face the light rule would not give it.

## 10 · quiet: no words inside the figure

Geometry carries identity: a punch on a card's tab, a dot code on a crate's lid, a slot instead of a label. Names go to the corner read-out, outside the drawing. Anything decorative has to be something the object would really have.

- **Keep it:** `read.textContent = …` names what is under the pointer, in a few characters (`cell 4·2`, `08`), and says `rest` when nothing is. Number things with dots.
- **Keep it, for a figure made from a mark:** logos stay out when they label something else. The one exception is a figure made from a mark, where the mark is the object: built as a solid, answering the pointer. A glyph that belongs to the mark is a relief on one face. Nothing else in that figure is a letter, and the mark's name still goes to the read-out's side, never into the drawing.
- **Keep it, when a glyph is the subject:** a glyph may be the object when it is built as a solid and is the figure's whole subject, as the package's Query is: a question mark made of a bent bar over a loose ball, answering the pointer. It is a thing in the scene, not a label on one, and nothing else in that figure is a letter.
- **Rejected when:** the svg holds text, letters or digits drawn as paths, icons, arrows or logos, other than the mark, and a glyph that belongs to it, in a figure made from a mark, or a glyph built as a solid that is the figure's whole subject; the figure cannot be understood without its read-out; the read-out is a sentence.

## The frame

Not a rule of the study, but every figure shares it.

- The viewBox is 400 × 320. Centre the figure near (200, 166) with `fit`.
- The camera is `Cam(45, 0.5, S)`: the 2:1 view. Change `S` to fit; leave the angle alone unless the camera is the concept.
- The silhouette must read at 240px wide, and a thick figure at 48px. Past a hundred or so solids, or with parts under ten viewBox units, it will not.
- The stroke scales with the figure: 1 viewBox unit thin, 4.2 thick. Leave room for it at the frame's edge, and for the shadow on the right.
- `mount` keeps no state outside itself, and `destroy` leaves the svg empty and nothing running: collect tear-down in `disposer()` and return `bag.dispose`.
- At most 200 lines. A longer figure is usually two ideas.
- The tour is three to six viewBox points, or `null` to leave. Pick stops on different parts, in the order a hand would reach them, and end with `null` so the lap returns to rest.
