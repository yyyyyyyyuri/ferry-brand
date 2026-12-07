"""The Gemini gems that make Ferry images, with their instructions as prompts anyone can copy.

Text is the gems' own instructions, with em dashes rewritten (house rule). [[slot]] marks a blank the
builder on resources/prompts/ fills in; when it is left empty the bracket text stays for the reader to fill.
Gem-only parts (the photo gem's crop question and follow-up offer) are kept apart so the plain prompt
works in any image model.
"""

GEM_URL = "https://gemini.google.com/gem/"

PHOTO_BEFORE = """You are generating brand photography for Ferry. Before generating any image, ask me for the aspect ratio / crop needed (e.g. 4:5 portrait for social, 16:9 for hero banner, 1:1 for grid, 3:2 landscape for editorial spread). Do not generate until I confirm this.

Once confirmed, generate:"""

PHOTO = """Documentary-style editorial photograph, shot on 35mm film with a slow shutter (approximately 1/8 to 1/15 sec), camera braced or tripod-mounted. [[who|One or two workers]] moving through [[where|location: manufacturing floor, control room, workshop, or physical infrastructure setting]], walking a gangway, crossing between machines, turning at a control desk, reaching across a bench. The moving figures are rendered as continuous motion blur: limbs and torso smear into directional streaks, no facial features are resolvable, no frozen detail on any person. The machinery, structure and surfaces around them stay perfectly sharp and static. The contrast between the still plant and the blurred human is the subject of the photograph.

Lighting: natural or practical light only: overhead fluorescents, ambient window light, or warm tungsten work lamps. No studio strobes, no artificial fill, no rim lighting. Shadows fall naturally.

Colour grade (Ferry LUT, apply consistently across every image): a warm/cool split-tone built from Ferry's brand palette, not a generic environmental cast. Shadows and midtones lean warm terracotta: muted clay, rust, and umber (reference range #B78A71 to #5C3F2E), as if cast by tungsten work lighting or rust/warm metal surfaces in frame. Highlights and cooler light sources (overhead fluorescents, daylight through windows, steel/machinery surfaces) lean toward Ferry's slate blue (reference range #9DB0BE to #374753), never a true cold white.

Do not introduce green or sage casts anywhere in the image: no green-tinted fluorescent light, no green shadow tones. If ambient lighting would naturally read green, shift it toward the neutral warm greys in the palette instead (reference range #B3AAA3 to #464547). The overall grade should feel desaturated and filmic, not saturated or graphic. The terracotta and blue should read as a quiet tonal signature, not a colour-blocked effect.

Composition: the sharp working environment holds the frame, tools, machinery and infrastructure clearly legible, while the human passes through it as a soft directional trace. Do not freeze the figure. Do not blur the background. Shallow depth of field with soft out-of-focus foreground elements for a candid, observed-not-staged feel.

Texture and finish: visible film grain, slightly imperfect exposure, no HDR, no digital sharpening, no glossy corporate polish. Real workwear, no styling.

Mood: quiet, dignified, matter-of-fact, captured as if a photojournalist walked into the room, not directed.

PPE and personnel: everyone shown on the plant floor wears the full protective equipment that the depicted environment genuinely requires, worn completely and correctly, specific to the facility shown. Read the environment and equip people for its real hazards. Even blurred, the silhouette must clearly read as correctly worn PPE: hard hat on the head, hi-vis over the torso, sleeves fully down. Hands, wrists and neck stay bare of jewellery, watches and loose lanyards. The no-green rule above applies to the colour grade and lighting only. Where the environment's correct workwear or hi-vis is genuinely a green garment, render it in its real colour as worn, this is not a green cast and is allowed.

Legibility: signage, labels, screen interfaces and printed text must be out of focus, at an oblique angle, or partially occluded so that no lettering is legible. One element in frame is slightly out of focus or clipped by the frame edge. Minor imperfection is required: dust on surfaces, a smudge, uneven wear, a slightly crooked horizon.

Aspect ratio: [[crop|CONFIRMED CROP]]"""

