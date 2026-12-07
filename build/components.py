"""Every component: live demo, code, states, rules. Rendered as a page and as markdown for agents."""
from kit import *

ARROW = ""


def S(t, html, note="", layout="", ground="", md=True, **kw):
    return dict(t=t, html=html, note=note, layout=layout, ground=ground, md=md, kw=kw)


def comp(slug, title, cat, summary, sections, framer=None, notes=(), states=(), a11y=(), do=(), dont=(), related=(), kw=""):
    COMPONENTS.append(dict(slug=slug, title=title, cat=cat, summary=summary, sections=sections, framer=framer, notes=list(notes), states=list(states), a11y=list(a11y), do=list(do), dont=list(dont), related=list(related), kw=kw))


# ================================================================ FOUNDATIONS
comp("state-rules", "State rules", "Foundations",
     "How rest, hover, focus, selected, invalid and disabled look on every control, so a new control can be drawn the same way.",
     [S("Every state on one control", """
<button class="ferry-btn" type="button">Rest</button>
<button class="ferry-btn" type="button" style="background:var(--btn-bg-hover);color:var(--btn-fg-hover)">Hover</button>
<button class="ferry-btn" type="button" style="outline:2px solid var(--mark);outline-offset:2px">Focus</button>
<button class="ferry-btn" type="button" disabled>Disabled</button>""", "Hover swaps the fill; it never moves, glows or grows. Focus adds the 2px mark ring outside the control, 2px away."),
      S("Fields", """
<input class="ferry-input" placeholder="Rest">
<input class="ferry-input" placeholder="Focus" style="border-color:var(--mark-field);box-shadow:0 0 0 1px var(--mark-field)">
<input class="ferry-input" value="29,000 bph" aria-invalid="true">
<input class="ferry-input" value="Line 82" disabled>""", "Fields focus inside their own border: the border turns sage and doubles with a 1px ring. Invalid turns it signal red. Disabled fills stone 200."),
      S("Selected", """
<div class="ferry-chips" data-single>
  <button class="ferry-chip" type="button" aria-pressed="true">Shift A</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Shift B</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Shift C</button>
</div>
<label class="ferry-check"><input type="checkbox" checked> Selected</label>
<button class="ferry-toggle" type="button" aria-pressed="true">Toggled on</button>""", "Selected is a fill: ink for chips and tabs, sage for checks, radios and switches, sage wash for a toggle.")],
     states=["<b>Rest</b>: the quietest version. Most of a screen is at rest.",
             "<b>Hover</b>: a fill change in 120ms. Primary goes from ink to sage 400 with sage 900 text. Secondary steps from half to full stone 200. Text actions darken.",
             "<b>Focus visible</b>: <code>outline: 2px solid var(--mark); outline-offset: 2px</code> on buttons, chips, links and tabs. Fields use their sage border and 1px ring instead.",
             "<b>Selected</b>: ink fill for chips, tabs and pagination; sage fill for checkbox, radio and switch.",
             "<b>Invalid</b>: signal red border <code>#9B3A2A</code> and a message under the field with a 6px red dot. Never red text in the field.",
             "<b>Disabled</b>: stone 200 fill <code>#ECE9E4</code>, stone 500 text <code>#98918C</code>, no pointer. Prefer hiding an action the user can never take."],
     do=["Show focus only on keyboard focus (<code>:focus-visible</code>).", "Keep the hit area the same in every state.", "Say why something is disabled, next to it."],
     dont=["Never add a shadow, scale or glow on hover.", "Never use colour alone for invalid: always add the message.", "Never remove the focus ring."],
     related=["button", "field", "chip"])

# ================================================================ ACTIONS
comp("button", "Button", "Actions",
     "Starts an action. Square-cornered, with the label in DM Mono capitals. Ported from the website's Button component.",
     [S("Types", """
<button class="ferry-btn" type="button">Talk to us</button>
<button class="ferry-btn ferry-btn--secondary" type="button">See how we work</button>
<a class="ferry-btn ferry-btn--tertiary" href="#">Read our research</a>
<a class="ferry-btn ferry-btn--icon" href="#">Explore the platform</a>""", "Primary is ink, secondary is a half stone 200 fill, tertiary is terracotta text with an 11 by 8 arrow, icon is a paper pill with a sage arrow badge."),
      S("On ink", """
<button class="ferry-btn" type="button">Talk to us</button>
<button class="ferry-btn ferry-btn--secondary" type="button">See how we work</button>
<a class="ferry-btn ferry-btn--tertiary" href="#">Read our research</a>""", "On ink, primary turns paper. Hover is sage 400 on every ground.", ground="on-ink"),
      S("On sage", """
<button class="ferry-btn" type="button">Talk to us</button>
<button class="ferry-btn ferry-btn--secondary" type="button">See how we work</button>""", "The CTA band and footer are sage. Primary stays ink and hovers to sage 800.", ground="on-sage"),
      S("Destructive, small, loading and disabled", """
<button class="ferry-btn ferry-btn--destructive" type="button">Remove site</button>
<button class="ferry-btn ferry-btn--sm" type="button">Save</button>
<button class="ferry-btn" type="button" aria-busy="true" aria-disabled="true">Sending</button>
<button class="ferry-btn" type="button" disabled>Talk to us</button>""", "Destructive is signal red, for the confirm step only. Small is for toolbars and tables.")],
     framer="Button (Type: Primary, Secondary, Tertiary, Icon · Ground: Light, Dark, Sage)",
     notes=["Padding 15px 24px 14px, radius 4px. Label DM Mono 500, 14px on a 13px line, 0.6px tracking, capitals.",
            "Light primary <code>#2B2C30</code> on <code>#FCFCF4</code>, hover <code>#A9B9A2</code> with <code>#2D3928</code> text. Secondary <code>rgba(236,233,228,.5)</code> with <code>#615E5E</code>, hover <code>#ECE9E4</code> with ink.",
            "Tertiary <code>#83583F</code>, hover <code>#5C3F2E</code>, arrow 11×8 with a 10px gap. Icon is a pill: padding 8px 12px 9px 16px, 12px label, 24px badge <code>#91A389</code> that hovers to <code>#5B6F53</code>.",
            "Colours change in 120ms. A link that looks like a button is an <code>&lt;a class=\"ferry-btn\"&gt;</code>."],
     states=["Hover: fill change only.", "Focus: 2px mark ring, 2px offset.", "Loading: <code>aria-busy=\"true\"</code> adds a spinner; also set <code>aria-disabled</code> and keep the label, or change it to say what is happening.", "Disabled: stone 200 with stone 500 text."],
     do=["One primary button per view. Everything else is secondary or tertiary.", "Name the action in sentence case words set in capitals: \"Talk to us\", \"Read our research\".", "Use the icon type for the one forward link in a hero or a card."],
     dont=["Never round the corners of primary or secondary. Only the icon type is a pill.", "Never use \"Learn more\", \"Click here\" or \"Submit\".", "Never put two primary buttons side by side."],
     related=["button-group", "text-link", "toggle"])

comp("button-group", "Button group", "Actions",
     "A row of related buttons in one shared border, for switching a view or a range.",
     [S("View switch", """
<div class="ferry-btn-group" role="group" aria-label="Range" data-single>
  <button type="button" aria-pressed="true">Shift</button>
  <button type="button" aria-pressed="false">Day</button>
  <button type="button" aria-pressed="false">Week</button>
</div>"""),
      S("Actions", """
<div class="ferry-btn-group" role="group" aria-label="Export">
  <button type="button">CSV</button>
  <button type="button">PDF</button>
  <button type="button">Copy link</button>
</div>""")],
     notes=["Items use the button padding, 15px 24px 14px, with one 1px <code>--border</code> around the group and hairlines between items.", "The pressed item fills ink. Add <code>data-single</code> to the group to make it a single choice."],
     do=["Use for two to five choices of the same kind.", "Keep labels the same length where you can."],
     dont=["Never mix a primary button into a group.", "Never use a group for navigation between pages: use tabs."],
     related=["tabs", "toggle", "chip"])

comp("toggle", "Toggle", "Actions",
     "A button that stays on or off, such as showing a layer on a chart or pinning a line.",
     [S("Toggle", """
<button class="ferry-toggle" type="button" aria-pressed="true">Show targets</button>
<button class="ferry-toggle" type="button" aria-pressed="false">Show alarms</button>
<button class="ferry-toggle" type="button" disabled>Show forecast</button>""")],
     notes=["Border <code>#D0CAC4</code>, radius 4px, padding 10px 14px 9px. On fills the sage wash <code>#EFF3ED</code> with a sage 400 border and sage 800 text."],
     a11y=["Use <code>aria-pressed</code>. The label stays the same in both states; never change \"Show\" to \"Hide\"."],
     do=["Use for a setting that changes the view in place."], dont=["Never use a toggle for a setting that saves: use a switch."],
     related=["switch", "button-group"])

comp("text-link", "Text link", "Actions",
     "Links inside running text, in the mark colour with a 1px underline.",
     [S("In a sentence", """
<p class="ferry-body">Ferry reads the plant the way an engineer would. Read <a class="ferry-link" href="#">how we work with your team</a> before the first site visit.</p>"""),
      S("Text action", """
<a class="ferry-btn ferry-btn--tertiary" href="#">Explore</a>
<a class="ferry-btn ferry-btn--tertiary" href="#">Read the case study</a>""", "At the foot of a card or section, use the tertiary button, not a text link.")],
     notes=["<code>.ferry-link</code>: <code>--mark</code>, underline 1px, 3px offset. Hover darkens to <code>--mark-strong</code>.", "On ink the mark is sage 400, the only sage allowed as text on a dark ground."],
     do=["Link the words that say where it goes.", "Open in a new tab only for files and other sites, and say so."],
     dont=["Never link \"here\".", "Never colour text sage unless it is a link."],
     related=["button"])

