# State rules

How rest, hover, focus, selected, invalid and disabled look on every control, so a new control can be drawn the same way.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/state-rules/.

## Every state on one control

Hover swaps the fill; it never moves, glows or grows. Focus adds the 2px mark ring outside the control, 2px away.

```html
<button class="ferry-btn" type="button">Rest</button>
<button class="ferry-btn" type="button" style="background:var(--btn-bg-hover);color:var(--btn-fg-hover)">Hover</button>
<button class="ferry-btn" type="button" style="outline:2px solid var(--mark);outline-offset:2px">Focus</button>
<button class="ferry-btn" type="button" disabled>Disabled</button>
```

## Fields

Fields focus inside their own border: the border turns sage and doubles with a 1px ring. Invalid turns it signal red. Disabled fills stone 200.

```html
<input class="ferry-input" placeholder="Rest">
<input class="ferry-input" placeholder="Focus" style="border-color:var(--mark-field);box-shadow:0 0 0 1px var(--mark-field)">
<input class="ferry-input" value="29,000 bph" aria-invalid="true">
<input class="ferry-input" value="Line 82" disabled>
```

## Selected

Selected is a fill: ink for chips and tabs, sage for checks, radios and switches, sage wash for a toggle.

```html
<div class="ferry-chips" data-single>
  <button class="ferry-chip" type="button" aria-pressed="true">Shift A</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Shift B</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Shift C</button>
</div>
<label class="ferry-check"><input type="checkbox" checked> Selected</label>
<button class="ferry-toggle" type="button" aria-pressed="true">Toggled on</button>
```

## States

- **Rest**: the quietest version. Most of a screen is at rest.
- **Hover**: a fill change in 120ms. Primary goes from ink to sage 400 with sage 900 text. Secondary steps from half to full stone 200. Text actions darken.
- **Focus visible**: `outline: 2px solid var(--mark); outline-offset: 2px` on buttons, chips, links and tabs. Fields use their sage border and 1px ring instead.
- **Selected**: ink fill for chips, tabs and pagination; sage fill for checkbox, radio and switch.
- **Invalid**: signal red border `#9B3A2A` and a message under the field with a 6px red dot. Never red text in the field.
- **Disabled**: stone 200 fill `#ECE9E4`, stone 500 text `#98918C`, no pointer. Prefer hiding an action the user can never take.

## Rules

- Do: Show focus only on keyboard focus (`:focus-visible`).
- Do: Keep the hit area the same in every state.
- Do: Say why something is disabled, next to it.
- Don't: Never add a shadow, scale or glow on hover.
- Don't: Never use colour alone for invalid: always add the message.
- Don't: Never remove the focus ring.
