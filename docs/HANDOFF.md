# LRT Ipoh handoff

Written 23 December 2026. Nothing is built here yet. The sister site at https://github.com/7YMERA/ktmselat-my is built and is the pattern to follow. Its handoff has the full story of the wider network.

## 1. How it came about

1. KTM Selat's Phase 4 needed a way to serve Seri Iskandar, which is inland. First idea: a branch to Batu Gajah.
2. Najmi said it should be **its own service with transfers, like Chan Sow Lin**, and that a ground-level light rail is enough, since riders are mainly students.
3. He then extended it: **LRT Ipoh, Manjung to Ipoh, on the ground like LRT Ampang**, meeting KTM Selat at Manjung.
4. He decided it should have its own website.

An older suggestion, reopening the Teluk Intan to Tapah Road branch (opened 1893, closed around 1989), was dropped when this line took over that job.

## 2. The line

About 70 km, 12 stations: **Manjung**, Ayer Tawar, Bota, UiTM Perak, Seri Iskandar, UTP, Tronoh, Siputeh, Pusing, Lahat, Menglembu, **Ipoh**.

- **Transfers:** KTM Selat at Manjung; ETS and KTM at Ipoh
- **Optional:** 7 km or so further to Lumut jetty for the Pangkor ferry
- **Not included:** Batu Gajah, which already has a KTM station

## 3. How it would run

LRT Ampang runs at about 60 km/h, 80 at most. Over 70 km that is too slow to beat a car. So keep the ground-level style, but use trains that reach **100 to 120 km/h**, for roughly an hour end to end.

| Service | Route | How often |
|---|---|---|
| City | Ipoh to Seri Iskandar, all stops | Every 10 to 15 minutes at busy times |
| Coast | Ipoh to Manjung, skipping smaller stops | Every 30 to 60 minutes |

- Two or three-car trains, road crossings with barriers, bridges only at busy roads
- Two tracks near Ipoh; one track with passing points may be enough on the coast side
- **Build Ipoh to Seri Iskandar first.** It is under half the line, has the city and both campuses, and works even if KTM Selat's Phase 4 never happens
- **Main risk:** semester breaks. Serve locals too, run fewer trains in breaks, and include the line in a student pass

These are suggestions, not a worked timetable. No cost estimate has been made.

## 4. The story to tell

**This railway existed.** A tin-mining line ran from Ipoh through Menglembu, Lahat, Papan, Pusing and Siputeh to Tronoh. It opened in 1908 to 1909 and closed in 1943 under the Japanese occupation, when its track was taken for the Burma to Siam Railway. It never came back.

LRT Ampang also reused an old KTM branch, so there is a precedent. Much of the Tronoh route has probably been built over, so call it a guide, not ready-made land.

## 5. The website to build

Same flow as KTM Selat: **landing page, real satellite map, then stations you can rotate like a hero in MLBB, with their surroundings.** Reuse its viewer code, but give it its own look.

- **Look:** tin, limestone and old Ipoh. Suggested palette: limestone white, tin grey, oxide red, white-coffee brown. Avoid KTM Selat's teal and yellow.
- **Opening scene:** a light rail train passing limestone hills and a tin dredge
- **Map:** zoom to Perak. Fetch sharper satellite tiles for lon 100.55 to 101.20, lat 4.10 to 4.70, and confirm the imagery terms
- **Pages:** landing, map, station view, how it runs, the 1909 line then and now
- **Models:** all 12 stations. Ideas are in `data/stations.json`. Good first four: Tronoh (tin dredge), Ipoh, Seri Iskandar, Menglembu
- **Train:** a shorter light rail set, different from the KTM Selat train
- **Link** both sites to each other at Manjung

**Steps**

1. Copy `index.html`, `vendor/` and the `data.js` structure from `ktmselat-my`.
2. Replace the data using `data/stations.json` and `data/routes.geojson`.
3. Model stations in Blender. `tools/` has the scripts; `tools/stations.js` holds the helpers (roofs, palms, people, murals) and KTM Selat's stations as examples.
4. Export to `models/<slug>.glb`, then test on desktop and phone.
5. Deploy on Vercel as a static site: preset Other, no build command.

## 6. Check before going public

- Keep a clear "Independent concept" line on the landing page. "LRT" is what Prasarana calls its lines, so avoid its logos and colours.
- Station ideas and local details are unverified. Check them with people from each town.
- Don't copy UTP's or UiTM's buildings or logos.
- Real people in murals need permission.

## 7. Sources

- The Ipoh to Tronoh line: https://freemalaysiatoday.com/category/leisure/2024/06/20/long-forgotten-ipoh-tronoh-line-was-once-malayas-busiest
- Opening and closing dates: https://searail.malayanrailways.com/Penang-Perak/PSR.htm
- Stations on the old line: https://www.therakyatpost.com/?p=859286
- LRT Ampang speeds: https://en.wikipedia.org/wiki/Ampang_and_Sri_Petaling_lines
- Teluk Intan branch: https://www.malaysia-traveller.com/Great-Malaysian-Railway-Journeys-Teluk-Intan.html
