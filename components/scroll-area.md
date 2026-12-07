# Scroll area

A region that scrolls on its own, with faded edges.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/scroll-area/.

## Scroll area

```html
<div class="ferry-scroll ferry-scroll-fade" style="height:180px;width:100%;max-width:420px;border:1px solid var(--rule);border-radius:var(--radius);padding:12px 16px">
  <p class="ferry-small">06:00 Shift A started on Line 82.</p><p class="ferry-small">06:12 Preformer warm.</p><p class="ferry-small">06:30 All five machines running.</p><p class="ferry-small">08:00 Rate 101% of baseline.</p><p class="ferry-small">10:07 Labeller stopped with bottles in the reject bin.</p><p class="ferry-small">10:18 Restarted at 27,500 bph.</p><p class="ferry-small">10:40 Back to baseline.</p>
</div>
```

## Specs

- `.ferry-scroll` gives a thin stone scrollbar; `.ferry-scroll-fade` fades 24px at the top and bottom.
