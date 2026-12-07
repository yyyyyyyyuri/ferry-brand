# Section header

The heading block that opens a section: optional eyebrow, heading, standfirst.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/section-header/. On the website it is the Framer component SectionHeader (Left, Centred, On dark).

## Left

```html
<div class="ferry-section-header">
  <h2 class="ferry-h2">Bring every constraint into view.</h2>
  <p class="ferry-standfirst">Ferry connects disparate systems, giving agents access to the data and engineering knowledge behind every operation.</p>
</div>
```

## Centred, with the one permitted eyebrow

```html
<div class="ferry-section-header ferry-section-header--center">
  <span class="ferry-eyebrow">Mission statement</span>
  <h2 class="ferry-h2">Bringing frontier intelligence into the physical world.</h2>
</div>
```

## Specs

- 800px wide, 24px gap. Eyebrows are allowed only for "Mission statement" and the Data, Workflows and Agents labels on Platform.

## Rules

- Don't: Never add an eyebrow label anywhere else.