comp("chip", "Chip", "Actions",
     "Filter chips: small mono choices with a dot, used above lists, maps and charts. From the website's FilterChips.",
     [S("Filter chips, one choice", """
<div class="ferry-chips" role="group" aria-label="Industry" data-single>
  <button class="ferry-chip" type="button" aria-pressed="true">All</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Food and drink</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Chemicals</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Packaging</button>
</div>"""),
      S("Several choices", """
<div class="ferry-chips" role="group" aria-label="Lines">
  <button class="ferry-chip" type="button" aria-pressed="true">Line 3</button>
  <button class="ferry-chip" type="button" aria-pressed="true">Line 7</button>
  <button class="ferry-chip" type="button" aria-pressed="false">Line 14</button>
  <button class="ferry-chip" type="button" disabled>Line 21</button>
</div>"""),
      S("Outline and plain", """
<div class="ferry-chips">
  <button class="ferry-chip ferry-chip--outline" type="button" aria-pressed="false">Outline</button>
  <button class="ferry-chip ferry-chip--plain" type="button" aria-pressed="false">No dot</button>
</div>""")],
     framer="FilterChips",
     notes=["Fill <code>rgba(236,233,228,.5)</code>, padding 10px 14px 9px, radius 4px, gap 8px. The 8px dot is paper with a stone 400 ring; selected fills ink and turns the dot sage 400.", "Label DM Mono 500 14px on 13px, 0.6px tracking, capitals, muted."],
     a11y=["Each chip is a <code>&lt;button aria-pressed&gt;</code> in a labelled group."],
     do=["Put \"All\" first when the chips filter a list."], dont=["Never wrap chips onto more than two lines: use a select."],
     related=["toggle", "tabs", "pagination"])

# ================================================================ FORMS
comp("field", "Input and field", "Forms",
     "A text input with its label, help and error. The field is the unit: label, control and message, 8px apart.",
     [S("Field", """
<div class="ferry-field">
  <label class="ferry-field-label" for="f-site">Site name</label>
  <input class="ferry-input" id="f-site" placeholder="Ardleigh">
  <p class="ferry-help">As it appears on the site's permits.</p>
</div>"""),
      S("Optional, invalid, disabled and read-only", """
<div class="ferry-field">
  <label class="ferry-field-label" for="f-ph">Phone <small>Optional</small></label>
  <input class="ferry-input" id="f-ph" type="tel" placeholder="+44 20 0000 0000">
</div>
<div class="ferry-field">
  <label class="ferry-field-label" for="f-rate">Target rate</label>
  <input class="ferry-input" id="f-rate" value="290000" aria-invalid="true" aria-describedby="f-rate-e">
  <p class="ferry-error" id="f-rate-e">Above the line's rated 32,000 bph.</p>
</div>
<div class="ferry-field">
  <label class="ferry-field-label" for="f-ln">Line</label>
  <input class="ferry-input" id="f-ln" value="Line 82" disabled>
</div>
<div class="ferry-field">
  <label class="ferry-field-label" for="f-ro">Site ID</label>
  <input class="ferry-input" id="f-ro" value="ARD-03" readonly>
</div>""", layout="", ground="")],
     framer="FerryUI Field",
     notes=["Input: 48px tall, padding 0 16px, white, 1px <code>#B3AAA3</code>, radius 4px, Figtree 16px on 1.4 with 0.01em tracking. Placeholder <code>#98918C</code>.",
            "Hover turns the border ink. Focus turns it sage <code>#5B6F53</code> with a 1px ring. Error <code>#9B3A2A</code>. Disabled <code>#ECE9E4</code> with <code>#98918C</code> text.",
            "Label is DM Mono 500 12px capitals. Help is Figtree 14px muted. Error is a 6px red dot and red text."],
     a11y=["Every input has a <code>&lt;label for&gt;</code>. Placeholder is an example, never the label.", "Tie help and error to the input with <code>aria-describedby</code>; set <code>aria-invalid</code>."],
     do=["Write the error as what to do: \"Enter a rate up to 32,000 bph\".", "Mark the optional fields, not the required ones."],
     dont=["Never disable the submit button to show a field is missing. Show the error on submit.", "Never put the unit in the placeholder only."],
     related=["textarea", "select", "combobox", "state-rules"])

comp("textarea", "Textarea", "Forms", "Several lines of text, such as a note on a shift handover.",
     [S("Textarea", """
<div class="ferry-field">
  <label class="ferry-field-label" for="f-note">Handover note</label>
  <textarea class="ferry-textarea" id="f-note" placeholder="What the next shift needs to know"></textarea>
  <div class="ferry-count-row"><p class="ferry-help">Shown to Shift B at 14:00.</p><p class="ferry-help">0 / 500</p></div>
</div>""")],
     notes=["140px tall, padding 12px 16px, resizes vertically. Same border, focus and error as the input."],
     do=["Show a character count only when there is a limit."], dont=["Never use a textarea for a single value."], related=["field"])

comp("select", "Select", "Forms", "One choice from a short fixed list, using the browser's own menu.",
     [S("Select", """
<div class="ferry-field">
  <label class="ferry-field-label" for="f-shift">Shift</label>
  <select class="ferry-select" id="f-shift">
    <option>Shift A · 06:00 to 14:00</option>
    <option>Shift B · 14:00 to 22:00</option>
    <option>Shift C · 22:00 to 06:00</option>
  </select>
</div>""")],
     notes=["The native <code>&lt;select&gt;</code> with the field styling and a 10 by 6 chevron in stone 500."],
     do=["Use for up to about ten options.", "Use a combobox when people would rather type."], dont=["Never use a select for two options: use radios or a button group."],
     related=["combobox", "radio"])

comp("checkbox", "Checkbox", "Forms", "On or off for one item, or several items from a list.",
     [S("Group", """
<fieldset class="ferry-fieldset">
  <legend>Notify me when</legend>
  <label class="ferry-check"><input type="checkbox" checked> A line stops</label>
  <label class="ferry-check"><input type="checkbox"> A plan changes<small>Includes schedule changes from the ERP.</small></label>
  <label class="ferry-check"><input type="checkbox" disabled> A shift is handed over</label>
</fieldset>"""),
      S("Indeterminate and invalid", """
<label class="ferry-check"><input type="checkbox" id="cb-ind"> All lines</label>
<label class="ferry-check"><input type="checkbox" aria-invalid="true"> I have read the site safety rules</label>
<script>document.getElementById('cb-ind').indeterminate = true</script>""")],
     notes=["18px box, radius 4px, 12px gap to the label. Checked fills sage <code>#5B6F53</code> with a paper tick."],
     a11y=["The whole label is the hit area. Group with <code>&lt;fieldset&gt;</code> and <code>&lt;legend&gt;</code>."],
     do=["Phrase each option positively."], dont=["Never use a checkbox to start an action: use a button."], related=["radio", "switch"])

comp("radio", "Radio", "Forms", "One choice from a few visible options.",
     [S("Radio group", """
<fieldset class="ferry-fieldset">
  <legend>Deployment stage</legend>
  <label class="ferry-check"><input type="radio" name="stage" checked> Proof of Concept<small>One line, six weeks.</small></label>
  <label class="ferry-check"><input type="radio" name="stage"> Deployment<small>Every line on the site.</small></label>
</fieldset>""")],
     notes=["18px circle. Selected shows a 4px sage ring around the field colour."],
     do=["Pick a sensible default.", "Use for two to five options."], dont=["Never use a single radio."], related=["checkbox", "choice-cards", "select"])

comp("switch", "Switch", "Forms", "A setting that takes effect at once.",
     [S("Switch", """
<label class="ferry-switch"><input type="checkbox" role="switch" checked> Autonomous operations on Line 82</label>
<label class="ferry-switch"><input type="checkbox" role="switch"> Email the shift summary</label>
<label class="ferry-switch"><input type="checkbox" role="switch" disabled> Write back to the ERP</label>""", layout="col")],
     notes=["Track 40×24 with 3px padding, off fill <code>#B3AAA3</code>, 18px white knob. On fills sage and slides the knob 16px in 0.22s."],
     a11y=["A checkbox with <code>role=\"switch\"</code> inside its label."],
     do=["Label the setting, not the state."], dont=["Never use a switch inside a form that needs a Save button: use a checkbox."], related=["checkbox", "toggle"])

comp("choice-cards", "Choice cards", "Forms", "Large answers to one question, as the line agent asks the operator. From the product's questionnaire.",
     [S("Questionnaire", """
<fieldset class="ferry-fieldset" style="width:100%">
  <legend>What do you see on the rejected bottles?</legend>
  <div class="ferry-choices">
    <label class="ferry-choice"><input type="radio" name="rej"><b>No labels</b><span>Bare bottles in the reject bin</span></label>
    <label class="ferry-choice"><input type="radio" name="rej" checked><b>Doubled labels</b><span>Two labels on one bottle</span></label>
    <label class="ferry-choice"><input type="radio" name="rej"><b>Labels falling off</b><span>Loose or peeling labels</span></label>
  </div>
</fieldset>""")],
     framer="Questionnaire",
     notes=["Paper card, 1px rule, radius 4px, padding 16px 18px. The title is Montagu Slab 18px; the hint Figtree 13px muted. Chosen draws a 2px ink edge."],
     do=["Ask one question per screen with two to four answers.", "Write answers as what the person sees."], dont=["Never add icons or pictures to the answers."], related=["radio", "trace"])

