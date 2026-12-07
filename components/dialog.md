# Dialog

Interrupts to ask for a decision or a short form. Also the confirm step before something is lost.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/dialog/. On the website it is the Framer component FerryDialog.

## Dialog

```html
<button class="ferry-btn ferry-btn--secondary" type="button" data-open="#dlg-1">Rename line</button>
<dialog class="ferry-dialog" id="dlg-1" aria-labelledby="dlg-1-t">
  <form method="dialog">
    <div class="ferry-dialog-body">
      <div class="ferry-dialog-head"><h2 id="dlg-1-t">Rename line</h2><button class="ferry-close" value="" aria-label="Close">×</button></div>
      <div class="ferry-field ferry-field--wide"><label class="ferry-field-label" for="dlg-1-n">Name</label><input class="ferry-input" id="dlg-1-n" value="Line 82"></div>
    </div>
    <div class="ferry-dialog-actions"><button class="ferry-btn ferry-btn--secondary" value="">Cancel</button><button class="ferry-btn" value="save">Save</button></div>
  </form>
</dialog>
```

## Confirm a destructive step

```html
<button class="ferry-btn ferry-btn--destructive" type="button" data-open="#dlg-2">Disconnect</button>
<dialog class="ferry-dialog" id="dlg-2" role="alertdialog" aria-labelledby="dlg-2-t" aria-describedby="dlg-2-d">
  <form method="dialog">
    <div class="ferry-dialog-body">
      <div class="ferry-dialog-head"><h2 id="dlg-2-t">Disconnect AVEVA PI?</h2></div>
      <p id="dlg-2-d">Ferry stops reading 1,240 tags from Ardleigh. The agents on Line 82 lose their live rates until you connect it again.</p>
    </div>
    <div class="ferry-dialog-actions"><button class="ferry-btn ferry-btn--secondary" value="" autofocus>Keep connected</button><button class="ferry-btn ferry-btn--destructive" value="go">Disconnect</button></div>
  </form>
</dialog>
```

## Specs

- Native `<dialog>`. 520px wide, white, 1px rule, radius 4px, the overlay shadow. Backdrop ink deep at 56%. Opens in 0.22s.
- Any button with `data-open="#id"` opens it; a click on the backdrop or Escape closes it.

## Accessibility

- Focus moves into the dialog and returns to the button when it closes.
- A confirm dialog is `role="alertdialog"` with focus on the safe choice.

## Rules

- Do: Title it with the question or the action.
- Do: Name the buttons after what they do: "Disconnect", "Keep connected".
- Don't: Never open a dialog from a dialog.
- Don't: Never use "OK" and "Cancel" in a confirm.
