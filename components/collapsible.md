# Collapsible and FAQ

Questions and detail that open in place. From the website's Faq.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/collapsible/. On the website it is the Framer component Faq.

## FAQ

```html
<div style="width:100%;max-width:760px">
  <details class="ferry-collapsible" name="faq" open><summary>Does Ferry replace our MES?</summary><div>No. Ferry reads from the systems you already run and writes back only where you allow it.</div></details>
  <details class="ferry-collapsible" name="faq"><summary>How long is a Proof of Concept?</summary><div>Six weeks on one line, with your engineers.</div></details>
  <details class="ferry-collapsible" name="faq"><summary>Where does our data live?</summary><div>In your cloud tenancy or on site. It never trains a shared model.</div></details>
</div>
```

## Specs

- Native `<details>`. Header padding 16px 0, a mono + that turns into × in 0.35s, panel 20px below. Give them the same `name` to keep one open at a time.

## Rules

- Do: Write the question as the reader would ask it.
- Don't: Never hide something everyone needs.
