# Input OTP

A one-time code, one digit per slot. Typing moves on, backspace moves back, and paste fills every slot.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/input-otp/. On the website it is the Framer component FerryInputOTP.

## Code

```html
<div class="ferry-field">
  <span class="ferry-field-label">Code from your authenticator</span>
  <div class="ferry-otp" data-code="290000">
    <input aria-label="Digit 1"><input aria-label="Digit 2"><input aria-label="Digit 3"><input aria-label="Digit 4"><input aria-label="Digit 5"><input aria-label="Digit 6">
  </div>
  <p class="ferry-help">Try 290000.</p>
</div>
```

## Specs

- Slots 48×56, DM Mono 22px. With `data-code` the slots turn sage when right and red when wrong; without it, sage when full.

## Rules

- Do: Accept a pasted code.
- Don't: Never clear the code on an error: let people fix one digit.
