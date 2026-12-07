# Agent trace

The line agent's log: what it saw, what it read and what it did, in time order.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/trace/. On the website it is the Framer component Trace.

## Trace

```html
<div class="ferry-trace" style="max-width:420px">
  <div class="ferry-trace-step"><span class="ferry-trace-time">10:07:00 · line agent</span>Monitoring Line 82: five machines, VW 0.5 L at 29,000 bph.</div>
  <div class="ferry-trace-step ferry-trace-step--event"><span class="ferry-trace-time">10:07:15</span><span class="ferry-trace-kind">Trigger</span><span class="ferry-trace-kind" style="color:var(--text-ink)">Line stop · Labeller</span></div>
  <div class="ferry-trace-call"><b>read</b> line_events · Labeller stop, reject bin</div>
  <div class="ferry-trace-step"><span class="ferry-trace-time">10:07:15 · line agent</span>Labeller stopped with bottles in the reject bin. Downstream will starve within seconds.</div>
  <div class="ferry-trace-call"><b>publish</b> operator screen · question</div>
</div>
```

## Specs

- Times and kinds in DM Mono 11px. Events hang off a 2px terracotta rule. Tool calls are mono with a small sage square.

## Rules

- Do: Show what the agent read before what it concluded.
- Don't: Never show raw JSON to an operator.
