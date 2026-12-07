# Button group

A row of related buttons in one shared border, for switching a view or a range.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/button-group/.

## View switch

```html
<div class="ferry-btn-group" role="group" aria-label="Range" data-single>
  <button type="button" aria-pressed="true">Shift</button>
  <button type="button" aria-pressed="false">Day</button>
  <button type="button" aria-pressed="false">Week</button>
</div>
```

## Actions

```html
<div class="ferry-btn-group" role="group" aria-label="Export">
  <button type="button">CSV</button>
  <button type="button">PDF</button>
  <button type="button">Copy link</button>
</div>
```

## Specs

- Items use the button padding, 15px 24px 14px, with one 1px `--border` around the group and hairlines between items.
- The pressed item fills ink. Add `data-single` to the group to make it a single choice.

## Rules

- Do: Use for two to five choices of the same kind.
- Do: Keep labels the same length where you can.
- Don't: Never mix a primary button into a group.
- Don't: Never use a group for navigation between pages: use tabs.
