# Page hero

The top of an inner page: ink ground, a badge, the heading and a standfirst, centred.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/page-hero/. On the website it is the Framer component PageHero.

## Hero

```html
<header class="ferry-page-hero" style="width:100%" data-motion="stagger">
  <span class="ferry-badge">Research</span>
  <h1 class="ferry-display">How we think about industrial AI.</h1>
  <p class="ferry-standfirst">Notes from the plants we work in, and the questions they raise.</p>
</header>
```

## Specs

- Ink, padding 160px 24px 140px, 28px gap. The children rise in a stagger; the heading mask-rises.

## Rules

- Do: One hero per page, one heading in it.
- Don't: Never put a photograph behind the heading.
