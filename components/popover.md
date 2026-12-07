# Popover

Extra detail or a small form anchored to its trigger.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/popover/. On the website it is the Framer component FerryPopover.

## Popover

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-popover="#pop-1" aria-expanded="false">Baseline</button>
<div class="ferry-popover" id="pop-1" hidden>
  <p class="ferry-label-sm" style="margin:0 0 6px">Baseline</p>
  <p class="ferry-small" style="margin:0">29,000 bph, the median of the last 20 clean shifts on Line 82.</p>
</div>
```

## Specs

- White, 1px rule, radius 4px, padding 16px, the overlay shadow. Opens below the trigger and flips above near the bottom of the screen.
