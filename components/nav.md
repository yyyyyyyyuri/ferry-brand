# Navigation bar

The website's top bar: logo, sections, one action.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/nav/. On the website it is the Framer component Nav (compact under 1200px).

## Nav

```html
<header style="display:flex;align-items:center;gap:32px;width:100%;padding:18px 24px;border-bottom:1px solid var(--rule)">
  <a href="#" aria-label="Ferry home"><img src="https://yyyyyyyyuri.github.io/ferry-brand/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:22px;display:block"></a>
  <nav aria-label="Main" style="display:flex;gap:24px;flex:1">
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Solutions</a>
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Platform</a>
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Research</a>
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Company</a>
  </nav>
  <a class="ferry-btn ferry-btn--sm" href="#">Talk to us</a>
</header>
```

## Specs

- 72px tall. Links in Label SM. Under 1200px it becomes the compact nav with a menu sheet.