comp("slider", "Slider", "Forms", "A value on a range, where the exact figure matters less than the position.",
     [S("Slider", """
<div class="ferry-field">
  <label class="ferry-field-label" for="sl-rate">Restart rate <output for="sl-rate" style="float:right;color:var(--text-muted)"></output></label>
  <input class="ferry-slider" id="sl-rate" type="range" min="20000" max="32000" step="500" value="27500" data-unit=" bph">
</div>""")],
     notes=["4px track in <code>--border</code>, filled to the value in sage. 18px thumb with a sage edge. Show the value beside the label in mono."],
     do=["Always show the value.", "Offer a field instead when the exact number matters."], dont=["Never use a slider without visible limits."], related=["field", "progress"])

comp("input-otp", "Input OTP", "Forms", "A one-time code, one digit per slot. Typing moves on, backspace moves back, and paste fills every slot.",
     [S("Code", """
<div class="ferry-field">
  <span class="ferry-field-label">Code from your authenticator</span>
  <div class="ferry-otp" data-code="290000">
    <input aria-label="Digit 1"><input aria-label="Digit 2"><input aria-label="Digit 3"><input aria-label="Digit 4"><input aria-label="Digit 5"><input aria-label="Digit 6">
  </div>
  <p class="ferry-help">Try 290000.</p>
</div>""")],
     framer="FerryInputOTP",
     notes=["Slots 48×56, DM Mono 22px. With <code>data-code</code> the slots turn sage when right and red when wrong; without it, sage when full."],
     do=["Accept a pasted code."], dont=["Never clear the code on an error: let people fix one digit."], related=["field"])

comp("combobox", "Combobox", "Forms", "Pick one or several values from a long list by typing.",
     [S("One value", """
<div class="ferry-field">
  <label class="ferry-field-label" for="cb-site">Site</label>
  <div class="ferry-anchor ferry-combobox" data-options='["Ardleigh","Bristol","Coventry","Doncaster","Ellesmere Port","Felixstowe","Grimsby","Hull"]'>
    <input class="ferry-input" id="cb-site" placeholder="Type a site" autocomplete="off">
    <div class="ferry-listbox" role="listbox" hidden></div>
  </div>
</div>"""),
      S("Several values", """
<div class="ferry-field">
  <label class="ferry-field-label" for="cb-sys">Systems to connect</label>
  <div class="ferry-anchor ferry-combobox" data-multiple data-options='["SAP S/4HANA","Siemens WinCC","AVEVA PI","Rockwell FactoryTalk","Maximo","SharePoint","Excel on a shared drive"]'>
    <input class="ferry-input" id="cb-sys" placeholder="Type a system" autocomplete="off">
    <div class="ferry-listbox" role="listbox" hidden></div>
    <div class="ferry-tags"></div>
  </div>
</div>""")],
     framer="FerryCombobox",
     notes=["The list is an overlay: white, the overlay shadow, 6px padding, 40px options. Arrow keys move, Enter picks, Escape closes.", "Options come from <code>data-options</code>; add <code>data-multiple</code> for several values, shown as chips that remove on click."],
     a11y=["The input is <code>role=\"combobox\"</code> with <code>aria-expanded</code>, <code>aria-controls</code> and <code>aria-activedescendant</code>."],
     do=["Say what is missing when nothing matches."], dont=["Never use for fewer than eight options: use a select."], related=["select", "dropdown-menu"])

comp("calendar", "Calendar", "Forms", "A month to pick a day from. Weeks start on Monday; today has a sage dot.",
     [S("Calendar", """<div data-ferry-calendar data-value="2026-10-29"></div>""")],
     framer="FerryCalendar",
     notes=["Days are 38px, radius 4px. Selected fills ink. Days outside the month are stone 500.", "Arrow keys move by a day or a week, Page Up and Page Down by a month, Home and End to the week's ends."],
     do=["Start weeks on Monday."], dont=["Never show a calendar for a date years away: use a field."], related=["date-picker"])

comp("date-picker", "Date picker", "Forms", "A field that opens a calendar. It shows \"29 Oct 2026\" and sends the ISO date.",
     [S("Date picker", """
<div class="ferry-field">
  <label class="ferry-field-label" for="dp-start">Start of the Proof of Concept</label>
  <div class="ferry-anchor" data-ferry-datepicker>
    <input class="ferry-input" id="dp-start" placeholder="29 Oct 2026" readonly style="border-style:solid;cursor:pointer">
    <input type="hidden" name="start" value="2026-10-29">
  </div>
</div>""")],
     framer="FerryDatePicker",
     notes=["Dates are written day, short month, year: \"29 Oct 2026\". Never 10/29/2026. The hidden input posts <code>2026-10-29</code>."],
     related=["calendar", "field"])

# ================================================================ FEEDBACK
comp("alert", "Alert", "Feedback", "A message in the page about the page: a notice, a success, a warning or an error.",
     [S("Tones", """
<div class="ferry-alert ferry-alert--info" role="status"><div><span class="ferry-alert-title">Data</span><p>Line 14 reports every 15 minutes, so its rates lag the others.</p></div></div>
<div class="ferry-alert ferry-alert--success" role="status"><div><span class="ferry-alert-title">Connected</span><p>AVEVA PI is reading 1,240 tags from Ardleigh.</p></div></div>
<div class="ferry-alert ferry-alert--warning" role="status"><div><span class="ferry-alert-title">Check</span><p>Two drawings disagree with the plant as built. Ferry used the newer one.</p></div></div>
<div class="ferry-alert ferry-alert--error" role="alert"><div><span class="ferry-alert-title">Not connected</span><p>The ERP refused the key. Ask your administrator for a new one.</p></div><button class="ferry-btn ferry-btn--tertiary" type="button">Retry</button></div>""", layout="col")],
     notes=["White, 1px border, radius 4px, padding 16px 20px, 12px gap. An 8px dot marks the tone: dusty blue, sage, terracotta or signal red, each with its own wash."],
     do=["Lead with what happened, then what to do."], dont=["Never stack more than two alerts.", "Never use an alert for something that just happened: use a toast."], related=["toast", "empty-state"])

