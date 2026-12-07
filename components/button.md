# Button

Starts an action. Square-cornered, with the label in DM Mono capitals. Ported from the website's Button component.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/button/. On the website it is the Framer component Button (Type: Primary, Secondary, Tertiary, Icon · Ground: Light, Dark, Sage).

## Types

Primary is ink, secondary is a half stone 200 fill, tertiary is terracotta text with an 11 by 8 arrow, icon is a paper pill with a sage arrow badge.

```html
<button class="ferry-btn" type="button">Talk to us</button>
<button class="ferry-btn ferry-btn--secondary" type="button">See how we work</button>
<a class="ferry-btn ferry-btn--tertiary" href="#">Read our research</a>
<a class="ferry-btn ferry-btn--icon" href="#">Explore the platform</a>
```

## On ink

On ink, primary turns paper. Hover is sage 400 on every ground.

```html
<button class="ferry-btn" type="button">Talk to us</button>
<button class="ferry-btn ferry-btn--secondary" type="button">See how we work</button>
<a class="ferry-btn ferry-btn--tertiary" href="#">Read our research</a>
```

## On sage

The CTA band and footer are sage. Primary stays ink and hovers to sage 800.

```html
<button class="ferry-btn" type="button">Talk to us</button>
<button class="ferry-btn ferry-btn--secondary" type="button">See how we work</button>
```

## Destructive, small, loading and disabled

Destructive is signal red, for the confirm step only. Small is for toolbars and tables.

```html
<button class="ferry-btn ferry-btn--destructive" type="button">Remove site</button>
<button class="ferry-btn ferry-btn--sm" type="button">Save</button>
<button class="ferry-btn" type="button" aria-busy="true" aria-disabled="true">Sending</button>
<button class="ferry-btn" type="button" disabled>Talk to us</button>
```

## Specs

- Padding 15px 24px 14px, radius 4px. Label DM Mono 500, 14px on a 13px line, 0.6px tracking, capitals.
- Light primary `#2B2C30` on `#FCFCF4`, hover `#A9B9A2` with `#2D3928` text. Secondary `rgba(236,233,228,.5)` with `#615E5E`, hover `#ECE9E4` with ink.
- Tertiary `#83583F`, hover `#5C3F2E`, arrow 11×8 with a 10px gap. Icon is a pill: padding 8px 12px 9px 16px, 12px label, 24px badge `#91A389` that hovers to `#5B6F53`.
- Colours change in 120ms. A link that looks like a button is an `<a class="ferry-btn">`.

## States

- Hover: fill change only.
- Focus: 2px mark ring, 2px offset.
- Loading: `aria-busy="true"` adds a spinner; also set `aria-disabled` and keep the label, or change it to say what is happening.
- Disabled: stone 200 with stone 500 text.

## Rules

- Do: One primary button per view. Everything else is secondary or tertiary.
- Do: Name the action in sentence case words set in capitals: "Talk to us", "Read our research".
- Do: Use the icon type for the one forward link in a hero or a card.
- Don't: Never round the corners of primary or secondary. Only the icon type is a pill.
- Don't: Never use "Learn more", "Click here" or "Submit".
- Don't: Never put two primary buttons side by side.
