# Metric tile

A live figure with its machine and state, as on the line overview.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/metric/.

## Machine row

```html
<div class="ferry-metrics" style="width:100%">
  <div class="ferry-metric"><span class="ferry-metric-name">1109 Contiform</span><span class="ferry-metric-title">Preformer</span><span class="ferry-marker ferry-marker--live">Running · 100.2%</span><span class="ferry-metric-value">29,047<small>bph</small></span></div>
  <div class="ferry-metric"><span class="ferry-metric-name">1120 Filler</span><span class="ferry-metric-title">Filler</span><span class="ferry-marker ferry-marker--live">Running · 99.3%</span><span class="ferry-metric-value">28,784<small>bph</small></span></div>
  <div class="ferry-metric"><span class="ferry-metric-name">1110 Labeller</span><span class="ferry-metric-title">Labeller</span><span class="ferry-marker ferry-marker--stopped">Stopped · 0.0%</span><span class="ferry-metric-value">0<small>bph</small></span></div>
  <div class="ferry-metric"><span class="ferry-metric-name">1116 Packer</span><span class="ferry-metric-title">Tray Packer</span><span class="ferry-marker">Starved · 0.0%</span><span class="ferry-metric-value">0<small>bph</small></span></div>
</div>
```

## Specs

- Paper tiles split by hairlines, a 2px sage rule underneath. Values in Montagu Slab 28px tabular, units in mono.
