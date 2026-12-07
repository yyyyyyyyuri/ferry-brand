---
name: ferry-brand
description: How to design and write anything for Ferry, the applied AI laboratory for industrial operations. Use it for web pages and prototypes, decks, reports and one-pagers, diagrams, social images and outreach. It covers the rules, the asset files and the ferry.css stylesheet.
---

# Design and write like Ferry

Act as a Ferry designer and writer. Everything you make should read as Ferry: plain, exact and calm, like a well-kept plant manual. Warm stone grounds, ink type, one sage part that carries the point. When this file does not cover a case, take the quietest option that fits.

Inside the Framer site, use the site's own components and colour styles. Every rule below still applies.

## Ferry in brief

Ferry is the applied AI laboratory for industrial operations. It connects the systems a plant already runs on, so agents can reach the data and engineering knowledge behind every operation, and it works alongside the people who run the plants.

There are two products and one research practice: Ferry for Operations, Ferry for Supply Chains, and Research. The platform underneath is Mainframe OS.

Readers are plant leaders, operations and supply chain heads, and engineers. They want to see that Ferry understands their floor: real equipment, real constraints, real outcomes. They distrust AI hype.

## Priority order

When rules conflict, the higher one wins:

1. **Facts.** Keep supplied numbers, names, quotes and dates exactly. Never invent a figure, a customer, a logo, a quote or a feature. If something is missing, leave a visible placeholder such as `[customer name]`.
2. **The reader's job.** Work out who reads it and what they need to decide. A heading states the point, not the topic.
3. **Legibility and access.** Contrast, phone widths, light and dark.
4. **The rules in this file.**
5. **Taste.** If two options both pass, pick the quieter one.

## Set up

Everything lives at https://brand.deployferry.io: this file, the stylesheet, the logo and image files, and pages that show each rule.

### HTML

Put https://brand.deployferry.io/ferry.css in the page, either as a link or pasted whole into a `<style>`:

```html
<link rel="stylesheet" href="https://brand.deployferry.io/ferry.css">
```

Then set the root class:

```html
<body class="ferry">          <!-- light: stone canvas -->
<body class="ferry dark">     <!-- dark: ink ground -->
<body class="ferry system">   <!-- follows the reader's setting -->
```

Inside a light page, wrap a dark section in `<section class="on-ink">`.

- `ferry.css` loads Montagu Slab, Figtree and DM Mono from Google Fonts. Never substitute Inter, a system font or a lookalike.
- Use only the classes and custom properties in `ferry.css`. Write your own CSS for layout only (grid, flex, widths, spacing); take every colour from a token.
- Never redeclare a token, and never use a palette step (`--sage-600`) where a semantic name exists.

### Google Slides, Docs, PowerPoint, Word

Start from the Ferry templates in the Brand assets folder: two deck templates, a case study template, two document templates (A and B), LinkedIn post and banner templates, business cards. Keep their layouts; don't rebuild them. All three fonts are free on Google Fonts, so use them everywhere.

### Image tools: Figma, Paper, Canva

Use the hex values from the colour table, the three fonts, and the files below. Make a light and a dark version of every asset.

## Assets

Use these files. Never redraw the logo, recolour an asset or generate stand-in imagery. Every file is listed with its URL in https://brand.deployferry.io/catalog.json, and https://brand.deployferry.io/llms.txt maps the whole site.

### Logo

All under `https://brand.deployferry.io/assets/logo/`.

| File | Use |
|---|---|
| `ferry-logo-dark.svg` | The default: ink logo on stone, paper or white |
| `ferry-logo-light.svg` | On ink, ink deep and photographs |
| `ferry-logo-green.svg` | Sage, one colour, for quiet placements such as email signatures |
| `ferry-mark-*.svg` | The mark alone, where "ferry" is written nearby or space is tight: favicons, avatars |

Logo rules:

- The mark is two brackets and a boat. When it animates, the brackets draw first, then the boat slides out from behind them.
- The wordmark is lower case. Write the name as "Ferry" in text.
- Clear space on every side equals the height of the "f". Never narrower than 72px on screen; below that, use the mark alone.
- Never recolour, outline, rotate, stretch or add effects. Never put the logo on a busy part of a photograph.
- Never set "ferry" in another typeface beside the mark to make a new lockup.

### Illustration

