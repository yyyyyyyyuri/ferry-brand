# Lift hover

The hover for anything that is a link as a whole: it rises 4px over a grainy shadow, terracotta on light grounds and sage on dark.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/lift/. On the website it is the Framer component Lift (FerryMotion).

## Hover these

```html
<a class="ferry-card ferry-lift" href="#" style="display:grid;gap:12px;width:280px"><h3 class="ferry-h4">Ferry for Supply Chains</h3><p class="ferry-small ferry-muted">Plan against every constraint at once.</p><span class="ferry-btn ferry-btn--tertiary">Explore</span></a>
<a class="ferry-lift" href="#" style="display:block;width:220px;border-radius:4px;overflow:hidden"><img src="https://yyyyyyyyuri.github.io/ferry-brand/assets/photography/ferry-photography-in-motion-01-preview.webp" alt="" style="display:block;width:100%;aspect-ratio:4/5;object-fit:cover"></a>
```

## Specs

- Rise: `translateY(-4px)` over 0.5s on the Ferry ease.
- Shadow: an SVG filter. Blur 8 to 16, offset 6 to 16, through fractal noise (frequency 0.85, two octaves) so the shadow is grain, not a soft blur. Colour at 42%: terracotta `rgb(148,99,74)` on light, sage `rgb(168,186,163)` on dark, picked from the ground's luminance. In 450ms, out 350ms, ease-out cubic.
- Add `class="ferry-lift"`; ferry.js builds the filter.

## Rules

- Do: Use on whole-card links and linked images.
- Don't: Never lift buttons, chips or text links.
- Don't: Never use a soft drop shadow instead.