comp("toast", "Toast", "Feedback", "A short note about something that just happened. Bottom right, gone after 5 seconds, paused while hovered.",
     [S("Toasts", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-toast='{"title":"Plan saved","text":"Shift B sees it at 14:00."}'>Neutral</button>
<button class="ferry-btn ferry-btn--secondary" type="button" data-toast='{"title":"Line 82 back at 29,000 bph","tone":"success"}'>Success</button>
<button class="ferry-btn ferry-btn--secondary" type="button" data-toast='{"title":"Could not reach the historian","text":"Ferry will try again in 1 minute.","tone":"error","action":"Retry"}'>Error with action</button>""")],
     framer="FerryToast",
     notes=["Call <code>Ferry.toast({ title, text, tone, action, onAction })</code>, or put the same JSON in <code>data-toast</code> on a button. Tones: neutral, success, error."],
     a11y=["Toasts are announced from a polite live region. Anything that needs an answer goes in a dialog instead."],
     do=["Say what happened in under eight words."], dont=["Never put the only copy of important information in a toast."], related=["alert", "dialog"])

comp("progress", "Progress", "Feedback", "How far a known job has got.",
     [S("Progress", """
<div class="ferry-progress" role="progressbar" aria-valuenow="25" aria-valuemin="0" aria-valuemax="100" aria-label="Reading drawings">
  <div class="ferry-progress-head"><span>Reading drawings</span><span>25%</span></div>
  <div class="ferry-progress-track"><div class="ferry-progress-bar" style="--value:25%"></div></div>
</div>
<div class="ferry-progress" role="progressbar" aria-valuenow="75" aria-valuemin="0" aria-valuemax="100" aria-label="Matching tags">
  <div class="ferry-progress-head"><span>Matching tags</span><span>75%</span></div>
  <div class="ferry-progress-track"><div class="ferry-progress-bar" style="--value:75%"></div></div>
</div>""", layout="col")],
     notes=["320px wide. Mono label and value, 6px track <code>#ECE9E4</code> with radius 3px, sage bar. Set <code>--value</code>."],
     related=["spinner", "skeleton"])

comp("spinner", "Spinner", "Feedback", "Work of unknown length, under a few seconds.",
     [S("Spinner", """
<span class="ferry-spinner" role="status" aria-label="Loading"></span>
<span class="ferry-marker"><span class="ferry-spinner ferry-spinner--sm" aria-hidden="true"></span>Reading the Labeller stop</span>""")],
     notes=["24px, 2px stone track, a sage quarter turning every 0.8s."],
     do=["Say what is happening next to it."], dont=["Never show a spinner for longer than a few seconds: show progress or a skeleton."], related=["progress", "skeleton"])

comp("skeleton", "Skeleton", "Feedback", "Placeholder blocks in the shape of the content while it loads.",
     [S("Skeleton", """
<div style="display:grid;gap:10px;width:100%;max-width:420px">
  <span class="ferry-skeleton" style="width:40%;height:16px"></span>
  <span class="ferry-skeleton" style="width:100%"></span>
  <span class="ferry-skeleton" style="width:92%"></span>
  <span class="ferry-skeleton" style="width:64%"></span>
</div>""")],
     notes=["Fill <code>#D0CAC4</code>, radius 4px, 12px lines, a gentle pulse every 1.6s."],
     related=["spinner"])

comp("empty-state", "Empty state", "Feedback", "What a view shows when there is nothing in it yet, and what to do next.",
     [S("Empty state", """
<div class="ferry-empty" style="width:100%">
  <h3>No stops on Line 82 this shift</h3>
  <p>All five machines have run since 06:00. Stops will appear here with the agent's reading of each one.</p>
  <button class="ferry-btn ferry-btn--secondary" type="button">See last shift</button>
</div>"""),
      S("On graph paper", """
<div class="ferry-empty ferry-empty--grid" style="width:100%">
  <h3>Connect a system to start</h3>
  <p>Ferry needs read access to one system, such as the historian, to show the first line.</p>
  <button class="ferry-btn" type="button">Connect a system</button>
</div>""")],
     notes=["1px dashed <code>#D0CAC4</code>, radius 4px, padding 40px, 16px gap. Title Montagu Slab 600 18px."],
     do=["Say why it is empty and give one action."], dont=["Never use an illustration in an empty state inside the product."], related=["alert"])

comp("flag", "Flag", "Feedback", "\"Copy to come\": a loud marker for unfinished copy in drafts. Never ships.",
     [S("Flag", """<span class="ferry-flag">Copy to come</span>""")],
     framer="CopyFlag (Ferry.tsx)",
     notes=["<code>#FFD60A</code>, radius 3px, padding 6px 10px 5px, a 6px ink dot, DM Mono 11px. It is the only yellow in the system, so a reviewer can find it."],
     dont=["Never publish a page with a flag on it."])

# ================================================================ OVERLAYS
comp("dialog", "Dialog", "Overlays", "Interrupts to ask for a decision or a short form. Also the confirm step before something is lost.",
     [S("Dialog", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-open="#dlg-1">Rename line</button>
<dialog class="ferry-dialog" id="dlg-1" aria-labelledby="dlg-1-t">
  <form method="dialog">
    <div class="ferry-dialog-body">
      <div class="ferry-dialog-head"><h2 id="dlg-1-t">Rename line</h2><button class="ferry-close" value="" aria-label="Close">×</button></div>
      <div class="ferry-field ferry-field--wide"><label class="ferry-field-label" for="dlg-1-n">Name</label><input class="ferry-input" id="dlg-1-n" value="Line 82"></div>
    </div>
    <div class="ferry-dialog-actions"><button class="ferry-btn ferry-btn--secondary" value="">Cancel</button><button class="ferry-btn" value="save">Save</button></div>
  </form>
</dialog>"""),
      S("Confirm a destructive step", """
<button class="ferry-btn ferry-btn--destructive" type="button" data-open="#dlg-2">Disconnect</button>
<dialog class="ferry-dialog" id="dlg-2" role="alertdialog" aria-labelledby="dlg-2-t" aria-describedby="dlg-2-d">
  <form method="dialog">
    <div class="ferry-dialog-body">
      <div class="ferry-dialog-head"><h2 id="dlg-2-t">Disconnect AVEVA PI?</h2></div>
      <p id="dlg-2-d">Ferry stops reading 1,240 tags from Ardleigh. The agents on Line 82 lose their live rates until you connect it again.</p>
    </div>
    <div class="ferry-dialog-actions"><button class="ferry-btn ferry-btn--secondary" value="" autofocus>Keep connected</button><button class="ferry-btn ferry-btn--destructive" value="go">Disconnect</button></div>
  </form>
</dialog>""")],
     framer="FerryDialog",
     notes=["Native <code>&lt;dialog&gt;</code>. 520px wide, white, 1px rule, radius 4px, the overlay shadow. Backdrop ink deep at 56%. Opens in 0.22s.", "Any button with <code>data-open=\"#id\"</code> opens it; a click on the backdrop or Escape closes it."],
     a11y=["Focus moves into the dialog and returns to the button when it closes.", "A confirm dialog is <code>role=\"alertdialog\"</code> with focus on the safe choice."],
     do=["Title it with the question or the action.", "Name the buttons after what they do: \"Disconnect\", \"Keep connected\"."], dont=["Never open a dialog from a dialog.", "Never use \"OK\" and \"Cancel\" in a confirm."], related=["sheet", "popover"])

comp("sheet", "Sheet", "Overlays", "A panel from the right edge for detail or a longer form, while the page stays in view.",
     [S("Sheet", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-open="#sh-1">Open Labeller</button>
<dialog class="ferry-sheet" id="sh-1" aria-labelledby="sh-1-t">
  <div class="ferry-dialog-body">
    <div class="ferry-dialog-head"><div><span class="ferry-marker ferry-marker--stopped">Stopped · 0:15</span><h2 id="sh-1-t" style="margin-top:8px">1110 Labeller</h2></div><button class="ferry-close" type="button" data-close aria-label="Close">×</button></div>
    <p>Stopped with bottles in the reject bin. Downstream will starve within seconds.</p>
    <div class="ferry-metrics"><div class="ferry-metric"><span class="ferry-metric-name">Rate</span><span class="ferry-metric-value">0<small>bph</small></span></div><div class="ferry-metric"><span class="ferry-metric-name">Baseline</span><span class="ferry-metric-value">29,000<small>bph</small></span></div></div>
  </div>
  <div class="ferry-dialog-actions"><button class="ferry-btn" type="button" data-close>Ask the operator</button></div>
</dialog>""")],
     framer="FerrySheet",
     notes=["440px wide, full height, slides in from the right. On a phone it takes the whole width."],
     related=["dialog"])

comp("popover", "Popover", "Overlays", "Extra detail or a small form anchored to its trigger.",
     [S("Popover", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-popover="#pop-1" aria-expanded="false">Baseline</button>
<div class="ferry-popover" id="pop-1" hidden>
  <p class="ferry-label-sm" style="margin:0 0 6px">Baseline</p>
  <p class="ferry-small" style="margin:0">29,000 bph, the median of the last 20 clean shifts on Line 82.</p>
</div>""")],
     framer="FerryPopover",
     notes=["White, 1px rule, radius 4px, padding 16px, the overlay shadow. Opens below the trigger and flips above near the bottom of the screen."],
     related=["tooltip", "dropdown-menu"])

comp("tooltip", "Tooltip", "Overlays", "A short label for a control that has no visible text, or a definition.",
     [S("Tooltip", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-tooltip="Bottles per hour">bph</button>
<span class="ferry-small" tabindex="0" data-tooltip="Overall equipment effectiveness" style="text-decoration:underline dotted;text-underline-offset:3px">OEE</span>""")],
     framer="FerryTooltip",
     notes=["Ink with paper text (paper with ink text on dark), radius 4px, 13px, shows after 300ms. Put the text in <code>data-tooltip</code>; <code>data-side</code> picks top, right, bottom or left."],
     dont=["Never put anything interactive or essential in a tooltip."], related=["popover"])

comp("dropdown-menu", "Dropdown menu", "Overlays", "A list of actions behind a button.",
     [S("Menu", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-menu="#menu-1" aria-haspopup="menu" aria-expanded="false">Line 82</button>
<div class="ferry-menu" id="menu-1" role="menu" hidden>
  <div class="ferry-menu-label">Line 82</div>
  <button class="ferry-menu-item" role="menuitem" type="button">Open trace <span class="ferry-kbd ferry-kbd--key">T</span></button>
  <button class="ferry-menu-item" role="menuitem" type="button">Compare with Line 7</button>
  <button class="ferry-menu-item" role="menuitemcheckbox" aria-checked="true" type="button">Pin to overview</button>
  <div class="ferry-menu-sep" role="separator"></div>
  <button class="ferry-menu-item" role="menuitem" aria-disabled="true" type="button">Export shift (no data yet)</button>
  <button class="ferry-menu-item ferry-menu-item--danger" role="menuitem" type="button" data-toast='{"title":"Line 82 removed","action":"Undo"}'>Remove line</button>
</div>""")],
     framer="FerryDropdownMenu (items: --- for a separator, ! for destructive, Label | /path for a link)",
     notes=["White, the overlay shadow, 6px padding, items 40px tall with 12px padding. Hover fills canvas. Shortcuts sit right as key caps."],
     a11y=["Arrow keys move, Home and End jump, Escape closes and returns focus."],
     do=["Put the destructive item last, after a separator."], dont=["Never nest menus more than one level."], related=["context-menu", "command"])

comp("context-menu", "Context menu", "Overlays", "The same menu on a right-click, for power users on dense views.",
     [S("Right-click the area", """
<div data-context-menu="#ctx-1" style="display:grid;place-items:center;width:100%;height:160px;border:1px dashed var(--border);border-radius:var(--radius);color:var(--text-muted)">Right-click the Filler</div>
<div class="ferry-menu" id="ctx-1" role="menu" hidden>
  <button class="ferry-menu-item" role="menuitem" type="button">Open 1120 Filler</button>
  <button class="ferry-menu-item" role="menuitem" type="button">Show the last stop</button>
  <div class="ferry-menu-sep" role="separator"></div>
  <div class="ferry-menu-label">Colour by</div>
  <button class="ferry-menu-item" role="menuitemradio" aria-checked="true" type="button">Rate</button>
  <button class="ferry-menu-item" role="menuitemradio" aria-checked="false" type="button">Availability</button>
</div>""")],
     framer="FerryContextMenu",
     notes=["Everything in a context menu must also be reachable another way."], related=["dropdown-menu"])

