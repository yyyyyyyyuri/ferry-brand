# Ferry brand guide

The brand guide for Ferry: rules, components, assets, templates, image prompts and agent files, as a static site.

Live for now at **https://yyyyyyyyuri.github.io/ferry-brand/**. The home for it is **brand.deployferry.io**, once it is approved.

## Build

```
python3 build/build.py
```

The generator in `build/` writes every page (`<path>/index.html`), `design.md`, `llms.txt`, `catalog.json`, `ferry.css` and the component markdown. Edit `build/*.py`, never the generated HTML. The files edited by hand are `ferry.js`, `guide.js` and `guide.css`.

Python 3 with Pillow is all it needs. Preview it with any static server, for example `python3 -m http.server 8781`.

## Moving it to Ferry and brand.deployferry.io

1. **Move the repo.** On GitHub, use Settings, Transfer to the Ferry organisation. You can also push this repo to a new Ferry repo instead. Either way, everything the site needs is in the repo.
2. **Turn on Pages.** In the new repo, go to Settings, Pages and deploy from the `main` branch, root folder.
3. **Point the domain.** In DNS for deployferry.io, add a CNAME record `brand` pointing to `<ferry-org>.github.io`.
4. **Add the domain to the repo.** Run these commands:
   ```
   echo brand.deployferry.io > CNAME
   ```
   Then, in `build/kit.py`, set `DOMAIN_LIVE = True`, and rebuild:
   ```
   python3 build/build.py
   ```
   Commit the changes and push. Every link in the guide, `design.md`, `llms.txt` and `catalog.json` now points at brand.deployferry.io.
5. **Turn on HTTPS.** In Settings, Pages, tick Enforce HTTPS once the certificate is issued. This usually takes a few minutes.

If the repo ends up under another GitHub Pages address before the domain is live, change `GITHUB` in `build/kit.py` to that address and rebuild.

## Not in this repo, on purpose

- The business card PDF and the letterhead file, because they contain staff names, phone numbers and an email address.
- Platform videos with customer branding.
