# Resizable panes

Two panes with a handle between them. Drag it, or focus it and use the arrow keys.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/resizable/.

## Panes

```html
<div class="ferry-resizable" data-split="40" style="width:100%">
  <div data-pane><p class="ferry-label-sm" style="margin:0 0 8px">Line agent</p><p class="ferry-small">Monitoring Line 82: five machines, VW 0.5 L at 29,000 bph.</p></div>
  <button data-handle aria-label="Resize"></button>
  <div data-pane><p class="ferry-label-sm" style="margin:0 0 8px">Plan</p><p class="ferry-small">Preform change at 10:30, first-off check at 11:15.</p></div>
</div>
```

## Specs

- The handle is an 8px separator with a 1px rule that turns sage on hover and focus. Panes stay between 20% and 80%.
