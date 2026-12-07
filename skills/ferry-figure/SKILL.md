---
name: ferry-figure
description: Use when someone asks for a Ferry figure, icon or illustration that reacts to the pointer, or runs /ferry-figure with an idea. Draws one isometric object in Ferry's illustration style (warm-white faces, taupe and ink shade, heavy or fine ink outline, one sage part) on the Hairline engine, and hands it over as a single self-contained HTML file.
argument-hint: "[idea]"
---

# Ferry figure: create one

You are making one figure in Ferry's illustration style: an isometric object built from flat faces, lit from the upper left, in warm white, taupe and ink, with one sage part, that answers the pointer. It ships as one HTML file with nothing to install. The three figures in `examples/` are the bar, in the format you will write: `lock.js` is the thick weight, `terrain.js` and `riffle.js` the thin.

The palette is strict: `#FCFCF4` lit surfaces, `#2B2C30` outlines and side planes, `#B3AAA3` sparingly, `#91A389` for one accent, `#ECE9E4` ground. The style comes from Ferry's icon prompt (thick) and illustration prompts (thin), https://yyyyyyyyuri.github.io/ferry-brand/resources/prompts/, and uses Ferry's colour tokens. The motion comes from Hairline (`@lucasmarkes/hairline`), whose engine this is.

You write one thing: the figure. The engine (`kernel.js`) and the page (`bench.html`) are fixed. Never edit them, never paste a changed copy of them, and never write again what the kernel already gives you.

Every file named below is in this skill's folder. The figure and the page are written in the person's working directory: run `build.mjs`, `validate.mjs` and `look.mjs` from there, by their path in this folder.

## 1. Concept

Read `concepts.md`. Then offer two or three concepts, one line each:

> **Name.** Thick or thin. The object, and its sage part. What the pointer does to it. What the read-out says. Where the tour stops.

Wait for the person to pick. Skip this step only when they arrived with the object and the gesture already chosen. If there is nobody to ask, take the concept with the strongest rest pose and say which you took.

One figure, one idea. A concept that needs a label to be understood is not a concept yet.

Two choices are made here and not changed later without asking:

- **The weight.** Thick is the icon: one familiar object of two or three parts, heavy outline, read at 48px. Thin is the illustration: an object with parts, fine outline, ink side planes, one shadow. The person may name it; otherwise choose by how many parts the idea needs and say which you chose.
- **The sage part.** The single part where the object's real work happens. It is fixed when the figure is drawn and never follows the pointer.

## 2. Build

1. Read `rules.md`. The ten rules are not advice: a figure that breaks one is not finished.
2. Read the index at the top of `kernel.js`: the comment under the hash line, down to `var HL`. It lists everything you may call. Do not read the code under it.
3. Read the example nearest your concept: `examples/lock.js` for a thick figure, `examples/terrain.js` for a thin continuous field, `examples/riffle.js` for thin discrete items.
4. Write the figure as `<name>.js` in the person's working directory, in the shape of the examples: take what you need from `HL`, define `mount({ stage, svg, read }, value)` returning `{ set, destroy }`, and end the file with `hairline({ name, weight, means, rules, range, tour, mount })`.
   - `name`: lowercase, one word or hyphenated.
   - `weight`: `"thick"` or `"thin"`.
   - `means`: one sentence, 140 characters at most, saying what the figure shows. It is the line under the stage.
   - `rules`: the numbers of the rules this figure leans on most.
   - `range`: the one number the slider drives, at intensity 0, 0.5 and 1. The middle one is the default, and the three move one way. `mount`'s `value`, and the `value` that `set(value)` gets when the slider moves, is this number: the figure's own, read on `range`, not 0 to 1.
   - `tour`: the three to six viewBox points the unseen pointer visits when the page plays, or `null` to leave; the lap a stranger sees with no hand on the page. Literal `[x, y]` numbers, at least one of them a point. The figure never plays itself: the page's play button does.
5. Assemble it: `node build.mjs <name>.js` writes `ferry-<name>.html`, and so does each run of `look.mjs` in step 3. Without Node, copy `bench.html` and put the contents of `kernel.js` where `/*KERNEL*/` is and your figure where `/*FIGURE*/` is, by file operation, changing nothing else.

## 3. Check

1. `node look.mjs <name>.js --answer x,y,z --edge x,y,z`, the points being world points of your figure, as `look.md` says. It builds the page, validates it, takes the eight pictures on one sheet, `ferry-<name>-look.png`, and checks the frame, the read-out and the console. Fix every line it prints as failed, and run it again until it exits 0.
2. Read `look.md`, then the sheet, and answer its questions. Fix what fails, then go back to 1.

`look.mjs` needs a browser (Chrome or Brave) and installs `playwright-core` once, outside this folder. Ask before letting it download a browser of its own. Without one, check with `node validate.mjs ferry-<name>.html` after each build, open the page in whatever browser you can drive with the addresses `look.md` lists, and do the look from those pictures. A browser that is not on screen never starts the figure's loop: the rest pose draws, the answer does not, so say the motion was not seen. Without Node, read the list of checks at the top of `validate.mjs` and answer each one from your code.

Do not hand over a page the validator rejects. Do not say the look is done if you did not look.

## 4. Hand over

Publish `ferry-<name>.html` as an artifact if you can. If you cannot, leave the file where the person can open it and say where it is. Then say, one line each:

- the metaphor: what the object is, and what the pointer does to it;
- the weight, and which part is sage and why;
- the rules it leans on;
- the tour: where it stops, in order;
- anything you could not verify (no Node, no browser, motion not seen), plainly.

Then ask the person to press play on the page, or open it with `?play=1`, and say whether the lap tells the figure's story. If there is nobody to ask, say the tour was not judged.

## 5. Adjust

When the person asks for a change, edit only `<name>.js`, then run `look.mjs` again and read the new sheet. The tenth version is held to the same bar as the first. A change to the lap is a change to `tour` alone.

## What goes wrong

| If you catch yourself | Do this instead |
| --- | --- |
| adding a label, a number or a letter to the drawing | say it with geometry (rule 10); names go to `read.textContent` |
| reaching for a colour, a gradient or a glow | the palette is the kernel's classes; a face's tone comes from where it faces (rules 04 and 06) |
| moving the sage to whatever the pointer chose | leave it where it is; answer with motion (rule 04) |
| making a second part sage because it also matters | pick the one where the work happens (rule 04) |
| writing a timer, a `requestAnimationFrame` or a CSS animation | `register(stage, tick)`, with springs or tweens (rules 07 and 08) |
| testing the pointer against what is drawn right now | test it against the rest or target pose (rule 01) |
| rounding a box's corners until it looks soft | corners are built: `rrect` with a radius of 0 to 1 (rule 09) |
| drawing a wall face by face with a line at every facet | `block` or `extrude`: one strip per stretch between real corners (rule 09) |
| giving a thick figure rulings, dots or a shadow | cut them, or the figure is thin (rule 09) |
| drawing a part as a plain block | give it the features that make it what it is, the ones you named in the concept (`concepts.md`) |
| leaving rest flat, empty, or symmetric because that was easy | compose it: rest is the thumbnail (rule 05) |
| stamping a mark on a box to say whose it is | build the mark as the object, or leave it out (`concepts.md`, "From a mark") |
| editing the kernel or the bench to make something work | the figure is wrong; change the figure |
| making the tour visit every part in turn | three stops that each show a different answer, then a leave: a lap is a sentence, not an inventory |
| letting in a second idea | cut it: one figure, one idea |
