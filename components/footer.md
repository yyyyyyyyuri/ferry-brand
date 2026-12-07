# Footer

The sage field that closes every page.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/footer/. On the website it is the Framer component Footer.

## Footer

```html
<footer class="ferry-footer-field" style="width:100%;padding:56px 48px 40px;display:grid;gap:48px">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:24px">
    <div><p class="ferry-label-sm" style="margin:0 0 14px">Solutions</p><p class="ferry-small" style="margin:0 0 8px">Ferry for Operations</p><p class="ferry-small" style="margin:0 0 8px">Ferry for Supply Chains</p><p class="ferry-small">Platform</p></div>
    <div><p class="ferry-label-sm" style="margin:0 0 14px">Company</p><p class="ferry-small" style="margin:0 0 8px">Mission</p><p class="ferry-small" style="margin:0 0 8px">Research</p><p class="ferry-small">Careers</p></div>
    <div><p class="ferry-label-sm" style="margin:0 0 14px">Get started</p><p class="ferry-small" style="margin:0 0 8px">Talk to us</p><p class="ferry-small">Security and compliance</p></div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap"><img src="https://yyyyyyyyuri.github.io/ferry-brand/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:28px"><span class="ferry-caption" style="color:#41503A">© 2026 Ferry</span></div>
</footer>
```

## Specs

- Sage 400 field with ink text. Columns are headed by Label SM.
