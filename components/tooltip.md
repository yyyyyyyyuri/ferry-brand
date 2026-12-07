# Tooltip

A short label for a control that has no visible text, or a definition.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/tooltip/. On the website it is the Framer component FerryTooltip.

## Tooltip

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-tooltip="Bottles per hour">bph</button>
<span class="ferry-small" tabindex="0" data-tooltip="Overall equipment effectiveness" style="text-decoration:underline dotted;text-underline-offset:3px">OEE</span>
```

## Specs

- Ink with paper text (paper with ink text on dark), radius 4px, 13px, shows after 300ms. Put the text in `data-tooltip`; `data-side` picks top, right, bottom or left.

## Rules

- Don't: Never put anything interactive or essential in a tooltip.
