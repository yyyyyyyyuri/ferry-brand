# Radio

One choice from a few visible options.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/radio/.

## Radio group

```html
<fieldset class="ferry-fieldset">
  <legend>Deployment stage</legend>
  <label class="ferry-check"><input type="radio" name="stage" checked> Proof of Concept<small>One line, six weeks.</small></label>
  <label class="ferry-check"><input type="radio" name="stage"> Deployment<small>Every line on the site.</small></label>
</fieldset>
```

## Specs

- 18px circle. Selected shows a 4px sage ring around the field colour.

## Rules

- Do: Pick a sensible default.
- Do: Use for two to five options.
- Don't: Never use a single radio.
