# Chart

Bars and lines in the brand series order, with a legend or direct labels, a hover tooltip and a table view.

The HTML to build it with ferry.css and ferry.js. Read https://yyyyyyyyuri.github.io/ferry-brand/design.md first for how to set up a page. The live page is https://yyyyyyyyuri.github.io/ferry-brand/components/chart/. On the website it is the Framer component FerryChart and FerryChartKit.

## Grouped bars

```html
<div style="width:100%" data-chart='{"title":"Stops by machine, last 4 weeks","type":"bar","labels":["Wk 40","Wk 41","Wk 42","Wk 43"],"series":[{"name":"Labeller","values":[9,7,4,2]},{"name":"Filler","values":[3,4,3,2]},{"name":"Packer","values":[2,1,2,1]}],"xLabel":"Week"}'></div>
```

## Lines, labelled at the end

```html
<div style="width:100%" data-chart='{"title":"Rate against baseline","type":"line","labels":["06:00","08:00","10:00","12:00","14:00"],"series":[{"name":"Line 82","values":[98,101,72,99,100]},{"name":"Line 7","values":[95,96,97,99,98]}],"unit":"%","xLabel":"Time"}'></div>
```

## Up and down

```html
<div style="width:100%" data-chart='{"title":"Change in rate after the fix","type":"bar","signed":true,"labels":["Line 3","Line 7","Line 14","Line 82"],"series":[{"name":"Change","values":[4.2,-1.1,2.6,6.4]}],"unit":"%","xLabel":"Line"}'></div>
```

## Specs

- Series take the tokens `--chart-1` to `--chart-6` in order: sage, dusty blue, terracotta, stone, then the light steps.
- Write the data as JSON in `data-chart`: `type` bar or line, `labels`, `series`, optional `stacked`, `signed`, `unit`.

## Rules

- Do: One y axis. Start bars at zero.
- Do: Label up to three lines at their ends instead of a legend.
- Do: Always offer the table view.
- Don't: Never use a pie for more than six parts, or a radar for more than two series.
- Don't: Never use 3D, gradients or shadows.
