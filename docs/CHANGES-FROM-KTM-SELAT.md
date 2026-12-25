# Changes Najmi asked for on KTM Selat, to do here too

Najmi asked for these on KTM Selat on 23 December 2026, then asked for the same on LRT Laluan Ipoh. Skip any that are already done. Keep this project's own look, name and local details.

## The list

1. **Full stations.** Two tracks, ticket counter, amenities, and the parts a real station has.
2. **Gates in the middle.** A wide row of ticket gates sits in the middle of the station. The counter and ticket machines go to the left or right of it. Every station needs gates that are easy to see. Check that a parked train or a roof doesn't hide them. Keep them well back from the platform edge: Najmi noticed ours were too close. KTM Selat now has about 5 m of open platform in front of them, and rows of covered seats behind them.
   **Seats on the platforms too, with disabled people in mind.** Sheltered seats, priority seats with armrests, marked wheelchair spaces, and a tactile path from the wide gate, all clear of the tactile strip.
3. **A proper arrival side.** "Entry" also means where people first come in: a gerbang with the station name, parking for cars and motorbikes, a drop-off, and a clear path to the gates. Check that nobody has to cross the tracks to reach the gates.
4. **The whole area, not a circle.** On the station page, the land carries on to the horizon in place of the round base: fields, town, trees, road and tracks. Najmi said to try this first.
5. **Zooms.** Close views that show each station's personality, like the MRT Felda Bukit Ramun pictures: the building, the walls, the gates, the arrival side and local life, each with a short caption.
6. **Route line.** The bottom strip shows the train route itself, so you can see which station and phase you are in, not only a row of pictures.
7. **Map with progress.** Under the station text on the left, a map with the line lit up as far as the current station.
8. **Globe map and big station panel.** The map is a 3D globe, and the station card is a large panel beside the map, not a small box in the corner.
9. **Landing intro.** A scroll-driven opening, with ideas from 7ymera.github.io.
10. **Logo.** An original mark, not one that looks like an operator's own.
11. **Keep every design.** All design sheets and early concepts stay on the early concepts page.

## Quality

The benchmark is the `reference` branch of `7YMERA/ktmselat-my` (`reference/README.md`): soft edges, real plant shapes, textured ground, people and things that belong to the place, warm low sun. Match the quality, not the colours. 5 MB or less per station.

## How KTM Selat does it

- 2 and 3: `gates` and `railway` in `blender/stations.js`. The arrival side is drawn by the website, so models stay small.
- 4: `land` in `index.html` draws the ground, water, tracks, road, trees and houses around the model. Shared props are in one small file, `models/area.glb`. The model keeps its 40 m base.
- 5 to 7: the station page in `index.html`.

Items 2 to 7 are still being built on the branch `claude/intelligent-carson-1jxvs9` of `7YMERA/ktmselat-my`. Look there for the code, and wait for it to land before copying it.

## Check with Najmi first

- Which of 8, 9 and 10 to do here. They were asked for on KTM Selat, and this site may want its own version.
- Before merging into `main`, because that updates the live site.

## Train icon for signs: L1, picked by Najmi

A train coming out of Ipoh's limestone hills, with "Ipoh" underneath. It is the partner to KTM Selat's tiger icon.

- `concepts/train-icon-L1.svg`: main version. `concepts/train-icon-L1-small.svg`: simpler, for about 48 px and below.
- `concepts/train-icons.jpg`: the sheet with all three options, for the early concepts page.
- Colours: grey `#5f6b70`, white, and lamps `#f0b429`. Keep it off red, so it isn't mixed up with KTM Selat's orange-red `#d9482b`.
- On a sign: a grey pill with the icon and "Ipoh" in white, next to "LRT Laluan Ipoh" and "LRT IPOH LINE".
- It is an original drawing. Don't copy the train icon used on real Klang Valley signs.
- Najmi hasn't said whether it should also replace the site's current logo, `icon.svg`. Ask first.
