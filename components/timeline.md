# Timeline

Dated events down a line.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/timeline/. On the website it is the Framer component Timeline.

## Timeline

```html
<ol class="ferry-timeline" style="width:100%">
  <li><time>Week 1</time><div><h3 class="ferry-h5">Proof of Concept starts</h3><p class="ferry-small ferry-muted">One line, read-only access to the historian.</p></div></li>
  <li><time>Week 6</time><div><h3 class="ferry-h5">Review with the site team</h3><p class="ferry-small ferry-muted">What changed on the line, in numbers.</p></div></li>
  <li><time>Month 3</time><div><h3 class="ferry-h5">Deployment</h3><p class="ferry-small ferry-muted">Every line on the site.</p></div></li>
</ol>
```

## Specs

- A 120px date column, a 7px ring on a 1px rule, then the content.
