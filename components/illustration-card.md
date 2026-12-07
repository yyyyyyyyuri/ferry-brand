# Illustration card

A drawing beside its copy: the website's main feature block.

The HTML to build it with ferry.css and ferry.js. Read https://brand.deployferry.io/design.md first for how to set up a page. The live page is https://brand.deployferry.io/components/illustration-card/. On the website it is the Framer component IllustrationCard.

## Illustration card

```html
<div class="ferry-illo-card">
  <div class="ferry-illo-card-media"><img src="https://brand.deployferry.io/assets/illustrations/ferry-illustration-cutaway-04-preview.webp" alt="Cutaway of a filling machine"></div>
  <div class="ferry-illo-card-copy">
    <h3 class="ferry-h3">Ferry for Operations</h3>
    <p class="ferry-body ferry-muted">Connect every site, system and shift. Agentic reasoning over entire operations.</p>
    <a class="ferry-btn ferry-btn--icon" href="#" style="justify-self:start">Explore</a>
  </div>
</div>
```

## Specs

- 1200px wide at most. The media half is 520px tall on stone 200; the copy is padded 56px 64px 56px 48px. Stacks on a phone.