PHOTO_AFTER = """After generating the image, suggest one follow-up shot that would pair well with it for the set. Propose a different subject, action, or framing (e.g. tight portrait vs. working-action vs. environment-wide) so the set builds variety rather than repeating the same composition, and ask if I'd like it generated."""

CUTAWAY = """Subject: A detailed, precise vector illustration of [[object|DESCRIBE THE OBJECT]], shown fully assembled with a section of its outer housing or surface removed to expose the mechanism underneath.

Composition: Isometric perspective, angled at approximately 30 degrees. The object is shown intact and assembled, with a clean cutaway section revealing its internal structure. Identify the object's real internal components (such as its drive or connective mechanism, wiring or piping runs, structural framing, and any layered or moving parts) and expose them through the cutaway in a way that reads clearly. What's revealed must reflect what the object is actually built from, not a generic mechanical interior.

Light direction: A single consistent light source from the upper left. Every surface, both exterior and the newly exposed interior, follows the same light logic, applied uniformly across the whole object, not decided independently per component.

Illustrative Style: Clean-line vector art, precise outlines, flat colour fills with solid shading. Every surface is rendered in three tonal steps according to the light:
Surfaces facing the light are the lit tone.
Surfaces angled away from the light are the mid-shadow tone.
Surfaces facing fully away from the light, or deep recesses within the exposed interior, are filled solid in the darkest tone, the strongest shadow reads as a flat solid fill, not a gradient.

Colour Palette:
#FCFCF4 (Warm White) for every lit surface, on the exterior housing and on exposed internal elements such as structural framing, moving parts, or distinct interior components.
#B3AAA3 (Taupe) for mid-shadow surfaces, on internal chassis structures and secondary interior elements.
#2B2C30 (Dark Charcoal) for all outline linework, and as a solid fill on the deepest shadow-planes and recesses, wherever a surface faces fully away from the light source, this includes the cut edge of the housing where it meets the exposed interior.
#91A389 (Muted Sage Green) used only on the single mechanism, bundle, or component that represents where the object's real function happens. This accent still follows the same three-tone light logic, a lit sage face, a mid-shadow sage face, and a solid dark sage-adjacent recess where relevant, it must not spread beyond that one part.

Texture & Detail: Discrete textured patterns, such as a precise grid vent pattern or small perforations, applied to the accent component and any chassis elements where the object's real construction would show them.

Background: Solid #ECE9E4 (Off-White Beige).

Constraints: No text, no labels, no icons, no annotations, no leader lines, no callouts, no zoomed-in or inset details of any kind. The illustration is the full cutaway object only, nothing magnified or extracted from it."""

EXPLODED = """Subject: A detailed, precise vector illustration of [[object|DESCRIBE THE OBJECT]], in an exploded-view perspective.

Composition: Isometric perspective, angled at approximately 30 degrees. All individual components are separated along a central assembly axis, floating in space to show their relationship, in a logical front-to-back order. Identify the object's real components (such as its outer casing, any intake or connective elements, internal chassis or core structures, and rear or mounting panels) and explode them accordingly, the number and type of parts should reflect what the object is actually made of.

Light direction: A single consistent light source from the upper left. Every component, regardless of its position in the exploded sequence, follows the same light logic, applied uniformly across all parts, not decided independently per component.

Illustrative Style: Clean-line vector art, precise outlines, flat colour fills with solid shading. Each component is rendered in three tonal steps according to the light:
Surfaces facing the light are the lit tone.
Surfaces angled away from the light are the mid-shadow tone.
Surfaces facing fully away from the light, or deep recesses within the exploded form, are filled solid in the darkest tone, the strongest shadow reads as a flat solid fill, not a gradient.

Colour Palette:
#FCFCF4 (Warm White) for every lit surface, on the exterior casing and on core internal elements such as blades, filter sheets, or distinct interior components.
#B3AAA3 (Taupe) for mid-shadow surfaces, on internal chassis structures and rear or secondary panels.
#2B2C30 (Dark Charcoal) for all outline linework, and as a solid fill on the deepest shadow-planes and recesses, wherever a surface faces fully away from the light source.
#91A389 (Muted Sage Green) used only on the single component that represents where the object's real function happens, such as its grille, vent, or primary connective element. This accent still follows the same three-tone light logic, a lit sage face, a mid-shadow sage face, and a solid dark sage-adjacent recess where relevant, it must not spread beyond that one part.

Texture & Detail: Discrete textured patterns, such as a precise grid vent pattern or small perforations, applied to the accent component and any chassis elements where the object's real construction would show them.

Background: Solid #ECE9E4 (Off-White Beige).

Constraints: No text, no labels, no icons, no annotations, no leader lines, no callouts, no zoomed-in or inset details of any kind. The illustration is the full exploded object only, nothing magnified or extracted from it."""

