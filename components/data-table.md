# Data table

A table you can sort and filter.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/data-table/. On the website it is the Framer component FerryDataTable.

## Sort by a column

```html
<div class="ferry-table-wrap" style="width:100%">
<table class="ferry-table ferry-table--hover">
  <thead><tr>
    <th aria-sort="none"><button type="button">Machine</button></th>
    <th aria-sort="none"><button type="button">Status</button></th>
    <th aria-sort="descending" class="num"><button type="button">Rate (bph)</button></th>
    <th aria-sort="none" class="num"><button type="button">Of baseline</button></th>
  </tr></thead>
  <tbody>
    <tr><td>1120 Filler</td><td><span class="ferry-marker ferry-marker--live">Running</span></td><td class="num">29,049</td><td class="num">100.2%</td></tr>
    <tr><td>1100 Palletiser</td><td><span class="ferry-marker ferry-marker--live">Running</span></td><td class="num">29,010</td><td class="num">100.0%</td></tr>
    <tr><td>1109 Preformer</td><td><span class="ferry-marker ferry-marker--live">Running</span></td><td class="num">28,784</td><td class="num">99.3%</td></tr>
    <tr><td>1116 Tray Packer</td><td><span class="ferry-marker">Starved</span></td><td class="num">0</td><td class="num">0.0%</td></tr>
    <tr><td>1110 Labeller</td><td><span class="ferry-marker ferry-marker--stopped">Stopped</span></td><td class="num">0</td><td class="num">0.0%</td></tr>
  </tbody>
</table>
</div>
```

## Specs

- Sortable headers are buttons inside `th[aria-sort]`; ferry.js sorts numbers as numbers. Pair with filter chips above and pagination below.
