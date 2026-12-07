# Command palette

Search and jump with the keyboard. Ctrl K or ⌘K. This guide's search is this component.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/command/. On the website it is the Framer component FerryCommand.

## Command

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-open="#cmd-1">Open command <span class="ferry-kbd" style="margin-left:4px">⌘K</span></button>
<dialog class="ferry-command" id="cmd-1" aria-label="Command">
  <input class="ferry-command-input" placeholder="Search lines, machines and actions" aria-label="Search">
  <div class="ferry-command-list">
    <div class="ferry-command-group">Lines</div>
    <a class="ferry-menu-item" href="#">Line 82 · Bottling</a>
    <a class="ferry-menu-item" href="#">Line 7 · Snack</a>
    <div class="ferry-command-group">Actions</div>
    <button class="ferry-menu-item" type="button" data-keywords="new plan">Start a recovery plan</button>
    <button class="ferry-menu-item" type="button">Hand over the shift</button>
  </div>
  <div class="ferry-command-foot"><span>↑ ↓ to move</span><span>↵ to open</span><span>esc to close</span></div>
</dialog>
```

## Specs

- 560px wide, 12vh from the top. Groups are mono labels. Add `data-hotkey` to bind ⌘K on the page.