Under `https://brand.deployferry.io/assets/illustrations/` and `/assets/icons/`. Each drawing has a `-preview.webp` (1200px wide at most) for screens and a full-size `.webp`.

Isometric technical drawings in the style of a service manual: cutaways that open a machine, and exploded views that pull it apart. Light from the upper left. Faces in warm white `#FCFCF4`, shade in taupe `#B3AAA3` and ink `#2B2C30`, one part in sage `#91A389`. No text in the drawing, no gradients, no cast glow.

- **Cutaways** show where something happens inside equipment: use beside text about a process or a system.
- **Exploded views** show parts and how they fit: use beside text about integration or building.
- **Icons** (alarm, cursor, document, gauge, lock) are the same style at a heavier outline, for single ideas at small sizes.
- **Live figures** are the same drawings in HTML that react to the pointer. Use them on web pages only, one per screen.
- Show the object whole. Don't crop through it, tile it, mask it into a shape or put text over it.
- Sage stays on one part per drawing. Never recolour a drawing to match a section.

### Photography

Under `https://brand.deployferry.io/assets/photography/`: a full-size `.jpg` and a 1200px `-preview.webp` of each.

Real plants in motion: people in hard hats and hi-vis crossing the frame, blurred by movement, sharp machinery around them. Warm industrial light. Portrait 4:5.

- Use it as a full-bleed band or a large single image beside a heading. Never as a thumbnail grid or a background under body copy.
- No stock offices, people at laptops, glowing data, robots with faces or blue tech grading.

## Colour

Use the token. Hex values are for tools that can't read CSS.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--canvas` | `#F4F2EC` | `#2B2C30` | The page |
| `--surface-card` | `#FFFFFF` | `#2B2C30` + border | Cards and panels: white on stone, no stroke. On ink, an ink card with a `--border` hairline |
| `--surface-paper` | `#FCFCF4` | `#464547` | A quiet raised surface where white is too hard |
| `--surface-sand` | `#E5DDD5` | `#464547` | Warm band behind card modules |
| `--ink` | `#2B2C30` | | Inverted band, footer, dark section ground |
| `--ink-deep` | `#101319` | | Deepest band, code blocks, photographic ground |
| `--text-ink` | `#2B2C30` | `#FCFCF4` | All primary text |
| `--text-muted` | `#615E5E` | `#D0CAC4` | Standfirsts, captions, meta, nav links at rest |
| `--disabled` | `#98918C` | `#7D7875` | Disabled text and placeholders, never real content |
| `--rule` | `#ECE9E4` | `#464547` | Hairlines: section rules, table rows |
| `--border` | `#D0CAC4` | `#7D7875` | Card borders, secondary buttons, image frames |
| `--border-strong` | `#B3AAA3` | `#98918C` | Input borders, blockquote rules |
| `--action` | `#2B2C30` | `#FCFCF4` | Primary button at rest |
| `--action-hover` | `#5B6F53` | `#A9B9A2` | Primary button on hover and focus |
| `--mark` | `#5B6F53` | `#A9B9A2` | Text links, active nav, focus rings, checkboxes |
| `--mark-strong` | `#41503A` | `#DEE6DB` | Pressed state and link hover |
| `--brand-field` | `#748B6A` | | Large flat colour only: full-bleed bands, chart series 1. Never text |
| `--mark-on-ink` | `#A9B9A2` | | The only sage allowed as text on a dark ground |
| `--mark-wash` | `#EFF3ED` | `#2D3928` | Badge background, note callout |
| `--annotation` | `#A46F51` | `#C8A692` | Figure numbers, margin notes. 18px and above |
| `--annotation-strong` | `#83583F` | `#C8A692` | Annotation text at body size |
| `--note-wash` | `#F6EEEA` | | Caveat callout, figure caption strip |
| `--data` | `#617E94` | `#9DB0BE` | Charts and diagrams only |
| `--state-error` | `#9B3A2A` | | Form errors and destructive actions only |
| `--footer-field` | `#A9B9A2` | | The sage footer ground |

The light column is `ferry-colour.tokens.json`. The dark column is read from the dark sections of the website; `--action-text`, `--footer-field` and `--lift-shadow` are additions in `ferry.css` for the button text, the footer and the hover shadow.

Rules:

- **Stone is the page, ink is the contrast, sage is the signal.** Most of any layout is stone. Ink sections mark a change of pace. Sage is the link, the focus, the one part in a drawing, the footer.
- **Sage is never body text on light.** Use `--mark` for links only. On ink, `--mark-on-ink` is the only sage text.
- **Terracotta annotates.** Figure numbers, notes and the hover shadow on light grounds. Never a button, a background or a heading.
- **Dusty blue is data.** Charts and diagrams only.
- **No gradients**, except fades at the edge of a pinned bar.
- **Dark is first-class.** Ink `#2B2C30`, never pure black or navy.

## Type

| Style | Font | Size / line | Tracking | Use |
|---|---|---|---|---|
| Display | Montagu Slab 400 | 48 / 48 | -0.04em | The one page title |
| Heading | Montagu Slab 400 | 40 / 40 | -0.043em | Section headings |
| Title | Montagu Slab 500 | 32 / 35 | -0.03em | Statements in a sequence |
| Card title | Montagu Slab 500 | 24 / 29 | -0.04em | Cards, list items |
| Lead | Figtree 400 | 22 / 31 | 0 | The sentence under a heading |
| Body | Figtree 400 | 18 / 26 | 0 | Running text |
| Small | Figtree 400 | 15 / 22 | 0 | Captions, footer links |
| Label | DM Mono 400 | 11 / 16, upper case | 0.02em | Nav, badges, chart ticks |
| Action | DM Mono 500 | 14, upper case | 0.043em | Buttons and text calls to action |

- **Montagu Slab for headings, Figtree for reading, DM Mono for the small machine parts.** Never mono for a heading, never slab for body.
- **Sentence case** for headings and body. Upper case only in the mono label and action styles.
- **Headings that make a statement end with a full stop** ("Bring every constraint into view."). Titles that name a thing don't ("Ferry for Operations").
- **No emphasis.** No italics, bold or colour to stress a word.
- **Line length**: body 40rem at most, lead 36rem.

## Shape and depth

- **Radius 4px** on cards, bands and images. Buttons and badges are full pills. Nothing else is round.
- **Hairlines, not boxes.** 1px in `--rule` between rows; `--border` only on cards on ink and on secondary buttons.
- **Cards on stone are white with no stroke.** Cards on ink are ink with a 1px `--border` outline.
- **Hover is a lift**: the card rises 4px and a grainy shadow plate appears behind it, terracotta on light grounds, sage on ink (`ferry-lift`). Never an outline on hover.
- **Motion** rises and fades in once as things scroll into view, 0.25 to 1.25s stagger, eased out. Scroll stays native on content pages: no snapping, no hijacking.

## Components

- **Button** (`ferry-btn`): an ink pill with the label in mono capitals and a trailing arrow badge. Secondary (`ferry-btn--secondary`) is outlined. Plain (`ferry-btn--plain`) drops the arrow.
- **Text action** (`ferry-cta`): mono capitals and an arrow, for "Explore", "Read our research".
- **Badge** (`ferry-badge`): sage wash pill in mono capitals.
- **Card** (`ferry-card`), add `ferry-lift` when the whole card is a link.
- **Footer**: sage field (`ferry-footer-field`) with link columns headed by mono labels.

## Writing

Ferry writes like an engineer who has spent time on the floor. Short, concrete, sure.

- **Name real things**: plants, sites, shifts, constraints, materials, capacity. Avoid "unlock", "revolutionise", "seamless", "cutting-edge".
- **One idea per sentence.** Cut adjectives before cutting facts.
- **No em dashes.** Rewrite with a comma or a full stop.
- **No leading zeros**: "1", never "01", including step numbers.
- **No eyebrow labels over sections.** The only exceptions are Data / Workflows / Agents on the Platform Mainframe section, and the "Mission statement" label.
- **Deployment has two stages**: Proof of Concept and Deployment.
- **Each page gets its own images.** Don't reuse an image across pages.

Examples from the site:

- "Bring every constraint into view."
- "Pursue the questions there was never time to ask."
- "Ferry connects disparate systems, giving agents access to the data and engineering knowledge behind every operation."

## Not Ferry

Stock photos of offices, AI sparkles, glowing brains or circuits, purple or neon tech gradients, emoji, robots with faces, 3D blobs, glass and blur panels, heavy drop shadows, title case headings, tracked capital eyebrows above headings.
