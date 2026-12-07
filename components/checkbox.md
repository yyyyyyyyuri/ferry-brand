# Checkbox

On or off for one item, or several items from a list.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/checkbox/.

## Group

```html
<fieldset class="ferry-fieldset">
  <legend>Notify me when</legend>
  <label class="ferry-check"><input type="checkbox" checked> A line stops</label>
  <label class="ferry-check"><input type="checkbox"> A plan changes<small>Includes schedule changes from the ERP.</small></label>
  <label class="ferry-check"><input type="checkbox" disabled> A shift is handed over</label>
</fieldset>
```

## Indeterminate and invalid

```html
<label class="ferry-check"><input type="checkbox" id="cb-ind"> All lines</label>
<label class="ferry-check"><input type="checkbox" aria-invalid="true"> I have read the site safety rules</label>
<script>document.getElementById('cb-ind').indeterminate = true</script>
```

## Specs

- 18px box, radius 4px, 12px gap to the label. Checked fills sage `#5B6F53` with a paper tick.

## Accessibility

- The whole label is the hit area. Group with `<fieldset>` and `<legend>`.

## Rules

- Do: Phrase each option positively.
- Don't: Never use a checkbox to start an action: use a button.
