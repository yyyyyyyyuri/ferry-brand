# Slider

A value on a range, where the exact figure matters less than the position.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/slider/.

## Slider

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="sl-rate">Restart rate <output for="sl-rate" style="float:right;color:var(--text-muted)"></output></label>
  <input class="ferry-slider" id="sl-rate" type="range" min="20000" max="32000" step="500" value="27500" data-unit=" bph">
</div>
```

## Specs

- 4px track in `--border`, filled to the value in sage. 18px thumb with a sage edge. Show the value beside the label in mono.

## Rules

- Do: Always show the value.
- Do: Offer a field instead when the exact number matters.
- Don't: Never use a slider without visible limits.
