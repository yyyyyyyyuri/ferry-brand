# Textarea

Several lines of text, such as a note on a shift handover.

The HTML to build it with ferry.css and ferry.js. Read https://brand.deployferry.io/design.md first for how to set up a page. The live page is https://brand.deployferry.io/components/textarea/.

## Textarea

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="f-note">Handover note</label>
  <textarea class="ferry-textarea" id="f-note" placeholder="What the next shift needs to know"></textarea>
  <div class="ferry-count-row"><p class="ferry-help">Shown to Shift B at 14:00.</p><p class="ferry-help">0 / 500</p></div>
</div>
```

## Specs

- 140px tall, padding 12px 16px, resizes vertically. Same border, focus and error as the input.

## Rules

- Do: Show a character count only when there is a limit.
- Don't: Never use a textarea for a single value.
