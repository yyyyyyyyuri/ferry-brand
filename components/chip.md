# Chip

Filter chips: small mono choices with a dot, used above lists, maps and charts. From the website's FilterChips.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/chip/. On the website it is the Framer component FilterChips.

## Filter chips, one choice

```html
<div class="ferry-chips" role="group" aria-label="Industry" data-single>
  <button class="ferry-chip" type="button" aria-pressed="true">All</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Food and drink</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Chemicals</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Packaging</button>
</div>
```

## Several choices

```html
<div class="ferry-chips" role="group" aria-label="Lines">
  <button class="ferry-chip" type="button" aria-pressed="true">Line 3</button>
  <button class="ferry-chip" type="button" aria-pressed="true">Line 7</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Line 14</button>
  <button class="ferry-chip" type="button" disabled>Line 21</button>
</div>
```

## Outline and plain

```html
<div class="ferry-chips">
  <button class="ferry-chip ferry-chip--outline" type="button" aria-pressed="false">Outline</button>
  <button class="ferry-chip ferry-chip--plain" type="button" aria-pressed="false">No dot</button>
</div>
```

## Specs

- Fill `rgba(236,233,228,.5)`, padding 10px 14px 9px, radius 4px, gap 8px. The 8px dot is paper with a stone 400 ring; selected fills ink and turns the dot sage 400.
- Label DM Mono 500 14px on 13px, 0.6px tracking, capitals, muted.

## Accessibility

- Each chip is a `<button aria-pressed>` in a labelled group.

## Rules

- Do: Put "All" first when the chips filter a list.
- Don't: Never wrap chips onto more than two lines: use a select.
