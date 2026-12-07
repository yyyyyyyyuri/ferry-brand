# Date picker

A field that opens a calendar. It shows "29 Oct 2026" and sends the ISO date.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/date-picker/. On the website it is the Framer component FerryDatePicker.

## Date picker

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="dp-start">Start of the Proof of Concept</label>
  <div class="ferry-anchor" data-ferry-datepicker>
    <input class="ferry-input" id="dp-start" placeholder="29 Oct 2026" readonly style="border-style:solid;cursor:pointer">
    <input type="hidden" name="start" value="2026-10-29">
  </div>
</div>
```

## Specs

- Dates are written day, short month, year: "29 Oct 2026". Never 10/29/2026. The hidden input posts `2026-10-29`.