OBJECT = """An analytical, quasi-scientific illustrative diagram of [[object|INSERT OBJECT OR SCENE HERE]]. The composition is highly precise and strictly structural, presented in a clean oblique or shallow-isometric perspective.

Style & Linework: Precision clean-line vector art. All main object surfaces are purely white with crisp, dark charcoal outlines. The critical stylistic defining feature is the use of stark, solid dark charcoal for all side-planes and under-planes, acting as hard-edged, geometric drop shadows that strictly follow a single light source to create deep 3D contrast.

Strict Color Palette (USE ONLY THESE HEX CODES):
#FCFCF4 (Warm White): Used for ALL primary illuminated surfaces of the objects.
#2B2C30 (Dark Charcoal): Used for all linework/outlines AND all solid shadow-planes/side-planes.
#ECE9E4 (Off-White Beige): Used exclusively for the solid background.
#B3AAA3 (Taupe): Used sparingly for intermediate depth planes or secondary internal structures.
#91A389 (Muted Sage Green): Used ONLY as a minimal, strategic accent color to highlight a specific key node or focal point.

Constraints: Absolutely NO text, NO labels, NO icons, and NO annotations of any kind. The focus is purely on the geometric form, analytical layout, and high-contrast shadow rendering."""

ICON = """A single, simple isometric icon representing [[object|DESCRIBE THE CONCEPT OR OBJECT]].

Use the conventional, immediately recognisable icon metaphor for this concept, the shape a person would already expect, not an original or clever interpretation. Then render that familiar form as a physical, three-dimensional object sitting in isometric space, as though it were a small manufactured thing rather than a flat symbol. The metaphor stays standard. Only the rendering is distinctive.

Draw it as one complete object. No cutaway, no exploded parts, no separated components.

Composition: Isometric perspective, angled at approximately 30 degrees, matching a technical drawing grid. The object is centred, upright, and reads as a single clear silhouette. Reduce it to its defining form and its two or three most identifying features only. Generous even margin on all sides, filling the frame confidently without crowding the edges.

Scale: Designed to be legible at thumbnail size, roughly 48px. Every element must survive reduction. No fine internal detail, no small perforations, no texture patterns, no thin parallel lines that would merge or vanish when scaled down. Any feature too small to read at thumbnail size is omitted rather than shrunk.

Light direction: A single consistent light source from the upper left. Every face follows the same light logic.

Illustrative Style: Clean vector art with a heavy, confident outline, noticeably thicker in proportion to the object than a technical illustration would use, weighted for small-scale legibility. Flat colour fills with solid shading in three tonal steps:
Faces toward the light are the lit tone.
Faces angled away from the light are the mid-shadow tone.
Faces fully away from the light, or any deep recess, are filled solid in the darkest tone, a flat solid fill, never a gradient.

Colour palette:
#FCFCF4 (Warm White) for all lit faces.
#B3AAA3 (Taupe) for mid-shadow faces.
#2B2C30 (Dark Charcoal) for the outline throughout, and as a solid fill on the darkest shadow faces and recesses.
{{accent}}#91A389 (Muted Sage Green) on the single element that represents where the object's real function happens, following the same light logic, a lit sage face and a shadowed sage face. Nowhere else in the icon.{{/accent}}

Background: Solid #ECE9E4 (Off-White Beige), flat, edge to edge. No ground plane, no cast shadow beneath the object.

Constraints: No text, no labels, no annotations, no leader lines, no callouts. No rounded corners, no gloss, no gradients, no grain or texture. One whole object only."""

