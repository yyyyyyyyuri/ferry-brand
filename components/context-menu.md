# Context menu

The same menu on a right-click, for power users on dense views.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/context-menu/. On the website it is the Framer component FerryContextMenu.

## Right-click the area

```html
<div data-context-menu="#ctx-1" style="display:grid;place-items:center;width:100%;height:160px;border:1px dashed var(--border);border-radius:var(--radius);color:var(--text-muted)">Right-click the Filler</div>
<div class="ferry-menu" id="ctx-1" role="menu" hidden>
  <button class="ferry-menu-item" role="menuitem" type="button">Open 1120 Filler</button>
  <button class="ferry-menu-item" role="menuitem" type="button">Show the last stop</button>
  <div class="ferry-menu-sep" role="separator"></div>
  <div class="ferry-menu-label">Colour by</div>
  <button class="ferry-menu-item" role="menuitemradio" aria-checked="true" type="button">Rate</button>
  <button class="ferry-menu-item" role="menuitemradio" aria-checked="false" type="button">Availability</button>
</div>
```

## Specs

- Everything in a context menu must also be reachable another way.
