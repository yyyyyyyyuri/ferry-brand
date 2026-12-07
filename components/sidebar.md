# Sidebar rail

The product's 64px navigation rail.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/sidebar/. On the website it is the Framer component Sidebar.

## Rail

```html
<div style="display:flex;height:280px;width:100%;border:1px solid var(--rule);border-radius:var(--radius);overflow:hidden">
  <nav class="ferry-rail" aria-label="Product">
    <a href="#" aria-current="page" data-tooltip="Overview" data-side="right">OV</a>
    <a href="#" data-tooltip="Lines" data-side="right">LN</a>
    <a href="#" data-tooltip="Plans" data-side="right">PL</a>
    <a href="#" data-tooltip="Agents" data-side="right">AG</a>
  </nav>
  <div style="padding:20px"><p class="ferry-h4" style="margin:0">Overview</p></div>
</div>
```

## Specs

- 64px wide, paper, hairline right edge. Items are 40px squares; the current one fills ink. Every item has a tooltip.
