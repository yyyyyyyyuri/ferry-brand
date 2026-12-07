# Empty state

What a view shows when there is nothing in it yet, and what to do next.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/empty-state/.

## Empty state

```html
<div class="ferry-empty" style="width:100%">
  <h3>No stops on Line 82 this shift</h3>
  <p>All five machines have run since 06:00. Stops will appear here with the agent's reading of each one.</p>
  <button class="ferry-btn ferry-btn--secondary" type="button">See last shift</button>
</div>
```

## On graph paper

```html
<div class="ferry-empty ferry-empty--grid" style="width:100%">
  <h3>Connect a system to start</h3>
  <p>Ferry needs read access to one system, such as the historian, to show the first line.</p>
  <button class="ferry-btn" type="button">Connect a system</button>
</div>
```

## Specs

- 1px dashed `#D0CAC4`, radius 4px, padding 40px, 16px gap. Title Montagu Slab 600 18px.

## Rules

- Do: Say why it is empty and give one action.
- Don't: Never use an illustration in an empty state inside the product.
