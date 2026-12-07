---
name: ferry-brand
description: How to design and write anything for Ferry, the applied AI laboratory for industrial operations. Use it for web pages and prototypes, product screens, decks, reports, social images and outreach. It covers the rules, the asset files, the ferry.css and ferry.js kit and every component.
---

# Design and write like Ferry

Act as a Ferry designer and writer. Everything you make should read as Ferry: plain, exact and calm, like a well-kept plant manual. Warm stone grounds, ink type, one sage part that carries the point. When this file does not cover a case, take the quietest option that fits.

The guide itself is at https://yyyyyyyyuri.github.io/ferry-brand. Each rule below has a page there with live examples.

## Ferry in brief

Ferry is the applied AI laboratory for industrial operations. It connects the systems a plant already runs on, so agents can reach the data and engineering knowledge behind every operation, and it works alongside the people who run the plants.

There are two products and one research practice: Ferry for Operations, Ferry for Supply Chains, and Research. The platform underneath is Mainframe OS.

Readers are plant leaders, operations and supply chain heads, and engineers. They want to see that Ferry understands their floor: real equipment, real constraints, real outcomes. They distrust AI hype.

## Priority order

When rules conflict, the higher one wins:

1. **Facts.** Keep supplied numbers, names, quotes and dates exactly. Never invent a figure, a customer, a logo, a quote or a feature. If something is missing, leave a visible placeholder such as `[customer name]`.
2. **The reader's job.** Work out who reads it and what they need to decide. A heading states the point, not the topic.
3. **Legibility and access.** Contrast, phone widths, light and dark, keyboard and screen readers.
4. **The rules in this file.**
5. **Taste.** If two options both pass, pick the quieter one.

## Set up

### HTML

```html
<link rel="stylesheet" href="https://yyyyyyyyuri.github.io/ferry-brand/ferry.css">
<script src="https://yyyyyyyyuri.github.io/ferry-brand/ferry.js" defer></script>
```

Then set the root class:

```html
<body class="ferry">          <!-- light: stone canvas -->
<body class="ferry dark">     <!-- dark: ink ground -->
<body class="ferry system">   <!-- follows the reader's setting -->
```

Grounds for sections inside a page: `on-ink` (dark band), `on-light` (white), `on-stone`, `on-sage` (the brand field). Every component reads its colours from the ground it sits on, so the same markup works on all of them.

- `ferry.css` loads Montagu Slab, Figtree and DM Mono from Google Fonts. Never substitute Inter, a system font or a lookalike.
- Use only the classes and custom properties in `ferry.css`. Write your own CSS for layout only (grid, flex, widths, spacing); take every colour from a token.
- `ferry.js` is optional. It adds scroll motion, the lift shadow, overlays (dialog, sheet, popover, menu, tooltip, command), tabs, the date picker, combobox, OTP, slider, sortable tables, toasts and charts. Without it everything still reads; overlays just don't open.

### Google Slides, PowerPoint, Word

Start from the templates at https://yyyyyyyyuri.github.io/ferry-brand/resources/templates/: two decks, a case study, a LinkedIn post and a LinkedIn banner. Keep their layouts; don't rebuild them. All three fonts are free on Google Fonts.

### Image tools: Figma, Paper, Canva

Use the hex values from the colour table, the three fonts, and the files below. Make a light and a dark version of every asset.

## Assets

Never redraw the logo, recolour an asset or generate stand-in imagery. Every file is in https://yyyyyyyyuri.github.io/ferry-brand/catalog.json with its URL, size and format; https://yyyyyyyyuri.github.io/ferry-brand/llms.txt maps the site.

