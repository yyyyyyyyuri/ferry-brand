# Message thread

Messages between a person and an agent.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/message-thread/. On the website it is the Framer component MessageScroller.

## Thread

```html
<div class="ferry-thread" style="width:100%;max-width:560px">
  <div class="ferry-bubble"><span class="ferry-bubble-meta">Line agent · 10:07</span>What do you see on the rejected bottles?</div>
  <div class="ferry-bubble ferry-bubble--sent"><span class="ferry-bubble-meta">Operator · 10:07</span>Doubled labels.</div>
  <div class="ferry-bubble"><span class="ferry-bubble-meta">Line agent · 10:07</span>Doubled labels mean the pickup is taking two at once: glue build-up on the pallets. I have drafted a three-step recovery.</div>
</div>
```

## Specs

- Bubbles are 380px at most, white with a border, radius 4px, padding 12px 16px. Sent ones fill ink and sit right.
