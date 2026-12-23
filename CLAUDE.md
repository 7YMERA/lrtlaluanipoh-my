# LRT Laluan Kinta

Read `docs/HANDOFF.md` first. It has the story, decisions and next steps.

- Static site, no build step. Serve with `python3 -m http.server`; models don't load from `file://`.
- All site code is in `index.html`; station content is in `data.js`. `data/` is the clean reference copy and isn't loaded by the site, so change both.
- Keep its own look: limestone, tin grey, oxide red, coffee brown. Don't reuse KTM Selat's colours.
- `blender/build.py` overwrites `.blend` and GLB files. Never run it on a station that was edited by hand.
- Test at 390 px wide as well as desktop, and check the browser console.
- English only unless asked. Plain, short wording.
- Keep the "Independent concept" line and the imagery credit.
- Don't invent local facts. If a detail about a town is unsure, say so.
- No Claude co-author or "Generated with" lines in commits or pull requests.
