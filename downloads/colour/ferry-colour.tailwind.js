// Ferry colours for tailwind.config.js. Generated from ferry-colour.tokens.json.
module.exports = {
  stone: {"50": "#FCFCF4", "100": "#F4F2EC", "200": "#ECE9E4", "300": "#D0CAC4", "400": "#B3AAA3", "500": "#98918C", "600": "#7D7875", "700": "#615E5E", "800": "#464547", "900": "#2B2C30", "950": "#101319"},
  sage: {"50": "#F8FAF7", "100": "#EFF3ED", "200": "#DEE6DB", "300": "#C6D2C1", "400": "#A9B9A2", "500": "#91A389", "600": "#748B6A", "700": "#5B6F53", "800": "#41503A", "900": "#2D3928", "950": "#1D241A"},
  terracotta: {"50": "#FBF8F6", "100": "#F6EEEA", "200": "#ECDDD5", "300": "#DCC5B7", "400": "#C8A692", "500": "#B78A71", "600": "#A46F51", "700": "#83583F", "800": "#5C3F2E", "900": "#3F2D22", "950": "#271C17"},
  dustyblue: {"50": "#F7F9FA", "100": "#ECF0F3", "200": "#DAE1E7", "300": "#BECBD5", "400": "#9DB0BE", "500": "#7E97A9", "600": "#617E94", "700": "#4C6475", "800": "#374753", "900": "#283239", "950": "#1A1F23"},

  // Semantic aliases. Prefer these in components.
  ferry: {
    'canvas': '#F4F2EC', // Page background. The dominant warm neutral.
    'surface-card': '#FFFFFF', // Card and panel surfaces. Pure white, no stroke, on the tinted canvas.
    'surface-paper': '#FCFCF4', // Quiet raised surface where pure white would be too hard.
    'surface-sand': '#E5DDD5', // Warm tinted band behind card modules.
    'ink': '#2B2C30', // Inverted band, footer, dark section ground.
    'ink-deep': '#101319', // Deepest band, code blocks, photographic ground.
    'text-ink': '#2B2C30', // All primary text.
    'text-muted': '#615E5E', // Standfirsts, captions, meta, nav links at rest.
    'disabled': '#98918C', // Disabled text and placeholders. Never real content.
    'text-on-dark': '#FCFCF4', // Text on surface/ink and surface/ink-deep.
    'rule': '#ECE9E4', // 1px hairlines: section rules, table rows, nav border.
    'border': '#D0CAC4', // Card borders, secondary button borders, image frames.
    'border-strong': '#B3AAA3', // Input borders, blockquote rules, corner ticks.
    'action': '#2B2C30', // Primary button fill at rest, with text/on-dark.
    'action-hover': '#5B6F53', // Primary button fill on hover and focus.
    'mark': '#5B6F53', // Text links, active nav underline, focus rings, checkbox fills.
    'mark-strong': '#41503A', // Pressed state and link hover.
    'brand-field': '#748B6A', // Large flat colour only: full-bleed bands, chart series 1. Never text.
    'mark-on-ink': '#A9B9A2', // The only Sage permitted as text on a dark ground.
    'mark-wash': '#EFF3ED', // Badge background, note callout, quiet tinted band.
    'mark-wash-border': '#DEE6DB', // Border on anything filled with mark/wash.
    'annotation': '#A46F51', // Section eyebrows, figure numbers, margin notes. 18px and above.
    'annotation-strong': '#83583F', // Annotation text at body size, and annotation link hover.
    'note-wash': '#F6EEEA', // Caveat callout background, figure caption strip.
    'data': '#617E94', // Chart series 3, diagram callout fills. Charts and diagrams only.
    'data-text': '#4C6475', // Axis labels, data values, legend text.
    'state-success': '#5B6F53', // Success message text and icon.
    'state-warning': '#83583F', // Warning message text and icon.
    'state-error': '#9B3A2A', // Form validation errors, destructive confirmation.
  },
}
