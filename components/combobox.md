# Combobox

Pick one or several values from a long list by typing.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/combobox/. On the website it is the Framer component FerryCombobox.

## One value

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="cb-site">Site</label>
  <div class="ferry-anchor ferry-combobox" data-options='["Ardleigh","Bristol","Coventry","Doncaster","Ellesmere Port","Felixstowe","Grimsby","Hull"]'>
    <input class="ferry-input" id="cb-site" placeholder="Type a site" autocomplete="off">
    <div class="ferry-listbox" role="listbox" hidden></div>
  </div>
</div>
```

## Several values

```html
<div class="ferry-field">
  <label class="ferry-field-label" for="cb-sys">Systems to connect</label>
  <div class="ferry-anchor ferry-combobox" data-multiple data-options='["SAP S/4HANA","Siemens WinCC","AVEVA PI","Rockwell FactoryTalk","Maximo","SharePoint","Excel on a shared drive"]'>
    <input class="ferry-input" id="cb-sys" placeholder="Type a system" autocomplete="off">
    <div class="ferry-listbox" role="listbox" hidden></div>
    <div class="ferry-tags"></div>
  </div>
</div>
```

## Specs

- The list is an overlay: white, the overlay shadow, 6px padding, 40px options. Arrow keys move, Enter picks, Escape closes.
- Options come from `data-options`; add `data-multiple` for several values, shown as chips that remove on click.

## Accessibility

- The input is `role="combobox"` with `aria-expanded`, `aria-controls` and `aria-activedescendant`.

## Rules

- Do: Say what is missing when nothing matches.
- Don't: Never use for fewer than eight options: use a select.
