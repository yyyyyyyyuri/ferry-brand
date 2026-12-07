# Skeleton

Placeholder blocks in the shape of the content while it loads.

The HTML to build it with ferry.css and ferry.js. Read https://brand.deployferry.io/design.md first for how to set up a page. The live page is https://brand.deployferry.io/components/skeleton/.

## Skeleton

```html
<div style="display:grid;gap:10px;width:100%;max-width:420px">
  <span class="ferry-skeleton" style="width:40%;height:16px"></span>
  <span class="ferry-skeleton" style="width:100%"></span>
  <span class="ferry-skeleton" style="width:92%"></span>
  <span class="ferry-skeleton" style="width:64%"></span>
</div>
```

## Specs

- Fill `#D0CAC4`, radius 4px, 12px lines, a gentle pulse every 1.6s.
