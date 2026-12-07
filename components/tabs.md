# Tabs

Switch between views of the same thing. Chip tabs, as on the website's StepSwitcher.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/tabs/. On the website it is the Framer component StepSwitcher.

## Tabs

```html
<div class="ferry-tabs" style="width:100%">
  <div role="tablist" aria-label="Line 82">
    <button role="tab" aria-selected="true" aria-controls="tp-1" id="t-1">Overview</button>
    <button role="tab" aria-selected="false" aria-controls="tp-2" id="t-2">Stops</button>
    <button role="tab" aria-selected="false" aria-controls="tp-3" id="t-3">Plan</button>
    <button role="tab" aria-disabled="true" aria-controls="tp-4" id="t-4">Energy</button>
  </div>
  <div role="tabpanel" id="tp-1" aria-labelledby="t-1"><p class="ferry-body">All five machines running at 100.6% of the 29,000 bph baseline.</p></div>
  <div role="tabpanel" id="tp-2" aria-labelledby="t-2" hidden><p class="ferry-body">One stop this shift: the Labeller at 0:15, cleared in 11 minutes.</p></div>
  <div role="tabpanel" id="tp-3" aria-labelledby="t-3" hidden><p class="ferry-body">Preform change to 1.15 L at 10:30.</p></div>
  <div role="tabpanel" id="tp-4" aria-labelledby="t-4" hidden></div>
</div>
```

## Specs

- Tabs are chips without the dot, 6px apart. The panel sits 24px below and fades in over 0.4s.
- Arrow keys move between tabs.

## Rules

- Do: Use two to six short labels.
- Don't: Never use tabs for steps in a sequence: use steps.
