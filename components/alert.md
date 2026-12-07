# Alert

A message in the page about the page: a notice, a success, a warning or an error.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/alert/.

## Tones

```html
<div class="ferry-alert ferry-alert--info" role="status"><div><span class="ferry-alert-title">Data</span><p>Line 14 reports every 15 minutes, so its rates lag the others.</p></div></div>
<div class="ferry-alert ferry-alert--success" role="status"><div><span class="ferry-alert-title">Connected</span><p>AVEVA PI is reading 1,240 tags from Ardleigh.</p></div></div>
<div class="ferry-alert ferry-alert--warning" role="status"><div><span class="ferry-alert-title">Check</span><p>Two drawings disagree with the plant as built. Ferry used the newer one.</p></div></div>
<div class="ferry-alert ferry-alert--error" role="alert"><div><span class="ferry-alert-title">Not connected</span><p>The ERP refused the key. Ask your administrator for a new one.</p></div><button class="ferry-btn ferry-btn--tertiary" type="button">Retry</button></div>
```

## Specs

- White, 1px border, radius 4px, padding 16px 20px, 12px gap. An 8px dot marks the tone: dusty blue, sage, terracotta or signal red, each with its own wash.

## Rules

- Do: Lead with what happened, then what to do.
- Don't: Never stack more than two alerts.
- Don't: Never use an alert for something that just happened: use a toast.
