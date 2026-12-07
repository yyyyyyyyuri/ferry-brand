# Flow steps

A process in numbered steps. From the website's FlowSteps.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/steps/. On the website it is the Framer component FlowSteps.

## Steps

```html
<ol class="ferry-steps" style="width:100%">
  <li><h3 class="ferry-h5">Read the record</h3><p class="ferry-small ferry-muted">Control code, alarm history and drawings, read together.</p></li>
  <li aria-current="step"><h3 class="ferry-h5">Trace the finding</h3><p class="ferry-small ferry-muted">Every conclusion links back to the tag and the page.</p></li>
  <li><h3 class="ferry-h5">Hand it to the team</h3><p class="ferry-small ferry-muted">In the language the people on site already use.</p></li>
</ol>
```

## Specs

- Numbers are plain: 1, 2, 3, never 01. They sit in terracotta mono above a hairline; the current step draws a 2px ink rule.

## Rules

- Don't: Never use leading zeros.
