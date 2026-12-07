# Browser frame

The frame that holds a product film on the website.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/browser-frame/. On the website it is the Framer component BrowserFrame.

## Frame

```html
<figure style="margin:0;width:100%;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;background:var(--surface-paper)">
  <div style="display:flex;align-items:center;gap:6px;padding:10px 14px;border-bottom:1px solid var(--rule)">
    <span style="width:8px;height:8px;border-radius:50%;background:var(--border)"></span><span style="width:8px;height:8px;border-radius:50%;background:var(--border)"></span><span style="width:8px;height:8px;border-radius:50%;background:var(--border)"></span>
    <span class="ferry-label-sm ferry-muted" style="margin-left:12px">app.deployferry.io</span>
  </div>
  <video src="https://yyyyyyyyuri.github.io/ferry-brand/media/films/ferry-operations.mp4" poster="https://yyyyyyyyuri.github.io/ferry-brand/media/posters/ferry-operations.jpg" muted loop playsinline autoplay style="display:block;width:100%"></video>
</figure>
```

## Specs

- A paper bar with three stone dots and the address in Label SM, 1px border, radius 4px. The film loops muted. See Product films for which film goes where.
