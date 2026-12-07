# Progress

How far a known job has got.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/progress/.

## Progress

```html
<div class="ferry-progress" role="progressbar" aria-valuenow="25" aria-valuemin="0" aria-valuemax="100" aria-label="Reading drawings">
  <div class="ferry-progress-head"><span>Reading drawings</span><span>25%</span></div>
  <div class="ferry-progress-track"><div class="ferry-progress-bar" style="--value:25%"></div></div>
</div>
<div class="ferry-progress" role="progressbar" aria-valuenow="75" aria-valuemin="0" aria-valuemax="100" aria-label="Matching tags">
  <div class="ferry-progress-head"><span>Matching tags</span><span>75%</span></div>
  <div class="ferry-progress-track"><div class="ferry-progress-bar" style="--value:75%"></div></div>
</div>
```

## Specs

- 320px wide. Mono label and value, 6px track `#ECE9E4` with radius 3px, sage bar. Set `--value`.
