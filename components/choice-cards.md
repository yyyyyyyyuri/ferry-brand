# Choice cards

Large answers to one question, as the line agent asks the operator. From the product's questionnaire.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/choice-cards/. On the website it is the Framer component Questionnaire.

## Questionnaire

```html
<fieldset class="ferry-fieldset" style="width:100%">
  <legend>What do you see on the rejected bottles?</legend>
  <div class="ferry-choices">
    <label class="ferry-choice"><input type="radio" name="rej"><b>No labels</b><span>Bare bottles in the reject bin</span></label>
    <label class="ferry-choice"><input type="radio" name="rej" checked><b>Doubled labels</b><span>Two labels on one bottle</span></label>
    <label class="ferry-choice"><input type="radio" name="rej"><b>Labels falling off</b><span>Loose or peeling labels</span></label>
  </div>
</fieldset>
```

## Specs

- Paper card, 1px rule, radius 4px, padding 16px 18px. The title is Montagu Slab 18px; the hint Figtree 13px muted. Chosen draws a 2px ink edge.

## Rules

- Do: Ask one question per screen with two to four answers.
- Do: Write answers as what the person sees.
- Don't: Never add icons or pictures to the answers.
