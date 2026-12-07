# Sheet

A panel from the right edge for detail or a longer form, while the page stays in view.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/sheet/. On the website it is the Framer component FerrySheet.

## Sheet

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-open="#sh-1">Open Labeller</button>
<dialog class="ferry-sheet" id="sh-1" aria-labelledby="sh-1-t">
  <div class="ferry-dialog-body">
    <div class="ferry-dialog-head"><div><span class="ferry-marker ferry-marker--stopped">Stopped · 0:15</span><h2 id="sh-1-t" style="margin-top:8px">1110 Labeller</h2></div><button class="ferry-close" type="button" data-close aria-label="Close">×</button></div>
    <p>Stopped with bottles in the reject bin. Downstream will starve within seconds.</p>
    <div class="ferry-metrics"><div class="ferry-metric"><span class="ferry-metric-name">Rate</span><span class="ferry-metric-value">0<small>bph</small></span></div><div class="ferry-metric"><span class="ferry-metric-name">Baseline</span><span class="ferry-metric-value">29,000<small>bph</small></span></div></div>
  </div>
  <div class="ferry-dialog-actions"><button class="ferry-btn" type="button" data-close>Ask the operator</button></div>
</dialog>
```

## Specs

- 440px wide, full height, slides in from the right. On a phone it takes the whole width.
