# Text link

Links inside running text, in the mark colour with a 1px underline.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/text-link/.

## In a sentence

```html
<p class="ferry-body">Ferry reads the plant the way an engineer would. Read <a class="ferry-link" href="#">how we work with your team</a> before the first site visit.</p>
```

## Text action

At the foot of a card or section, use the tertiary button, not a text link.

```html
<a class="ferry-btn ferry-btn--tertiary" href="#">Explore</a>
<a class="ferry-btn ferry-btn--tertiary" href="#">Read the case study</a>
```

## Specs

- `.ferry-link`: `--mark`, underline 1px, 3px offset. Hover darkens to `--mark-strong`.
- On ink the mark is sage 400, the only sage allowed as text on a dark ground.

## Rules

- Do: Link the words that say where it goes.
- Do: Open in a new tab only for files and other sites, and say so.
- Don't: Never link "here".
- Don't: Never colour text sage unless it is a link.
