# Badge

A status or a category in a small mono pill. From the website's Badge component.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/badge/. On the website it is the Framer component Badge (Tone: Sage, Sage solid, On dark, Terracotta, Terracotta outline, Sand).

## Tones

```html
<span class="ferry-badge">Investigating</span>
<span class="ferry-badge ferry-badge--solid">Deployment</span>
<span class="ferry-badge ferry-badge--terracotta">Research</span>
<span class="ferry-badge ferry-badge--outline">Case study</span>
<span class="ferry-badge ferry-badge--sand">Proof of Concept</span>
```

## On dark

```html
<span class="ferry-badge">Investigating</span><span class="ferry-badge ferry-badge--solid">Deployment</span>
```

## Count

```html
<span class="ferry-small">Stops this shift</span> <span class="ferry-count">3</span>
```

## Specs

- Pill radius 44px, padding 7px 12px 6px. DM Mono 500 11px on 14px, 0.5px tracking, capitals.
- Sage `#F8FAF7` / `#41503A` / border `#A9B9A2`. Sage solid `#A9B9A2` / `#41503A`. Terracotta `#ECDDD5` / `#271C17`. Outline `#B78A71`. Sand `#E5DDD5` / `#83583F`. On dark: transparent, white, sage border.

## Rules

- Do: Use one word or two.
- Don't: Never use a badge as a section label above a heading.
- Don't: Never make a badge a button: use a chip.