| What | Where |
|---|---|
| Logo and mark, SVG and PNG | `https://yyyyyyyyuri.github.io/ferry-brand/assets/logo/` (ferry-logo-dark, -light, -green; ferry-mark-*) |
| Favicons | `https://yyyyyyyyuri.github.io/ferry-brand/assets/favicon/` |
| Illustrations | `https://yyyyyyyyuri.github.io/ferry-brand/assets/illustrations/` cutaway-01..11, cutaway-11-a/b/c, exploded-01..04, object-sensor, object-gear-motor, object-control-cabinet, object-field-backpack (full .webp and -preview.webp) |
| Icons | `https://yyyyyyyyuri.github.io/ferry-brand/assets/icons/` alarm, cursor, document, gauge, lock, binder, server-stack, hard-hat, layered-frame, bar-blocks, monitor-trend, magnifier, governor |
| Photography | `https://yyyyyyyyuri.github.io/ferry-brand/assets/photography/` in-motion-01..04 and 23 more from the website and careers site (full .jpg and -preview.webp). The list with tags is in `https://yyyyyyyyuri.github.io/ferry-brand/catalog.json` |
| Live figures (HTML) | `https://yyyyyyyyuri.github.io/ferry-brand/figures/` rack, cabinet, shredder, survey, multitool |
| Brand films | `https://yyyyyyyyuri.github.io/ferry-brand/media/motion/` conference loop, hero loop, 404 loop (the prompt for a new brand film is on resources/motion/#make) |
| Product films | `https://yyyyyyyyuri.github.io/ferry-brand/media/films/` with posters in `https://yyyyyyyyuri.github.io/ferry-brand/media/posters/` |
| Product stills | `https://yyyyyyyyuri.github.io/ferry-brand/assets/product/` |
| Templates | `https://yyyyyyyyuri.github.io/ferry-brand/downloads/templates/` |
| Fonts and colour files | `https://yyyyyyyyuri.github.io/ferry-brand/downloads/fonts/`, `https://yyyyyyyyuri.github.io/ferry-brand/downloads/colour/` |

### Logo

- `ferry-logo-dark` is the default, on stone, paper or white. `ferry-logo-light` on ink and photographs. `ferry-logo-green` for one-colour quiet placements.
- The mark alone where "Ferry" is written nearby or space is tight: favicons, avatars.
- Clear space on every side equals the height of the "f". Never narrower than 72px on screen; below that, use the mark.
- Never recolour, outline, rotate, stretch or add effects. Never set "ferry" in another typeface beside the mark.
- Write the name as "Ferry" in text.

### Illustration

Isometric technical drawings in the style of a service manual. Light from the upper left. Faces warm white `#FCFCF4`, shade taupe `#B3AAA3` and ink `#2B2C30`, one part in sage `#91A389`. No text in the drawing, no gradients, no glow.

- **Cutaways** show where something happens inside equipment: beside text about a process or a system.
- **Exploded views** show parts and how they fit: beside text about integration or building.
- **Icons** are the same style at a heavier outline, for single ideas at small sizes.
- Show the object whole. Don't crop through it, tile it, mask it or put text over it. Sage stays on one part.

### Photography

Real plants in motion: people in hard hats and hi-vis crossing the frame, blurred by movement, sharp machinery around them. Portrait 4:5. Full-bleed band or one large image beside a heading. Grade: practical light, terracotta shadows (#B78A71 to #5C3F2E), slate highlights (#9DB0BE to #374753), desaturated, film grain, no green casts. No stock offices, glowing data or cold tech blue.

Generate new photographs and drawings with the prompts at https://yyyyyyyyuri.github.io/ferry-brand/resources/prompts/. Every existing image, tagged, with where it is used: https://yyyyyyyyuri.github.io/ferry-brand/resources/library/ and https://yyyyyyyyuri.github.io/ferry-brand/catalog.json.

## Colour

Use the token. Hex values are for tools that can't read CSS.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--canvas` | `#F4F2EC` | `#2B2C30` | The page |
| `--surface-card` | `#FFFFFF` | `#2B2C30` + border | Cards and panels |
| `--surface-paper` | `#FCFCF4` | `#333438` | A quiet raised surface |
| `--surface-stone` | `#ECE9E4` | `#464547` | Bands behind card modules |
| `--ink` / `--ink-deep` | `#2B2C30` / `#101319` | | Dark bands, code |
| `--text-ink` | `#2B2C30` | `#FCFCF4` | All primary text |
| `--text-muted` | `#615E5E` | `#D0CAC4` | Standfirsts, captions, meta |
| `--rule` | `#ECE9E4` | `#464547` | Hairlines |
| `--border` | `#D0CAC4` | `#7D7875` | Card borders on ink, image frames |
| `--border-strong` | `#B3AAA3` | `#98918C` | Input borders |
| `--mark` | `#5B6F53` | `#A9B9A2` | Links, focus rings, checked controls |
| `--mark-wash` | `#EFF3ED` | `#2D3928` | Badge and note backgrounds |
| `--brand-field` | `#748B6A` | | Large flat colour, chart series 1. Never text |
| `--footer-field` | `#A9B9A2` | | The sage footer and the sage ground |
| `--annotation` | `#A46F51` | `#C8A692` | Figure numbers, tertiary buttons, the lift shadow |
| `--data` | `#617E94` | `#9DB0BE` | Charts and diagrams only |
| `--state-error` | `#9B3A2A` | `#D47A66` | Errors and destructive actions only |
| `--chart-1..6` | sage, blue, terracotta, taupe, pale sage, pale blue | | Chart series in this order |

- **Stone is the page, ink is the contrast, sage is the signal.** Most of any layout is stone.
- **Sage is never body text on light.** On ink, `--mark-on-ink` is the only sage text.
- **Terracotta annotates.** Never a background or a heading.
- **No gradients**, except fades at the edge of a scroll area.
- **Dark is first-class.** Ink `#2B2C30`, never pure black or navy.

## Type

| Class | Font | Size / line (phone) | Use |
|---|---|---|---|
| `ferry-display` | Montagu Slab 400 | 64 / 1 (36) | The one hero line |
| `ferry-h1` | Montagu Slab 400 | 48 / 1 (36) | Page titles |
| `ferry-h2` | Montagu Slab 400 | 42 / 1.1 (30) | Section headings |
| `ferry-h3` | Montagu Slab 400 | 32 / 1.15 (24) | Statements, sub-sections |
| `ferry-h4` | Montagu Slab 600 | 24 (18) | Card titles |
| `ferry-h5` | Montagu Slab 600 | 18 | Small titles |
| `ferry-lead` | Figtree 400 | 22 / 1.4 (16) | The sentence under a heading |
| `ferry-standfirst` | Figtree 400 | 18 | Intro paragraphs |
| `ferry-body` | Figtree 400 | 16 / 1.5 | Running text |
| `ferry-article` | Figtree 400 | 16 / 1.7 | Long reads |
| `ferry-small` | Figtree 400 | 14 | Captions, footer links |
| `ferry-caption` | Figtree 500 | 13 | Figure captions |
| `ferry-label` | DM Mono 500 | 14 / 13, upper case | Buttons, nav, badges |
| `ferry-label-sm` | DM Mono 500 | 12 / 16, upper case | Ticks, meta |

- **Montagu Slab for headings, Figtree for reading, DM Mono for the small machine parts.** Never mono for a heading, never slab for body.
- **Sentence case.** Upper case only in the mono styles.
- **Statements end with a full stop** ("Bring every constraint into view."). Names don't ("Ferry for Operations").
- **No emphasis.** No italics, bold or colour to stress a word.

## Layout

| Width | Section padding | Side gutter |
|---|---|---|
| 1200px and up | 120px | 72px |
| 810 to 1199px | 96px | 48px |
| Under 810px | 72px | 20px |

- **Radius 4px** on everything: buttons, cards, fields, images. Only avatars, status dots and the switch are round.
- **Hairlines, not boxes.** 1px `--rule` between rows.
- **Cards on stone are white with no stroke.** Cards on ink are ink with a 1px `--border`.

## Motion

- Add `data-motion` to an element: `rise` (24px up and fade), `fade`, `mask` (a line rises out of a mask), `scale` (an image settles from 1.04), `draw` (an SVG rule draws itself), `stagger` (headings, word by word), `lines`. Add `data-delay="0.2"` to offset.
- Ease `cubic-bezier(.22, 1, .36, 1)`, 0.9s, children 0.1s apart. Things play once as they enter the view. Never on scroll back up, never looping, never on body copy longer than a paragraph.
- **Hover is a lift** (`ferry-lift`): the card rises 4px and a grainy shadow plate appears behind it, terracotta on light grounds, sage on ink. Never an outline on hover.
- Scroll stays native: no snapping, no hijacking. `prefers-reduced-motion` turns all of it off.
- Films loop silently, start when in view, and have a poster.

## Components

Every component has a page with a live demo, its code, states and best practices, and a markdown file for agents. Use these classes before writing anything new.

**Foundations.** [State rules](https://yyyyyyyyuri.github.io/ferry-brand/components/state-rules.md)

**Actions.** [Button](https://yyyyyyyyuri.github.io/ferry-brand/components/button.md), [Button group](https://yyyyyyyyuri.github.io/ferry-brand/components/button-group.md), [Toggle](https://yyyyyyyyuri.github.io/ferry-brand/components/toggle.md), [Text link](https://yyyyyyyyuri.github.io/ferry-brand/components/text-link.md), [Chip](https://yyyyyyyyuri.github.io/ferry-brand/components/chip.md)

**Forms.** [Input and field](https://yyyyyyyyuri.github.io/ferry-brand/components/field.md), [Textarea](https://yyyyyyyyuri.github.io/ferry-brand/components/textarea.md), [Select](https://yyyyyyyyuri.github.io/ferry-brand/components/select.md), [Checkbox](https://yyyyyyyyuri.github.io/ferry-brand/components/checkbox.md), [Radio](https://yyyyyyyyuri.github.io/ferry-brand/components/radio.md), [Switch](https://yyyyyyyyuri.github.io/ferry-brand/components/switch.md), [Choice cards](https://yyyyyyyyuri.github.io/ferry-brand/components/choice-cards.md), [Slider](https://yyyyyyyyuri.github.io/ferry-brand/components/slider.md), [Input OTP](https://yyyyyyyyuri.github.io/ferry-brand/components/input-otp.md), [Combobox](https://yyyyyyyyuri.github.io/ferry-brand/components/combobox.md), [Calendar](https://yyyyyyyyuri.github.io/ferry-brand/components/calendar.md), [Date picker](https://yyyyyyyyuri.github.io/ferry-brand/components/date-picker.md)

**Feedback.** [Alert](https://yyyyyyyyuri.github.io/ferry-brand/components/alert.md), [Toast](https://yyyyyyyyuri.github.io/ferry-brand/components/toast.md), [Progress](https://yyyyyyyyuri.github.io/ferry-brand/components/progress.md), [Spinner](https://yyyyyyyyuri.github.io/ferry-brand/components/spinner.md), [Skeleton](https://yyyyyyyyuri.github.io/ferry-brand/components/skeleton.md), [Empty state](https://yyyyyyyyuri.github.io/ferry-brand/components/empty-state.md), [Flag](https://yyyyyyyyuri.github.io/ferry-brand/components/flag.md)

**Overlays.** [Dialog](https://yyyyyyyyuri.github.io/ferry-brand/components/dialog.md), [Sheet](https://yyyyyyyyuri.github.io/ferry-brand/components/sheet.md), [Popover](https://yyyyyyyyuri.github.io/ferry-brand/components/popover.md), [Tooltip](https://yyyyyyyyuri.github.io/ferry-brand/components/tooltip.md), [Dropdown menu](https://yyyyyyyyuri.github.io/ferry-brand/components/dropdown-menu.md), [Context menu](https://yyyyyyyyuri.github.io/ferry-brand/components/context-menu.md), [Command palette](https://yyyyyyyyuri.github.io/ferry-brand/components/command.md)

**Display.** [Badge](https://yyyyyyyyuri.github.io/ferry-brand/components/badge.md), [Avatar](https://yyyyyyyyuri.github.io/ferry-brand/components/avatar.md), [Keyboard key](https://yyyyyyyyuri.github.io/ferry-brand/components/kbd.md), [Marker](https://yyyyyyyyuri.github.io/ferry-brand/components/marker.md), [Breadcrumb](https://yyyyyyyyuri.github.io/ferry-brand/components/breadcrumb.md), [Tabs](https://yyyyyyyyuri.github.io/ferry-brand/components/tabs.md), [Pagination](https://yyyyyyyyuri.github.io/ferry-brand/components/pagination.md), [Table](https://yyyyyyyyuri.github.io/ferry-brand/components/table.md), [Data table](https://yyyyyyyyuri.github.io/ferry-brand/components/data-table.md), [Chart](https://yyyyyyyyuri.github.io/ferry-brand/components/chart.md), [Item](https://yyyyyyyyuri.github.io/ferry-brand/components/item.md), [Collapsible and FAQ](https://yyyyyyyyuri.github.io/ferry-brand/components/collapsible.md), [Metric tile](https://yyyyyyyyuri.github.io/ferry-brand/components/metric.md), [Scroll area](https://yyyyyyyyuri.github.io/ferry-brand/components/scroll-area.md), [Resizable panes](https://yyyyyyyyuri.github.io/ferry-brand/components/resizable.md)

**Product.** [Agent trace](https://yyyyyyyyuri.github.io/ferry-brand/components/trace.md), [Message thread](https://yyyyyyyyuri.github.io/ferry-brand/components/message-thread.md), [Sidebar rail](https://yyyyyyyyuri.github.io/ferry-brand/components/sidebar.md)

**Website.** [Page hero](https://yyyyyyyyuri.github.io/ferry-brand/components/page-hero.md), [Section header](https://yyyyyyyyuri.github.io/ferry-brand/components/section-header.md), [Cards](https://yyyyyyyyuri.github.io/ferry-brand/components/card.md), [Illustration card](https://yyyyyyyyuri.github.io/ferry-brand/components/illustration-card.md), [CTA band](https://yyyyyyyyuri.github.io/ferry-brand/components/cta-band.md), [Flow steps](https://yyyyyyyyuri.github.io/ferry-brand/components/steps.md), [Timeline](https://yyyyyyyyuri.github.io/ferry-brand/components/timeline.md), [Navigation bar](https://yyyyyyyyuri.github.io/ferry-brand/components/nav.md), [Footer](https://yyyyyyyyuri.github.io/ferry-brand/components/footer.md), [Logo component](https://yyyyyyyyuri.github.io/ferry-brand/components/logo.md), [Lift hover](https://yyyyyyyyuri.github.io/ferry-brand/components/lift.md), [Live figure](https://yyyyyyyyuri.github.io/ferry-brand/components/figure.md), [Browser frame](https://yyyyyyyyuri.github.io/ferry-brand/components/browser-frame.md)

Buttons, the reference for every control: `ferry-btn` is ink with paper text, 4px radius, padding 15/24/14, DM Mono 14 upper case at 0.6px tracking. On hover it turns sage `#A9B9A2` with deep sage text `#2D3928`. `ferry-btn--secondary` is a stone wash, `ferry-btn--tertiary` is terracotta text with an arrow, `ferry-btn--icon` carries a sage badge with the arrow. One primary action per view.

## Writing

Ferry writes like an engineer who has spent time on the floor. Short, concrete, sure.

- **Name real things**: plants, sites, shifts, constraints, materials, capacity. Avoid "unlock", "revolutionise", "seamless", "cutting-edge", "leverage".
- **One idea per sentence.** Cut adjectives before cutting facts.
- **No em dashes.** Rewrite with a comma or a full stop.
- **No leading zeros**: "1", never "01", including step numbers.
- **No eyebrow labels over sections.** The only exceptions are Data / Workflows / Agents on the Platform Mainframe section, and the "Mission statement" label.
- **Deployment has two stages**: Proof of Concept and Deployment.
- **Dates** as 29 Oct 2026. Times as 14:05. Numbers with thin grouping: 27,500 bph.
- **Each page gets its own images.** Don't reuse an image across pages.

Examples from the site: "Bring every constraint into view." "Pursue the questions there was never time to ask."

## Not Ferry

Stock photos of offices, AI sparkles, glowing brains or circuits, purple or neon gradients, emoji, robots with faces, 3D blobs, glass and blur panels, heavy drop shadows, title case headings, tracked capital eyebrows above headings, pill-shaped buttons.
