# LRT Ipoh

Read `docs/HANDOFF.md` first. The site isn't built yet; the finished pattern is https://github.com/7YMERA/ktmselat-my

- Static site, no build step. Models don't load from `file://`, so use a local server.
- Give it its own look. Don't reuse KTM Selat's colours.
- `tools/build.py` overwrites `.blend` and GLB files. Never run it on a station that was edited by hand.
- Test at 390 px wide as well as desktop, and check the browser console.
- English only unless asked. Plain, short wording.
- Keep an "Independent concept" line and credit the satellite imagery.
- Don't invent local facts. If a detail about a town is unsure, say so.
- No Claude co-author or "Generated with" lines in commits or pull requests.
