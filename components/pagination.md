# Pagination

Move through a long list a page at a time.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/pagination/.

## Pagination

```html
<nav class="ferry-pagination" aria-label="Pages">
  <a class="ferry-chip" href="#">←</a>
  <a class="ferry-chip" href="#" aria-current="page">1</a>
  <a class="ferry-chip" href="#">2</a>
  <a class="ferry-chip" href="#">3</a>
  <span class="ferry-small ferry-muted">…</span>
  <a class="ferry-chip" href="#">12</a>
  <a class="ferry-chip" href="#">→</a>
</nav>
```

## Specs

- Chips without the dot, 6px apart. The current page fills ink.
