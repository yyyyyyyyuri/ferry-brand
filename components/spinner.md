# Spinner

Work of unknown length, under a few seconds.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/spinner/.

## Spinner

```html
<span class="ferry-spinner" role="status" aria-label="Loading"></span>
<span class="ferry-marker"><span class="ferry-spinner ferry-spinner--sm" aria-hidden="true"></span>Reading the Labeller stop</span>
```

## Specs

- 24px, 2px stone track, a sage quarter turning every 0.8s.

## Rules

- Do: Say what is happening next to it.
- Don't: Never show a spinner for longer than a few seconds: show progress or a skeleton.