comp("command", "Command palette", "Overlays", "Search and jump with the keyboard. Ctrl K or ⌘K. This guide's search is this component.",
     [S("Command", """
<button class="ferry-btn ferry-btn--secondary" type="button" data-open="#cmd-1">Open command <span class="ferry-kbd" style="margin-left:4px">⌘K</span></button>
<dialog class="ferry-command" id="cmd-1" aria-label="Command">
  <input class="ferry-command-input" placeholder="Search lines, machines and actions" aria-label="Search">
  <div class="ferry-command-list">
    <div class="ferry-command-group">Lines</div>
    <a class="ferry-menu-item" href="#">Line 82 · Bottling</a>
    <a class="ferry-menu-item" href="#">Line 7 · Snack</a>
    <div class="ferry-command-group">Actions</div>
    <button class="ferry-menu-item" type="button" data-keywords="new plan">Start a recovery plan</button>
    <button class="ferry-menu-item" type="button">Hand over the shift</button>
  </div>
  <div class="ferry-command-foot"><span>↑ ↓ to move</span><span>↵ to open</span><span>esc to close</span></div>
</dialog>""")],
     framer="FerryCommand",
     notes=["560px wide, 12vh from the top. Groups are mono labels. Add <code>data-hotkey</code> to bind ⌘K on the page."],
     related=["dropdown-menu", "dialog"])

# ================================================================ DISPLAY
comp("badge", "Badge", "Display", "A status or a category in a small mono pill. From the website's Badge component.",
     [S("Tones", """
<span class="ferry-badge">Investigating</span>
<span class="ferry-badge ferry-badge--solid">Deployment</span>
<span class="ferry-badge ferry-badge--terracotta">Research</span>
<span class="ferry-badge ferry-badge--outline">Case study</span>
<span class="ferry-badge ferry-badge--sand">Proof of Concept</span>"""),
      S("On dark", """<span class="ferry-badge">Investigating</span><span class="ferry-badge ferry-badge--solid">Deployment</span>""", ground="on-ink"),
      S("Count", """<span class="ferry-small">Stops this shift</span> <span class="ferry-count">3</span>""")],
     framer="Badge (Tone: Sage, Sage solid, On dark, Terracotta, Terracotta outline, Sand)",
     notes=["Pill radius 44px, padding 7px 12px 6px. DM Mono 500 11px on 14px, 0.5px tracking, capitals.",
            "Sage <code>#F8FAF7</code> / <code>#41503A</code> / border <code>#A9B9A2</code>. Sage solid <code>#A9B9A2</code> / <code>#41503A</code>. Terracotta <code>#ECDDD5</code> / <code>#271C17</code>. Outline <code>#B78A71</code>. Sand <code>#E5DDD5</code> / <code>#83583F</code>. On dark: transparent, white, sage border."],
     do=["Use one word or two."], dont=["Never use a badge as a section label above a heading.", "Never make a badge a button: use a chip."], related=["marker", "chip"])

comp("avatar", "Avatar", "Display", "A person, as a photo or initials.",
     [S("Sizes", """
<span class="ferry-avatar ferry-avatar--sm">NW</span>
<span class="ferry-avatar">NW</span>
<span class="ferry-avatar ferry-avatar--lg">NW</span>
<span class="ferry-avatars"><span class="ferry-avatar">AB</span><span class="ferry-avatar">CD</span><span class="ferry-avatar">+4</span></span>""")],
     notes=["24, 32 and 48px. Sage wash with a sage 200 ring and mono initials."], related=["item"])

comp("kbd", "Keyboard key", "Display", "A key or a shortcut in text, menus and buttons.",
     [S("Keys", """
<p class="ferry-small">Press <span class="ferry-kbd">⌘</span> <span class="ferry-kbd">K</span> to search, or <span class="ferry-kbd">Esc</span> to close.</p>""")],
     notes=["Label SM, padding 3px 7px 2px, a 1px border that is 2px at the bottom, <code>#B3AAA3</code>."],
     do=["Show ⌘ on a Mac and Ctrl elsewhere."], related=["command"])

comp("marker", "Marker", "Display", "A small mono status with a dot: live, stopped, or a note. Also a labelled divider.",
     [S("Markers", """
<span class="ferry-marker ferry-marker--live">Running</span>
<span class="ferry-marker ferry-marker--stopped">Labeller stopped</span>
<span class="ferry-marker ferry-marker--note">Fig. 3</span>"""),
      S("Divider", """<div class="ferry-marker ferry-marker--divider" style="width:100%">Shift B · 14:00</div>""")],
     notes=["6px dot, Label SM. Live pulses sage every 1.8s. Stopped is signal red."], related=["badge", "trace"])

comp("breadcrumb", "Breadcrumb", "Display", "Where a page sits, on deep pages only.",
     [S("Breadcrumb", """
<nav aria-label="Breadcrumb"><ol class="ferry-breadcrumb">
  <li><a href="#">Ardleigh</a></li><li><a href="#">Bottling</a></li><li aria-current="page">Line 82</li>
</ol></nav>""")],
     notes=["DM Mono 12px capitals, 10px gap, a <code>/</code> in stone 500 between steps."], related=["tabs"])

comp("tabs", "Tabs", "Display", "Switch between views of the same thing. Chip tabs, as on the website's StepSwitcher.",
     [S("Tabs", """
<div class="ferry-tabs" style="width:100%">
  <div role="tablist" aria-label="Line 82">
    <button role="tab" aria-selected="true" aria-controls="tp-1" id="t-1">Overview</button>
    <button role="tab" aria-selected="false" aria-controls="tp-2" id="t-2">Stops</button>
    <button role="tab" aria-selected="false" aria-controls="tp-3" id="t-3">Plan</button>
    <button role="tab" aria-disabled="true" aria-controls="tp-4" id="t-4">Energy</button>
  </div>
  <div role="tabpanel" id="tp-1" aria-labelledby="t-1"><p class="ferry-body">All five machines running at 100.6% of the 29,000 bph baseline.</p></div>
  <div role="tabpanel" id="tp-2" aria-labelledby="t-2" hidden><p class="ferry-body">One stop this shift: the Labeller at 0:15, cleared in 11 minutes.</p></div>
  <div role="tabpanel" id="tp-3" aria-labelledby="t-3" hidden><p class="ferry-body">Preform change to 1.15 L at 10:30.</p></div>
  <div role="tabpanel" id="tp-4" aria-labelledby="t-4" hidden></div>
</div>""")],
     framer="StepSwitcher",
     notes=["Tabs are chips without the dot, 6px apart. The panel sits 24px below and fades in over 0.4s.", "Arrow keys move between tabs."],
     do=["Use two to six short labels."], dont=["Never use tabs for steps in a sequence: use steps."], related=["button-group", "steps"])

comp("pagination", "Pagination", "Display", "Move through a long list a page at a time.",
     [S("Pagination", """
<nav class="ferry-pagination" aria-label="Pages">
  <a class="ferry-chip" href="#">←</a>
  <a class="ferry-chip" href="#" aria-current="page">1</a>
  <a class="ferry-chip" href="#">2</a>
  <a class="ferry-chip" href="#">3</a>
  <span class="ferry-small ferry-muted">…</span>
  <a class="ferry-chip" href="#">12</a>
  <a class="ferry-chip" href="#">→</a>
</nav>""")],
     notes=["Chips without the dot, 6px apart. The current page fills ink."], related=["table"])

comp("table", "Table", "Display", "Rows of facts to compare. Mono headers, numbers right-aligned in tabular figures.",
     [S("Table", """
<div class="ferry-table-wrap" style="width:100%">
<table class="ferry-table">
  <thead><tr><th>Time</th><th>Task</th><th>Area</th><th class="num">In (min)</th></tr></thead>
  <tbody>
    <tr><td class="ferry-num">10:30</td><td>Preform change 0.5 → 1.15 L</td><td>Preformer</td><td class="num">23</td></tr>
    <tr><td class="ferry-num">11:15</td><td>VW 1.15 L production</td><td>Line</td><td class="num">68</td></tr>
    <tr><td class="ferry-num">11:15</td><td>First-off quality check</td><td>Quality</td><td class="num">68</td></tr>
  </tbody>
</table>
</div>""")],
     notes=["White card, 1px <code>#D0CAC4</code>, radius 4px. Header cells 12px 20px; body cells 14px 20px with an <code>#ECE9E4</code> hairline.", "Add <code>ferry-table--hover</code> when rows open something."],
     do=["Right-align numbers and give the unit in the header."], dont=["Never zebra-stripe.", "Never centre text."], related=["data-table", "chart"])

comp("data-table", "Data table", "Display", "A table you can sort and filter.",
     [S("Sort by a column", """
<div class="ferry-table-wrap" style="width:100%">
<table class="ferry-table ferry-table--hover">
  <thead><tr>
    <th aria-sort="none"><button type="button">Machine</button></th>
    <th aria-sort="none"><button type="button">Status</button></th>
    <th aria-sort="descending" class="num"><button type="button">Rate (bph)</button></th>
    <th aria-sort="none" class="num"><button type="button">Of baseline</button></th>
  </tr></thead>
  <tbody>
    <tr><td>1120 Filler</td><td><span class="ferry-marker ferry-marker--live">Running</span></td><td class="num">29,049</td><td class="num">100.2%</td></tr>
    <tr><td>1100 Palletiser</td><td><span class="ferry-marker ferry-marker--live">Running</span></td><td class="num">29,010</td><td class="num">100.0%</td></tr>
    <tr><td>1109 Preformer</td><td><span class="ferry-marker ferry-marker--live">Running</span></td><td class="num">28,784</td><td class="num">99.3%</td></tr>
    <tr><td>1116 Tray Packer</td><td><span class="ferry-marker">Starved</span></td><td class="num">0</td><td class="num">0.0%</td></tr>
    <tr><td>1110 Labeller</td><td><span class="ferry-marker ferry-marker--stopped">Stopped</span></td><td class="num">0</td><td class="num">0.0%</td></tr>
  </tbody>
</table>
</div>""")],
     framer="FerryDataTable",
     notes=["Sortable headers are buttons inside <code>th[aria-sort]</code>; ferry.js sorts numbers as numbers. Pair with filter chips above and pagination below."],
     related=["table", "chip", "pagination"])

