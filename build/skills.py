"""Claude Code skills for the Ferry brand: source folders in skills/, zipped into downloads/skills/ and listed on resources/skills/."""
import zipfile
from kit import *
from loop_prompt import PROMPT

SKILLS = [
    ("ferry-figure", "Ferry figure", "/ferry-figure a valve with a handwheel",
     "Draws one isometric object in the Ferry illustration style as live 3D: flat faces lit from the upper left, an ink outline, one sage part. It ships as one HTML file that reacts to the pointer, and it is the object the brand films move the camera around.",
     "Built on the Hairline engine by Lucas Markes (MIT licence)."),
    ("ferry-brand-film", "Ferry brand film", "/ferry-brand-film a pull-out from a valve to the whole unit",
     "Makes a silent brand film the way the conference loop was made: Ferry figures and one camera moving around them. It asks what to show, how long and how energetic, then shows stills before any motion.",
     "Needs ferry-figure installed too."),
    ("ferry-demo-film", "Ferry product film", "/ferry-demo-film a line stop on Line 7, read and fixed",
     "Makes a product demo film like the ones on the website: a hand-built product screen, camera zooms, isolation, a drawn cursor and a seamless loop, rendered frame by frame.",
     ""),
]


def _write_brand_film():
    d = ROOT / "skills" / "ferry-brand-film"
    d.mkdir(parents=True, exist_ok=True)
    head = ('---\nname: ferry-brand-film\ndescription: Use when someone asks for a Ferry brand film, booth loop, '
            'hero loop or any film of Ferry objects with a moving camera, or runs /ferry-brand-film. Builds the objects with '
            'the ferry-figure skill and moves one camera around them, as the Ferry conference loop was made.\n'
            'argument-hint: "[idea]"\n---\n\n# Ferry brand film\n\n')
    (d / "SKILL.md").write_text(head + PROMPT + "\n")


def _zip(name):
    src = ROOT / "skills" / name
    out = ROOT / "downloads" / "skills" / f"{name}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file() and f.name != ".DS_Store":
                zi = zipfile.ZipInfo(f"{name}/{f.relative_to(src)}", (2026, 1, 1, 0, 0, 0))
                zi.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(zi, f.read_bytes())
    return f"downloads/skills/{name}.zip"


def build_skills():
    _write_brand_film()
    tiles = []
    for key, title, eg, what, note_ in SKILLS:
        rel = _zip(key)
        cmd = f"curl -L {SITE}/{rel} -o /tmp/{key}.zip && unzip -o /tmp/{key}.zip -d ~/.claude/skills/"
        tiles.append(f'<div class="g-tile"><h3>{title}</h3><div class="g-meta">ZIP · {human((ROOT / rel).stat().st_size)} · <code>/{key}</code></div><p>{what}</p>'
                     + (f'<p class="ferry-small ferry-muted">{note_}</p>' if note_ else "")
                     + f'<p class="ferry-small">For example: <code>{E(eg)}</code></p>'
                     + f'<div class="g-acts">{dl(rel, "ZIP")}{copytext(cmd, "Copy install command")}</div></div>')
    body = (sec("Skills", grid(tiles, 3), sub="Skills for Claude Code. Each one carries a Ferry way of making something, so you get the Ferry result without knowing every rule.")
            + sec("Install one", rules([
                "<b>Copy the install command</b> and run it in a terminal, or download the ZIP and unzip it into <code>~/.claude/skills/</code> (every project) or <code>.claude/skills/</code> inside one project.",
                "<b>Restart Claude Code</b>, then type the skill's name with your idea, for example <code>/ferry-figure a pump</code>.",
                "<b>No Claude Code?</b> The brand film and product film prompts on <a class=ferry-link href=~/resources/motion/#make>Brand films</a> and <a class=ferry-link href=~/resources/product/films/#make>Product films</a> work in any AI coding agent.",
                "<b>Every skill asks first</b> and shows you stills or a look sheet before it makes the final thing."])))
    page("resources/skills/", "Skills", "Resources", "Claude Code skills that make Ferry figures, brand films and product films the Ferry way.", body,
         kw="claude code skill agent figure film video install", short="Skills")
