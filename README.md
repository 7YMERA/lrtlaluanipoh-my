# LRT Laluan Ipoh

A concept light rail from Ipoh to Seri Iskandar, with an express bus on to Manjung. An independent idea by Najmi, not an official project.

The site has a landing page, a satellite map, nine 3D stations you can turn, a page on how the line runs, and an early concepts page that shows how the designs changed.

**Run it:** `python3 -m http.server`, then open http://localhost:8000. The 3D models don't load if you open the file directly.

**Deploy:** import the repo in Vercel with the preset "Other" and no build command.

- `index.html`: the whole site
- `concepts/`: design sheets for the early concepts page
- `data.js`: stations and map lines used by the site
- `models/`, `thumbs/`, `map.jpg`: what it loads
- `blender/`: the editable `.blend` files and the scripts that made them
- `data/`: clean reference copies
- `docs/HANDOFF.md`: the full story, decisions and next steps

Sister project: https://github.com/7YMERA/ktmselat-my
