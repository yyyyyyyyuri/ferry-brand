# Input and field

A text input with its label, help and error. The field is the unit: label, control and message, 8px apart.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/field/. On the website it is the Framer component FerryUI Field.

## Field

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="f-site">Site name</label>
  <input class="ferry-input" id="f-site" placeholder="Ardleigh">
  <p class="ferry-help">As it appears on the site's permits.</p>
</div>
```

## Optional, invalid, disabled and read-only

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="f-ph">Phone <small>Optional</small></label>
  <input class="ferry-input" id="f-ph" type="tel" placeholder="+44 20 0000 0000">
</div>
<div class="ferry-field">
  <label class="ferry-field-label" for="f-rate">Target rate</label>
  <input class="ferry-input" id="f-rate" value="290000" aria-invalid="true" aria-describedby="f-rate-e">
  <p class="ferry-error" id="f-rate-e">Above the line's rated 32,000 bph.</p>
</div>
<div class="ferry-field">
  <label class="ferry-field-label" for="f-ln">Line</label>
  <input class="ferry-input" id="f-ln" value="Line 82" disabled>
</div>
<div class="ferry-field">
  <label class="ferry-field-label" for="f-ro">Site ID</label>
  <input class="ferry-input" id="f-ro" value="ARD-03" readonly>
</div>
```

## Specs

- Input: 48px tall, padding 0 16px, white, 1px `#B3AAA3`, radius 4px, Figtree 16px on 1.4 with 0.01em tracking. Placeholder `#98918C`.
- Hover turns the border ink. Focus turns it sage `#5B6F53` with a 1px ring. Error `#9B3A2A`. Disabled `#ECE9E4` with `#98918C` text.
- Label is DM Mono 500 12px capitals. Help is Figtree 14px muted. Error is a 6px red dot and red text.

## Accessibility

- Every input has a `<label for>`. Placeholder is an example, never the label.
- Tie help and error to the input with `aria-describedby`; set `aria-invalid`.

## Rules

- Do: Write the error as what to do: "Enter a rate up to 32,000 bph".
- Do: Mark the optional fields, not the required ones.
- Don't: Never disable the submit button to show a field is missing. Show the error on submit.
- Don't: Never put the unit in the placeholder only.