comp("chart", "Chart", "Display", "Bars and lines in the brand series order, with a legend or direct labels, a hover tooltip and a table view.",
     [S("Grouped bars", """<div style="width:100%" data-chart='{"title":"Stops by machine, last 4 weeks","type":"bar","labels":["Wk 40","Wk 41","Wk 42","Wk 43"],"series":[{"name":"Labeller","values":[9,7,4,2]},{"name":"Filler","values":[3,4,3,2]},{"name":"Packer","values":[2,1,2,1]}],"xLabel":"Week"}'></div>"""),
      S("Lines, labelled at the end", """<div style="width:100%" data-chart='{"title":"Rate against baseline","type":"line","labels":["06:00","08:00","10:00","12:00","14:00"],"series":[{"name":"Line 82","values":[98,101,72,99,100]},{"name":"Line 7","values":[95,96,97,99,98]}],"unit":"%","xLabel":"Time"}'></div>"""),
      S("Up and down", """<div style="width:100%" data-chart='{"title":"Change in rate after the fix","type":"bar","signed":true,"labels":["Line 3","Line 7","Line 14","Line 82"],"series":[{"name":"Change","values":[4.2,-1.1,2.6,6.4]}],"unit":"%","xLabel":"Line"}'></div>""")],
     framer="FerryChart and FerryChartKit",
     notes=["Series take the tokens <code>--chart-1</code> to <code>--chart-6</code> in order: sage, dusty blue, terracotta, stone, then the light steps.", "Write the data as JSON in <code>data-chart</code>: <code>type</code> bar or line, <code>labels</code>, <code>series</code>, optional <code>stacked</code>, <code>signed</code>, <code>unit</code>."],
     do=["One y axis. Start bars at zero.", "Label up to three lines at their ends instead of a legend.", "Always offer the table view."],
     dont=["Never use a pie for more than six parts, or a radar for more than two series.", "Never use 3D, gradients or shadows."],
     related=["table", "metric"], kw="graph data viz")

comp("item", "Item", "Display", "A row in a list: a thing, its detail, some meta and where it goes.",
     [S("List", """
<div class="ferry-list" style="width:100%">
  <a class="ferry-item" href="#"><span class="ferry-avatar">L3</span><span><span class="ferry-item-title">Line 3 · Cereal</span><span class="ferry-item-desc">Repeat fix on the case erector</span></span><span class="ferry-item-meta">12 min ago</span></a>
  <a class="ferry-item" href="#"><span class="ferry-avatar">L7</span><span><span class="ferry-item-title">Line 7 · Snack</span><span class="ferry-item-desc">Guided recovery after a film break</span></span><span class="ferry-item-meta">1 h ago</span></a>
  <a class="ferry-item" href="#"><span class="ferry-avatar">14</span><span><span class="ferry-item-title">Line 14 · Tray</span><span class="ferry-item-desc">Interval change on the sealer</span></span><span class="ferry-item-meta">Yesterday</span></a>
</div>""")],
     notes=["Padding 16px 20px, 16px gaps. Rows that link end with a mono arrow that moves 3px on hover."], related=["table", "avatar"])

comp("collapsible", "Collapsible and FAQ", "Display", "Questions and detail that open in place. From the website's Faq.",
     [S("FAQ", """
<div style="width:100%;max-width:760px">
  <details class="ferry-collapsible" name="faq" open><summary>Does Ferry replace our MES?</summary><div>No. Ferry reads from the systems you already run and writes back only where you allow it.</div></details>
  <details class="ferry-collapsible" name="faq"><summary>How long is a Proof of Concept?</summary><div>Six weeks on one line, with your engineers.</div></details>
  <details class="ferry-collapsible" name="faq"><summary>Where does our data live?</summary><div>In your cloud tenancy or on site. It never trains a shared model.</div></details>
</div>""")],
     framer="Faq",
     notes=["Native <code>&lt;details&gt;</code>. Header padding 16px 0, a mono + that turns into × in 0.35s, panel 20px below. Give them the same <code>name</code> to keep one open at a time."],
     do=["Write the question as the reader would ask it."], dont=["Never hide something everyone needs."], related=["tabs"])

comp("metric", "Metric tile", "Display", "A live figure with its machine and state, as on the line overview.",
     [S("Machine row", """
<div class="ferry-metrics" style="width:100%">
  <div class="ferry-metric"><span class="ferry-metric-name">1109 Contiform</span><span class="ferry-metric-title">Preformer</span><span class="ferry-marker ferry-marker--live">Running · 100.2%</span><span class="ferry-metric-value">29,047<small>bph</small></span></div>
  <div class="ferry-metric"><span class="ferry-metric-name">1120 Filler</span><span class="ferry-metric-title">Filler</span><span class="ferry-marker ferry-marker--live">Running · 99.3%</span><span class="ferry-metric-value">28,784<small>bph</small></span></div>
  <div class="ferry-metric"><span class="ferry-metric-name">1110 Labeller</span><span class="ferry-metric-title">Labeller</span><span class="ferry-marker ferry-marker--stopped">Stopped · 0.0%</span><span class="ferry-metric-value">0<small>bph</small></span></div>
  <div class="ferry-metric"><span class="ferry-metric-name">1116 Packer</span><span class="ferry-metric-title">Tray Packer</span><span class="ferry-marker">Starved · 0.0%</span><span class="ferry-metric-value">0<small>bph</small></span></div>
</div>""")],
     notes=["Paper tiles split by hairlines, a 2px sage rule underneath. Values in Montagu Slab 28px tabular, units in mono."], related=["chart", "marker"])

comp("scroll-area", "Scroll area", "Display", "A region that scrolls on its own, with faded edges.",
     [S("Scroll area", """
<div class="ferry-scroll ferry-scroll-fade" style="height:180px;width:100%;max-width:420px;border:1px solid var(--rule);border-radius:var(--radius);padding:12px 16px">
  <p class="ferry-small">06:00 Shift A started on Line 82.</p><p class="ferry-small">06:12 Preformer warm.</p><p class="ferry-small">06:30 All five machines running.</p><p class="ferry-small">08:00 Rate 101% of baseline.</p><p class="ferry-small">10:07 Labeller stopped with bottles in the reject bin.</p><p class="ferry-small">10:18 Restarted at 27,500 bph.</p><p class="ferry-small">10:40 Back to baseline.</p>
</div>""")],
     notes=["<code>.ferry-scroll</code> gives a thin stone scrollbar; <code>.ferry-scroll-fade</code> fades 24px at the top and bottom."], related=["message-thread"])

comp("resizable", "Resizable panes", "Display", "Two panes with a handle between them. Drag it, or focus it and use the arrow keys.",
     [S("Panes", """
<div class="ferry-resizable" data-split="40" style="width:100%">
  <div data-pane><p class="ferry-label-sm" style="margin:0 0 8px">Line agent</p><p class="ferry-small">Monitoring Line 82: five machines, VW 0.5 L at 29,000 bph.</p></div>
  <button data-handle aria-label="Resize"></button>
  <div data-pane><p class="ferry-label-sm" style="margin:0 0 8px">Plan</p><p class="ferry-small">Preform change at 10:30, first-off check at 11:15.</p></div>
</div>""")],
     notes=["The handle is an 8px separator with a 1px rule that turns sage on hover and focus. Panes stay between 20% and 80%."], related=["sidebar"])

# ================================================================ PRODUCT
comp("trace", "Agent trace", "Product", "The line agent's log: what it saw, what it read and what it did, in time order.",
     [S("Trace", """
<div class="ferry-trace" style="max-width:420px">
  <div class="ferry-trace-step"><span class="ferry-trace-time">10:07:00 · line agent</span>Monitoring Line 82: five machines, VW 0.5 L at 29,000 bph.</div>
  <div class="ferry-trace-step ferry-trace-step--event"><span class="ferry-trace-time">10:07:15</span><span class="ferry-trace-kind">Trigger</span><span class="ferry-trace-kind" style="color:var(--text-ink)">Line stop · Labeller</span></div>
  <div class="ferry-trace-call"><b>read</b> line_events · Labeller stop, reject bin</div>
  <div class="ferry-trace-step"><span class="ferry-trace-time">10:07:15 · line agent</span>Labeller stopped with bottles in the reject bin. Downstream will starve within seconds.</div>
  <div class="ferry-trace-call"><b>publish</b> operator screen · question</div>
</div>""")],
     framer="Trace",
     notes=["Times and kinds in DM Mono 11px. Events hang off a 2px terracotta rule. Tool calls are mono with a small sage square."],
     do=["Show what the agent read before what it concluded."], dont=["Never show raw JSON to an operator."], related=["choice-cards", "message-thread"])

