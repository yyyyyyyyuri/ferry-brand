# Item

A row in a list: a thing, its detail, some meta and where it goes.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/item/.

## List

```html
<div class="ferry-list" style="width:100%">
  <a class="ferry-item" href="#"><span class="ferry-avatar">L3</span><span><span class="ferry-item-title">Line 3 · Cereal</span><span class="ferry-item-desc">Repeat fix on the case erector</span></span><span class="ferry-item-meta">12 min ago</span></a>
  <a class="ferry-item" href="#"><span class="ferry-avatar">L7</span><span><span class="ferry-item-title">Line 7 · Snack</span><span class="ferry-item-desc">Guided recovery after a film break</span></span><span class="ferry-item-meta">1 h ago</span></a>
  <a class="ferry-item" href="#"><span class="ferry-avatar">14</span><span><span class="ferry-item-title">Line 14 · Tray</span><span class="ferry-item-desc">Interval change on the sealer</span></span><span class="ferry-item-meta">Yesterday</span></a>
</div>
```

## Specs

- Padding 16px 20px, 16px gaps. Rows that link end with a mono arrow that moves 3px on hover.
