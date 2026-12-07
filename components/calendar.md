# Calendar

A month to pick a day from. Weeks start on Monday; today has a sage dot.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/calendar/. On the website it is the Framer component FerryCalendar.

## Calendar

```html
<div data-ferry-calendar data-value="2026-10-29"></div>
```

## Specs

- Days are 38px, radius 4px. Selected fills ink. Days outside the month are stone 500.
- Arrow keys move by a day or a week, Page Up and Page Down by a month, Home and End to the week's ends.

## Rules

- Do: Start weeks on Monday.
- Don't: Never show a calendar for a date years away: use a field.
