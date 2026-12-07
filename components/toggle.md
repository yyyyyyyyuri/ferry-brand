# Toggle

A button that stays on or off, such as showing a layer on a chart or pinning a line.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/toggle/.

## Toggle

```html
<button class="ferry-toggle" type="button" aria-pressed="true">Show targets</button>
<button class="ferry-toggle" type="button" aria-pressed="false">Show alarms</button>
<button class="ferry-toggle" type="button" disabled>Show forecast</button>
```

## Specs

- Border `#D0CAC4`, radius 4px, padding 10px 14px 9px. On fills the sage wash `#EFF3ED` with a sage 400 border and sage 800 text.

## Accessibility

- Use `aria-pressed`. The label stays the same in both states; never change "Show" to "Hide".

## Rules

- Do: Use for a setting that changes the view in place.
- Don't: Never use a toggle for a setting that saves: use a switch.
