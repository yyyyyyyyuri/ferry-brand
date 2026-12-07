# Select

One choice from a short fixed list, using the browser's own menu.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/select/.

## Select

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="f-shift">Shift</label>
  <select class="ferry-select" id="f-shift">
    <option>Shift A · 06:00 to 14:00</option>
    <option>Shift B · 14:00 to 22:00</option>
    <option>Shift C · 22:00 to 06:00</option>
  </select>
</div>
```

## Specs

- The native `<select>` with the field styling and a 10 by 6 chevron in stone 500.

## Rules

- Do: Use for up to about ten options.
- Do: Use a combobox when people would rather type.
- Don't: Never use a select for two options: use radios or a button group.
