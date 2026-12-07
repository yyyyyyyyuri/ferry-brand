# Switch

A setting that takes effect at once.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/switch/.

## Switch

```html
<label class="ferry-switch"><input type="checkbox" role="switch" checked> Autonomous operations on Line 82</label>
<label class="ferry-switch"><input type="checkbox" role="switch"> Email the shift summary</label>
<label class="ferry-switch"><input type="checkbox" role="switch" disabled> Write back to the ERP</label>
```

## Specs

- Track 40×24 with 3px padding, off fill `#B3AAA3`, 18px white knob. On fills sage and slides the knob 16px in 0.22s.

## Accessibility

- A checkbox with `role="switch"` inside its label.

## Rules

- Do: Label the setting, not the state.
- Don't: Never use a switch inside a form that needs a Save button: use a checkbox.
