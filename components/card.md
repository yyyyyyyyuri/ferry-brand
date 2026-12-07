# Cards

White panels on stone: research, role, principle and person cards. Whole-card links lift on hover.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/card/. On the website it is the Framer component CaseStudyCard, ResearchCard, RoleCard, PrincipleCard, PersonCard.

## Research card

```html
<a class="ferry-card ferry-lift" href="/research/alarm-floods">
  <img class="ferry-card-media" src="exploded-02.webp" alt="" style="height:305px">
  <span class="ferry-badge ferry-badge--terracotta">Research</span>
  <h3 class="ferry-h4">Why alarms flood, and which one matters</h3>
  <span class="ferry-btn ferry-btn--tertiary">Read</span>
</a>
```

## Principle and role cards

```html
<div class="ferry-card" style="display:grid;gap:14px;width:300px">
  <img src="https://yyyyyyyyuri.github.io/ferry-brand/assets/icons/ferry-icon-gauge-preview.webp" alt="" style="height:120px;width:auto;justify-self:start">
  <h3 class="ferry-h4">Measure before we model</h3>
  <p class="ferry-small ferry-muted">Every claim starts from a reading on the plant.</p>
</div>
<a class="ferry-card ferry-lift" href="#" style="display:grid;gap:14px;width:300px">
  <h3 class="ferry-h4">Forward deployed engineer</h3>
  <p class="ferry-small ferry-muted">London · Full time</p>
  <span class="ferry-btn ferry-btn--tertiary">View role</span>
</a>
```

## Specs

- White, radius 4px, padding 24px, no stroke on stone; a 1px border on ink. Research card 413px with a 305px cover. Role card 379px. Principle card illustration 280px. Person card photo 352px tall.

## Rules

- Do: Make the whole card the link and add `ferry-lift`.
- Don't: Never put a shadow on a card at rest.
- Don't: Never put two links in a linked card.