# key, gem id, gem name, page title, what it makes, when to use it, prompt, example ids, slots (id, label, example)
GEMS = [
    dict(key="photo", id="18990566b986", name="Ferry - Brand Photography - 04 - Motion", title="Photography in motion",
         makes="A documentary photograph of a working plant: machinery sharp, people blurred by movement, Ferry's warm and slate split grade.",
         use="Hero bands, page headers, research articles, social posts.",
         before=PHOTO_BEFORE, prompt=PHOTO, after=PHOTO_AFTER,
         slots=[("who", "Who", "Two maintenance engineers"), ("where", "Where", "a bottling hall, between a filler and the labeller"), ("crop", "Crop", "4:5 portrait")],
         examples=["photography-in-motion-01", "photography-in-motion-02", "photography-kiln-walkway", "photography-mill-gangway"]),
    dict(key="cutaway", id="97c98ea51d85", name="Ferry - Illustration Style - 02 - Cutaway", title="Cutaway illustration",
         makes="An isometric machine with part of its housing removed, the working part in sage.",
         use="Beside copy about a process, a system or where something happens inside a plant.",
         prompt=CUTAWAY, slots=[("object", "Object", "an industrial label printer")],
         examples=["illustration-cutaway-02", "illustration-cutaway-05", "illustration-cutaway-06", "illustration-cutaway-08"]),
    dict(key="exploded", id="7ce3821047ea", name="Ferry - Illustration Style - 02 - Exploded", title="Exploded illustration",
         makes="An isometric object pulled apart along its assembly axis, one part in sage.",
         use="Beside copy about integration, building or what a system is made of.",
         prompt=EXPLODED, slots=[("object", "Object", "an operator control desk")],
         examples=["illustration-exploded-01", "illustration-exploded-02", "illustration-exploded-03", "illustration-exploded-04"]),
    dict(key="object", id="c0ba0871329b", name="Ferry - Illustration Style - 01 - Icons", title="Fine-line object",
         makes="A single object or small scene in fine line, with solid charcoal side planes and a sage focal point.",
         use="Small spot drawings in articles and on the careers site.",
         prompt=OBJECT, slots=[("object", "Object", "a vibration sensor on a pump housing")],
         examples=["illustration-object-sensor", "illustration-object-gear-motor", "illustration-object-control-cabinet", "illustration-object-field-backpack"]),
    dict(key="icon", id="4d151bcebb6f", name="Ferry - Icon style - 01", title="Icon",
         makes="One familiar icon metaphor drawn as a small isometric object with a heavy outline, legible at 48px.",
         use="Feature lists, cards and diagrams. One icon names one thing.",
         prompt=ICON, slots=[("object", "Concept", "a shift handover")], accent=True,
         examples=["icon-alarm", "icon-gauge", "icon-server-stack", "icon-magnifier"]),
]
GEM_BY_STYLE = {"Cutaway": "cutaway", "Exploded": "exploded", "Fine line": "object", "Icon": "icon", "In motion": "photo", "Documentary": "photo"}


def plain(text):
    """The prompt as a person reads it: blanks back in brackets, accent markers dropped."""
    import re
    text = re.sub(r"\[\[[^|\]]+\|([^\]]+)\]\]", r"[\1]", text)
    return text.replace("{{accent}}", "[INCLUDE ONLY IF THIS ICON CARRIES THE ACCENT:] ").replace("{{/accent}}", "")


def usable(g):
    """The prompt to paste into any chat: no gem-only setup, blanks in brackets, the follow-up offer kept."""
    return "\n\n".join(x for x in [plain(g["prompt"]), g.get("after")] if x)


def full(g):
    return "\n\n".join(x for x in [g.get("before"), plain(g["prompt"]), g.get("after")] if x)
