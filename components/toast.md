# Toast

A short note about something that just happened. Bottom right, gone after 5 seconds, paused while hovered.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/toast/. On the website it is the Framer component FerryToast.

## Toasts

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-toast='{"title":"Plan saved","text":"Shift B sees it at 14:00."}'>Neutral</button>
<button class="ferry-btn ferry-btn--secondary" type="button" data-toast='{"title":"Line 82 back at 29,000 bph","tone":"success"}'>Success</button>
<button class="ferry-btn ferry-btn--secondary" type="button" data-toast='{"title":"Could not reach the historian","text":"Ferry will try again in 1 minute.","tone":"error","action":"Retry"}'>Error with action</button>
```

## Specs

- Call `Ferry.toast({ title, text, tone, action, onAction })`, or put the same JSON in `data-toast` on a button. Tones: neutral, success, error.

## Accessibility

- Toasts are announced from a polite live region. Anything that needs an answer goes in a dialog instead.

## Rules

- Do: Say what happened in under eight words.
- Don't: Never put the only copy of important information in a toast.
