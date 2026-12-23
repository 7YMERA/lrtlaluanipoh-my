# Reference: the standard for images and 3D builds

`mrt-felda-bukit-ramun/` is the benchmark. New stations, renders and posts should look at least this good. Match the quality, not the colours: each project keeps its own palette.

Independent concept. Not an MRT Corp, Prasarana, KTMB or FELDA project.

## What's here

| Folder | Contents |
|---|---|
| `renders/` | Full-size PNGs. `01-hero-tagged.png` shows the "Concept" label in place |
| `blend/` | Editable Blender files (made with Blender 5.3): the station with one camera per picture, and pakcik's portrait |
| `models/` | GLB of the station on its disk, about 9 MB. Ground textures are flattened to plain colours |
| `post/` | Finished Instagram slides, Reel, captions, alt text and sources |
| `scripts/` | The code that built everything |

## The standard

**Model**
- Built in metres. Disk radius 38 m, track along x, front faces -y.
- Every hard edge has a small bevel. Nothing is a bare box.
- Plants are real shapes: each oil palm has 34 fronds with separate leaflets, old frond bases on the trunk and fruit bunches. Use 4 variants, then vary size and rotation.
- Repeated objects share one mesh, which keeps the files small.
- Ground, road and concrete get two-tone noise, never one flat colour.

**Story**
- The place comes first. The surroundings must be visible in the main picture.
- Include people and things that belong there, doing something: a lori sawit, pakcik at the barrier, a cow under a sign that allows cows.
- At least one detail comes from a checked fact. Here it is the pineapples (Utusan Malaysia, 7 June 2023).
- Funny but kind. Never mock the place or its people.

**Light and camera**
- One warm, low sun plus soft blue sky light.
- Cycles with denoising: 80 samples for the main picture, 56 for the rest. AgX, Medium High Contrast.
- Main picture from above at an angle, with empty sky for the headline. Add close-ups at eye level.

**Pictures for posting**
- 1080x1350 slides, 1080x1920 Reels. About 20 words a slide, one point each.
- "Concept" label on every picture and video that gets posted. The PNGs in `renders/` are clean originals, so label them before posting.
- No official logos. Costs and distances are marked as rough, with sources.

## Rebuild

Run from `mrt-felda-bukit-ramun/scripts/`:

```
pip install bpy opencv-python numpy playwright && playwright install chromium
python3 station.py hero 1080 1350 80            # or s2 s4 s5 s6 s7 s8 at 1080 900 56
python3 portrait.py 1080 72 "$PWD/out/face.png"
python3 save_blend.py                           # overwrites the .blend and GLB
python3 export_reel.py && python3 reel/film.py "range(0,360)" && python3 reelcut.py
```

- When using several views in one command, put `s2` last, because it hides the station.
- `slides.py` lays out the slides from `out/hero.png`, `out/s2.png` to `out/s8.png` and `out/sek.png` (from `teaser_sekinchan.py`).
- Fonts: Archivo Black and Inter.
- **`save_blend.py` overwrites hand edits.** Stop using it once you have edited a `.blend`.

`08-sekinchan-teaser.png` uses the Sekinchan model from the KTM Selat repo.