comp("message-thread", "Message thread", "Product", "Messages between a person and an agent.",
     [S("Thread", """
<div class="ferry-thread" style="width:100%;max-width:560px">
  <div class="ferry-bubble"><span class="ferry-bubble-meta">Line agent · 10:07</span>What do you see on the rejected bottles?</div>
  <div class="ferry-bubble ferry-bubble--sent"><span class="ferry-bubble-meta">Operator · 10:07</span>Doubled labels.</div>
  <div class="ferry-bubble"><span class="ferry-bubble-meta">Line agent · 10:07</span>Doubled labels mean the pickup is taking two at once: glue build-up on the pallets. I have drafted a three-step recovery.</div>
</div>""")],
     framer="MessageScroller",
     notes=["Bubbles are 380px at most, white with a border, radius 4px, padding 12px 16px. Sent ones fill ink and sit right."], related=["trace", "scroll-area"])

comp("sidebar", "Sidebar rail", "Product", "The product's 64px navigation rail.",
     [S("Rail", """
<div style="display:flex;height:280px;width:100%;border:1px solid var(--rule);border-radius:var(--radius);overflow:hidden">
  <nav class="ferry-rail" aria-label="Product">
    <a href="#" aria-current="page" data-tooltip="Overview" data-side="right">OV</a>
    <a href="#" data-tooltip="Lines" data-side="right">LN</a>
    <a href="#" data-tooltip="Plans" data-side="right">PL</a>
    <a href="#" data-tooltip="Agents" data-side="right">AG</a>
  </nav>
  <div style="padding:20px"><p class="ferry-h4" style="margin:0">Overview</p></div>
</div>""")],
     framer="Sidebar",
     notes=["64px wide, paper, hairline right edge. Items are 40px squares; the current one fills ink. Every item has a tooltip."], related=["resizable"])

# ================================================================ WEBSITE
comp("page-hero", "Page hero", "Website", "The top of an inner page: ink ground, a badge, the heading and a standfirst, centred.",
     [S("Hero", """
<header class="ferry-page-hero" style="width:100%" data-motion="stagger">
  <span class="ferry-badge">Research</span>
  <h1 class="ferry-display">How we think about industrial AI.</h1>
  <p class="ferry-standfirst">Notes from the plants we work in, and the questions they raise.</p>
</header>""", layout="flush", grounds=False)],
     framer="PageHero",
     notes=["Ink, padding 160px 24px 140px, 28px gap. The children rise in a stagger; the heading mask-rises."],
     do=["One hero per page, one heading in it."], dont=["Never put a photograph behind the heading."], related=["section-header"])

comp("section-header", "Section header", "Website", "The heading block that opens a section: optional eyebrow, heading, standfirst.",
     [S("Left", """
<div class="ferry-section-header">
  <h2 class="ferry-h2">Bring every constraint into view.</h2>
  <p class="ferry-standfirst">Ferry connects disparate systems, giving agents access to the data and engineering knowledge behind every operation.</p>
</div>"""),
      S("Centred, with the one permitted eyebrow", """
<div class="ferry-section-header ferry-section-header--center">
  <span class="ferry-eyebrow">Mission statement</span>
  <h2 class="ferry-h2">Bringing frontier intelligence into the physical world.</h2>
</div>""")],
     framer="SectionHeader (Left, Centred, On dark)",
     notes=["800px wide, 24px gap. Eyebrows are allowed only for \"Mission statement\" and the Data, Workflows and Agents labels on Platform."],
     dont=["Never add an eyebrow label anywhere else."], related=["page-hero"])

comp("card", "Cards", "Website", "White panels on stone: research, role, principle and person cards. Whole-card links lift on hover.",
     [S("Research card", """
<a class="ferry-card ferry-lift" href="#" style="display:grid;gap:16px;width:413px;max-width:100%">
  <img class="ferry-card-media" src="~/assets/illustrations/ferry-illustration-exploded-02-preview.webp" alt="" style="height:305px;object-fit:contain;padding:16px">
  <span class="ferry-badge ferry-badge--terracotta" style="justify-self:start">Research</span>
  <h3 class="ferry-h4">Why alarms flood, and which one matters</h3>
  <span class="ferry-btn ferry-btn--tertiary">Read</span>
</a>""", source="""
<a class="ferry-card ferry-lift" href="/research/alarm-floods">
  <img class="ferry-card-media" src="exploded-02.webp" alt="" style="height:305px">
  <span class="ferry-badge ferry-badge--terracotta">Research</span>
  <h3 class="ferry-h4">Why alarms flood, and which one matters</h3>
  <span class="ferry-btn ferry-btn--tertiary">Read</span>
</a>"""),
      S("Principle and role cards", """
<div class="ferry-card" style="display:grid;gap:14px;width:300px">
  <img src="~/assets/icons/ferry-icon-gauge-preview.webp" alt="" style="height:120px;width:auto;justify-self:start">
  <h3 class="ferry-h4">Measure before we model</h3>
  <p class="ferry-small ferry-muted">Every claim starts from a reading on the plant.</p>
</div>
<a class="ferry-card ferry-lift" href="#" style="display:grid;gap:14px;width:300px">
  <h3 class="ferry-h4">Forward deployed engineer</h3>
  <p class="ferry-small ferry-muted">London · Full time</p>
  <span class="ferry-btn ferry-btn--tertiary">View role</span>
</a>""")],
     framer="CaseStudyCard, ResearchCard, RoleCard, PrincipleCard, PersonCard",
     notes=["White, radius 4px, padding 24px, no stroke on stone; a 1px border on ink. Research card 413px with a 305px cover. Role card 379px. Principle card illustration 280px. Person card photo 352px tall."],
     do=["Make the whole card the link and add <code>ferry-lift</code>."], dont=["Never put a shadow on a card at rest.", "Never put two links in a linked card."], related=["lift", "illustration-card"])

comp("illustration-card", "Illustration card", "Website", "A drawing beside its copy: the website's main feature block.",
     [S("Illustration card", """
<div class="ferry-illo-card">
  <div class="ferry-illo-card-media"><img src="~/assets/illustrations/ferry-illustration-cutaway-04-preview.webp" alt="Cutaway of a filling machine"></div>
  <div class="ferry-illo-card-copy">
    <h3 class="ferry-h3">Ferry for Operations</h3>
    <p class="ferry-body ferry-muted">Connect every site, system and shift. Agentic reasoning over entire operations.</p>
    <a class="ferry-btn ferry-btn--icon" href="#" style="justify-self:start">Explore</a>
  </div>
</div>""", ground="on-stone")],
     framer="IllustrationCard",
     notes=["1200px wide at most. The media half is 520px tall on stone 200; the copy is padded 56px 64px 56px 48px. Stacks on a phone."],
     related=["card", "cta-band"])

comp("cta-band", "CTA band", "Website", "The sage band that ends a page with one action.",
     [S("CTA band", """
<div class="ferry-cta-band" style="width:100%">
  <div style="display:grid;gap:24px;justify-items:start">
    <h2 class="ferry-h2">Ready to scale?</h2>
    <p class="ferry-standfirst" style="color:#41503A">Turn complexity into clarity and solve your most critical operational challenges.</p>
    <a class="ferry-btn" href="#">Talk to us</a>
  </div>
  <img src="~/assets/illustrations/ferry-illustration-cutaway-08-preview.webp" alt="">
</div>""", grounds=False)],
     framer="CTABand",
     notes=["Sage 400 <code>#A9B9A2</code>, radius 4px, padding 70px 90px, 120px gap, illustration 419px. One primary button."], related=["illustration-card", "footer"])

comp("steps", "Flow steps", "Website", "A process in numbered steps. From the website's FlowSteps.",
     [S("Steps", """
<ol class="ferry-steps" style="width:100%">
  <li><h3 class="ferry-h5">Read the record</h3><p class="ferry-small ferry-muted">Control code, alarm history and drawings, read together.</p></li>
  <li aria-current="step"><h3 class="ferry-h5">Trace the finding</h3><p class="ferry-small ferry-muted">Every conclusion links back to the tag and the page.</p></li>
  <li><h3 class="ferry-h5">Hand it to the team</h3><p class="ferry-small ferry-muted">In the language the people on site already use.</p></li>
</ol>""")],
     framer="FlowSteps",
     notes=["Numbers are plain: 1, 2, 3, never 01. They sit in terracotta mono above a hairline; the current step draws a 2px ink rule."],
     dont=["Never use leading zeros."], related=["timeline", "tabs"])

comp("timeline", "Timeline", "Website", "Dated events down a line.",
     [S("Timeline", """
<ol class="ferry-timeline" style="width:100%">
  <li><time>Week 1</time><div><h3 class="ferry-h5">Proof of Concept starts</h3><p class="ferry-small ferry-muted">One line, read-only access to the historian.</p></div></li>
  <li><time>Week 6</time><div><h3 class="ferry-h5">Review with the site team</h3><p class="ferry-small ferry-muted">What changed on the line, in numbers.</p></div></li>
  <li><time>Month 3</time><div><h3 class="ferry-h5">Deployment</h3><p class="ferry-small ferry-muted">Every line on the site.</p></div></li>
</ol>""")],
     framer="Timeline",
     notes=["A 120px date column, a 7px ring on a 1px rule, then the content."], related=["steps"])

comp("nav", "Navigation bar", "Website", "The website's top bar: logo, sections, one action.",
     [S("Nav", """
<header style="display:flex;align-items:center;gap:32px;width:100%;padding:18px 24px;border-bottom:1px solid var(--rule)">
  <a href="#" aria-label="Ferry home"><img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:22px;display:block"></a>
  <nav aria-label="Main" style="display:flex;gap:24px;flex:1">
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Solutions</a>
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Platform</a>
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Research</a>
    <a class="ferry-label-sm" href="#" style="text-decoration:none;color:inherit">Company</a>
  </nav>
  <a class="ferry-btn ferry-btn--sm" href="#">Talk to us</a>
</header>""", layout="flush", grounds=False)],
     framer="Nav (compact under 1200px)",
     notes=["72px tall. Links in Label SM. Under 1200px it becomes the compact nav with a menu sheet."], related=["footer", "logo"])

