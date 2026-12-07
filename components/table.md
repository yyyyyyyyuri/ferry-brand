# Table

Rows of facts to compare. Mono headers, numbers right-aligned in tabular figures.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/table/.

## Table

```html
<div class="ferry-table-wrap" style="width:100%">
<table class="ferry-table">
  <thead><tr><th>Time</th><th>Task</th><th>Area</th><th class="num">In (min)</th></tr></thead>
  <tbody>
    <tr><td class="ferry-num">10:30</td><td>Preform change 0.5 → 1.15 L</td><td>Preformer</td><td class="num">23</td></tr>
    <tr><td class="ferry-num">11:15</td><td>VW 1.15 L production</td><td>Line</td><td class="num">68</td></tr>
    <tr><td class="ferry-num">11:15</td><td>First-off quality check</td><td>Quality</td><td class="num">68</td></tr>
  </tbody>
</table>
</div>
```

## Specs

- White card, 1px `#D0CAC4`, radius 4px. Header cells 12px 20px; body cells 14px 20px with an `#ECE9E4` hairline.
- Add `ferry-table--hover` when rows open something.

## Rules

- Do: Right-align numbers and give the unit in the header.
- Don't: Never zebra-stripe.
- Don't: Never centre text.
