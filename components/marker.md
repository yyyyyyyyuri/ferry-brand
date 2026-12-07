# Marker

A small mono status with a dot: live, stopped, or a note. Also a labelled divider.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/marker/.

## Markers

```html
<span class="ferry-marker ferry-marker--live">Running</span>
<span class="ferry-marker ferry-marker--stopped">Labeller stopped</span>
<span class="ferry-marker ferry-marker--note">Fig. 3</span>
```

## Divider

```html
<div class="ferry-marker ferry-marker--divider" style="width:100%">Shift B · 14:00</div>
```

## Specs

- 6px dot, Label SM. Live pulses sage every 1.8s. Stopped is signal red.