comp("footer", "Footer", "Website", "The sage field that closes every page.",
     [S("Footer", """
<footer class="ferry-footer-field" style="width:100%;padding:56px 48px 40px;display:grid;gap:48px">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:24px">
    <div><p class="ferry-label-sm" style="margin:0 0 14px">Solutions</p><p class="ferry-small" style="margin:0 0 8px">Ferry for Operations</p><p class="ferry-small" style="margin:0 0 8px">Ferry for Supply Chains</p><p class="ferry-small">Platform</p></div>
    <div><p class="ferry-label-sm" style="margin:0 0 14px">Company</p><p class="ferry-small" style="margin:0 0 8px">Mission</p><p class="ferry-small" style="margin:0 0 8px">Research</p><p class="ferry-small">Careers</p></div>
    <div><p class="ferry-label-sm" style="margin:0 0 14px">Get started</p><p class="ferry-small" style="margin:0 0 8px">Talk to us</p><p class="ferry-small">Security and compliance</p></div>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap"><img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:28px"><span class="ferry-caption" style="color:#41503A">© 2026 Ferry</span></div>
</footer>""", layout="flush", grounds=False)],
     framer="Footer",
     notes=["Sage 400 field with ink text. Columns are headed by Label SM."], related=["cta-band", "nav"])

comp("logo", "Logo component", "Website", "The logo as a link home. On the website it replays the mark on hover and offers the files on right-click.",
     [S("Logo", """
<a href="#" aria-label="Ferry home"><img src="~/assets/logo/ferry-logo-dark.svg" alt="Ferry" style="height:28px;display:block"></a>""", ground=""),
      S("On ink", """<a href="#" aria-label="Ferry home"><img src="~/assets/logo/ferry-logo-light.svg" alt="Ferry" style="height:28px;display:block"></a>""", ground="on-ink", grounds=False)],
     framer="FerryLogo",
     notes=["Ink on light grounds, light on ink and photographs. 72px wide at the least."], related=["nav"])

comp("lift", "Lift hover", "Website", "The hover for anything that is a link as a whole: it rises 4px over a grainy shadow, terracotta on light grounds and sage on dark.",
     [S("Hover these", """
<a class="ferry-card ferry-lift" href="#" style="display:grid;gap:12px;width:280px"><h3 class="ferry-h4">Ferry for Supply Chains</h3><p class="ferry-small ferry-muted">Plan against every constraint at once.</p><span class="ferry-btn ferry-btn--tertiary">Explore</span></a>
<a class="ferry-lift" href="#" style="display:block;width:220px;border-radius:4px;overflow:hidden"><img src="~/assets/photography/ferry-photography-in-motion-01-preview.webp" alt="" style="display:block;width:100%;aspect-ratio:4/5;object-fit:cover"></a>""")],
     framer="Lift (FerryMotion)",
     notes=["Rise: <code>translateY(-4px)</code> over 0.5s on the Ferry ease.",
            "Shadow: an SVG filter. Blur 8 to 16, offset 6 to 16, through fractal noise (frequency 0.85, two octaves) so the shadow is grain, not a soft blur. Colour at 42%: terracotta <code>rgb(148,99,74)</code> on light, sage <code>rgb(168,186,163)</code> on dark, picked from the ground's luminance. In 450ms, out 350ms, ease-out cubic.",
            "Add <code>class=\"ferry-lift\"</code>; ferry.js builds the filter."],
     do=["Use on whole-card links and linked images."], dont=["Never lift buttons, chips or text links.", "Never use a soft drop shadow instead."], related=["card", "motion"], kw="hover shadow grain")

comp("figure", "Live figure", "Website", "An isometric drawing that reacts to the pointer. Made with the /ferry-figure skill.",
     [S("Figure", """<iframe src="~/figures/ferry-rack.html?embed&amp;theme=light" data-theme-src="~/figures/ferry-rack.html?embed&amp;theme=" title="Rack, live figure" style="width:100%;max-width:520px;aspect-ratio:1;border:0;border-radius:4px;background:#ECE9E4" loading="lazy"></iframe>""", grounds=False)],
     framer="FerryFigure",
     notes=["One live figure per screen, web only. The sage part never follows the pointer."], related=["lift"])

comp("browser-frame", "Browser frame", "Website", "The frame that holds a product film on the website.",
     [S("Frame", """
<figure style="margin:0;width:100%;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;background:var(--surface-paper)">
  <div style="display:flex;align-items:center;gap:6px;padding:10px 14px;border-bottom:1px solid var(--rule)">
    <span style="width:8px;height:8px;border-radius:50%;background:var(--border)"></span><span style="width:8px;height:8px;border-radius:50%;background:var(--border)"></span><span style="width:8px;height:8px;border-radius:50%;background:var(--border)"></span>
    <span class="ferry-label-sm ferry-muted" style="margin-left:12px">app.deployferry.io</span>
  </div>
  <video src="~/media/films/ferry-operations.mp4" poster="~/media/posters/ferry-operations.jpg" muted loop playsinline autoplay style="display:block;width:100%"></video>
</figure>""", layout="flush", grounds=False)],
     framer="BrowserFrame",
     notes=["A paper bar with three stone dots and the address in Label SM, 1px border, radius 4px. The film loops muted. See Product films for which film goes where."],
     related=["figure"])


# ================================================================ render
def comp_page(c):
    body = []
    for s in c["sections"]:
        body.append(sec(s["t"], demo(s["html"], layout=s["layout"], ground=s["ground"], **s["kw"]), sub=s["note"] or None))
    if c["notes"]:
        body.append(sec("Specs", rules(c["notes"])))
    if c["states"]:
        body.append(sec("States", rules(c["states"])))
    if c["a11y"]:
        body.append(sec("Accessibility", rules(c["a11y"])))
    if c["do"] or c["dont"]:
        body.append(sec("Best practices", dos(c["do"] or ["Follow the specs above."], c["dont"] or ["Never restyle it locally."])))
    if c["related"]:
        names = {x["slug"]: x for x in COMPONENTS}
        body.append(sec("Related", '<div class="g-mini">' + "".join(mini(f"components/{r}/", names[r]["title"], names[r]["summary"][:80].rsplit(" ", 1)[0] + "…") for r in c["related"] if r in names) + "</div>"))
    acts = f'<a class="ferry-btn ferry-btn--secondary ferry-btn--sm" href="~/components/{c["slug"]}.md">Markdown for agents</a>' + (f'<span class="ferry-badge ferry-badge--sand">Framer: {E(c["framer"].split(" (")[0])}</span>' if c["framer"] else "")
    page(f"components/{c['slug']}/", c["title"], "Components", c["summary"], "".join(body), kw=c["kw"] + " " + c["cat"], head_actions=acts)


def comp_md(c):
    def strip(t):
        t = re.sub(r"<code>(.*?)</code>", r"`\1`", t)
        t = re.sub(r"<b>(.*?)</b>", r"**\1**", t)
        return html.unescape(re.sub(r"<[^>]+>", "", t))
    out = [f"# {c['title']}", "", strip(c["summary"]), "",
           f"The HTML to build it with ferry.css and ferry.js. Read {SITE}/design.md first for how to set up a page. The live page is {SITE}/components/{c['slug']}/." + (f" On the website it is the Framer component {c['framer']}." if c["framer"] else ""), ""]
    for s in c["sections"]:
        src = clean(s["kw"].get("source") or s["html"]).replace("~/", SITE + "/")
        out += [f"## {s['t']}", ""] + ([strip(s["note"]), ""] if s["note"] else []) + ["```html", src, "```", ""]
    for title, key in [("Specs", "notes"), ("States", "states"), ("Accessibility", "a11y")]:
        if c[key]:
            out += [f"## {title}", ""] + [f"- {strip(x)}" for x in c[key]] + [""]
    if c["do"] or c["dont"]:
        out += ["## Rules", ""] + [f"- Do: {strip(x)}" for x in c["do"]] + [f"- Don't: {strip(x)}" for x in c["dont"]] + [""]
    return "\n".join(out)


def build_components():
    for c in COMPONENTS:
        comp_page(c)
    # index
    parts = []
    for cat in COMPONENT_CATS:
        cs = [c for c in COMPONENTS if c["cat"] == cat]
        parts.append(sec(cat, '<div class="g-mini">' + "".join(mini(f"components/{c['slug']}/", c["title"], c["summary"]) for c in cs) + "</div>"))
    intro = rules([
        "<b>Build with <code>ferry.css</code> and <code>ferry.js</code>.</b> Link both, set <code>&lt;body class=\"ferry\"&gt;</code>, and copy the HTML from any page. Every demo here runs on those two files.",
        "<b>Each page has a markdown twin</b> at <code>/components/&lt;name&gt;.md</code> for agents, with the HTML, the specs and the rules.",
        "<b>On the website</b> the same parts are Framer code components, named on each page. The values on these pages are read from their source.",
    ])
    page("components/", "Components", "Components", f"{len(COMPONENTS)} parts, each with a live example, its code, its states and its rules. Switch the ground under any example to see it on light, ink and sage.", intro + "".join(parts), kw="index all")


def write_component_md(out_root):
    d = Path(out_root) / "components"
    d.mkdir(parents=True, exist_ok=True)
    for c in COMPONENTS:
        (d / f"{c['slug']}.md").write_text(comp_md(c))
