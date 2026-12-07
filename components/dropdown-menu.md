# Dropdown menu

A list of actions behind a button.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/dropdown-menu/. On the website it is the Framer component FerryDropdownMenu (items: --- for a separator, ! for destructive, Label | /path for a link).

## Menu

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-menu="#menu-1" aria-haspopup="menu" aria-expanded="false">Line 82</button>
<div class="ferry-menu" id="menu-1" role="menu" hidden>
  <div class="ferry-menu-label">Line 82</div>
  <button class="ferry-menu-item" role="menuitem" type="button">Open trace <span class="ferry-kbd ferry-kbd--key">T</span></button>
  <button class="ferry-menu-item" role="menuitem" type="button">Compare with Line 7</button>
  <button class="ferry-menu-item" role="menuitemcheckbox" aria-checked="true" type="button">Pin to overview</button>
  <div class="ferry-menu-sep" role="separator"></div>
  <button class="ferry-menu-item" role="menuitem" aria-disabled="true" type="button">Export shift (no data yet)</button>
  <button class="ferry-menu-item ferry-menu-item--danger" role="menuitem" type="button" data-toast='{"title":"Line 82 removed","action":"Undo"}'>Remove line</button>
</div>
```

## Specs

- White, the overlay shadow, 6px padding, items 40px tall with 12px padding. Hover fills canvas. Shortcuts sit right as key caps.

## Accessibility

- Arrow keys move, Home and End jump, Escape closes and returns focus.

## Rules

- Do: Put the destructive item last, after a separator.
- Don't: Never nest menus more than one level.
