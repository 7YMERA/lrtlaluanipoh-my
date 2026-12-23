# LRT Laluan Ipoh handoff

Updated 23 December 2026. The site is live, with all nine stations in 3D. The sister site, https://github.com/7YMERA/ktmselat-my, has the story of the wider network.

## Start here: builder tasks

The site is live at https://lrtlaluanipoh-my.vercel.app, built from `main`.

| # | Task | Status |
|---|---|---|
| 1 | Deploy to Vercel | Done by Najmi. The live page and models load |
| 2 | Links between this site and KTM Selat | Done. Both sites are live and link to each other |
| 3 | Test on a real iPhone and a mid-range Android: turning, pinching, tapping, opening many stations in a row | **To do.** Only checked in an emulated 390 px phone |
| 4 | Shrink the models | Done with Meshopt: 0.24 to 0.38 MB each, from 2.1 to 2.7 MB. Compared with the originals by day and evening, they look the same |
| 5 | News on Ipoh's LRT plan newer than August 2022 | Done, see section 4. **Still open:** does the gazetted plan keep the LRT routes? Ask the city council |
| 6 | Student numbers for UTP and UiTM Perak | Done, see section 3. There is still no passenger forecast |
| 7 | Sharing image and icon | Done: `share.jpg`, `icon.svg`, `icon-180.png`. Once live, send the link in WhatsApp to check it |
| 8 | Bring the nine stations up to KTM Selat's newer quality standard | **Ask Najmi first.** See section 6 |

**Ask Najmi before doing these**

- 3D models for the bus stops (Bota, Ayer Tawar, Manjung, Lumut jetty). They are map pins only for now.
- A cost estimate. None has been made, so don't publish a number without a source.
- Changing the name, route or station list. Those are his decisions.

**Don't change without a reason:** the name LRT Laluan Ipoh, the "Independent concept" line, the imagery credit, rail first and bus second, and Siputeh's blank wall.

**For every change:** follow `CLAUDE.md`, test at 390 px and on desktop with the console open, and update this file.

## 1. How it came about

1. KTM Selat's Phase 4 needed a way to serve Seri Iskandar, which is inland. First idea: a branch to Batu Gajah.
2. Najmi said it should be **its own service with transfers, like Chan Sow Lin**, on the ground, mainly for students.
3. He extended it to **Manjung to Ipoh, on the ground like LRT Ampang**, as "LRT Ipoh", with its own website.
4. A check found that **Ipoh already has a draft LRT plan**, so "LRT Ipoh" sounds like the city's project, and a fast train over all 70 km is hard to justify at the quieter Manjung end.
5. Najmi approved the revised version below. It was briefly "LRT Laluan Kinta"; he chose **LRT Laluan Ipoh** because people recognise Ipoh. It also matches the repo name.

Since the name is close to the city's own plan, always keep the "Independent concept, not an official project" line.

## 2. The line

**Stage 1, light rail, about 32 km:** Ipoh, Menglembu, Lahat, Pusing, Siputeh, Tronoh, UTP, Seri Iskandar, UiTM Perak.

**Stage 2, express bus, about 39 km:** Seri Iskandar, Bota, Ayer Tawar, Manjung, and optionally Lumut jetty. Keep land for rail, and build it when the buses are regularly full.

- **Transfers:** ETS and KTM at Ipoh; KTM Selat at Manjung
- **Shared with the city's draft plan:** Ipoh to Lahat. The city route then goes to Batu Gajah; this one goes to the campuses

## 3. How it would run

- Trains reach 100 to 120 km/h. LRT Ampang's 60 to 80 km/h is too slow for these gaps
- Every 10 to 15 minutes at busy times; the bus every 30 to 60 minutes, timed to the train
- Two or three cars, road crossings with barriers, bridges only at busy roads
- Ipoh to Seri Iskandar (30 km) in about 36 minutes, assuming a 50 km/h average. A trackless tram at the 35 km/h listed for Kuching would take about 51

These are estimates, not a worked timetable. There is no cost estimate or passenger forecast.

**Students near the line:** about 16,000. Read on the universities' own pages, 23 December 2026:

- UTP: "around 7,500" and "around 7,994" both appear on the same page, so the site says 7,500 to 8,000
- UiTM Seri Iskandar: 8,745 (8,397 full-time, 348 part-time), in UiTM's September 2025 data

## 4. The city's draft plan

- Ipoh City Local Plan 2035 (2021 draft): Meru Raya, Ipoh, Menglembu, Station 18, Lahat, Batu Gajah, 30 km; and Bandar Sunway, Ipoh, Simpang Pulai, 28 km
- In August 2022 the Menteri Besar said it was only being researched for future needs. That month the mayor also said a private company was studying a trackless tram (ART) instead, due by January 2023. No result was found
- **The local plan was gazetted on 19 October 2023** (Perak gazette no. 5040), according to the council's October 2025 report on changes to it. We haven't seen the gazetted text, so we don't know if it kept the LRT routes. That report doesn't mention LRT. A second round of changes was on public display from 15 October to 13 November 2026; its contents weren't checked
- In September 2026 the Menteri Besar listed ETS, Komuter, bus, taxi and e-hailing for Ipoh Sentral. The report we read doesn't mention an LRT
- The dotted white line on the map is drawn by hand from the place names. It is not the official alignment

## 5. The old railway

A tin line ran from Ipoh to Tronoh. It opened in 1908 to 1909 and closed in 1943 under the Japanese occupation, when its track was taken for the Burma to Siam Railway. Much of the route has probably been built over, so call it a guide, not ready-made land.

## 6. How the site works

- One 3D canvas moves between the landing page, the map card and the station view
- Addresses: `#map`, `#trains` (How it runs), and `#tronoh` and so on
- Map size in code is 1200 by 982. Station `x` and `y` in `data.js` are percentages of it. `map.jpg` covers EPSG:3857 11190948, 459115 to 11264419, 519227
- A station with `bus: 1` has no 3D model
- At most four models stay in memory, so phones don't run out
- `three.js` 0.147 and the Meshopt decoder are in `vendor/`; fonts are in `fonts/`

**Changing a station**

- By hand: open `blender/blend/<slug>.blend`, edit, and export a GLB to `models/<slug>.glb`
- By script: edit `blender/stations.js`, then from `blender/` run `python3 export_drafts.py "Tronoh"` and `python3 build.py tronoh 20`. This overwrites the `.blend`
- Then shrink it: `npx gltfpack@1.3 -i <slug>.glb -o small.glb -cc -km -vpf -ce ext`, and replace the original. Keep `-km` (lamps and plants are found by material name) and `-vpf` (plants sway in metres)
- `thumbs/` are crops of `docs/renders/`; remake them if a station changes a lot

**Quality standard:** KTM Selat's newer stations set the bar: soft edges, real plant shapes, two-tone ground, people, traffic and things that belong to the place, warm low sun. See section 7 of its handoff and its `reference` branch. Our nine are still the earlier, simpler style. Match the quality, not the colours. KTM Selat has its own copy of the Seri Iskandar model, so update both.

## 7. Check before going public

- **"LRT" is what Prasarana calls its lines.** Avoid its logos and colours, and keep the "Independent concept" line on the landing page
- **Station ideas and local details are unverified.** Check them with people in each town
- **The old Ipoh station and the Tronoh dredge are simplified from general knowledge**, not measured or traced
- **Don't copy UTP's or UiTM's buildings or logos.** The models don't
- **Satellite imagery:** confirm Esri's terms for a public site
- **Real people in murals** need permission

## 8. Notes for the tasks

- Residents should choose the walls, starting with Siputeh, which is left blank for them.
- `docs/maps/` holds early drawings with rail all the way to Manjung and the old name. The site's own map is the current one.

## 9. Sources

- Draft LRT routes: https://www.bernama.com/en/general/news.php?id=2023959
- 2022 statement: https://www.malaymail.com/news/malaysia/2022/08/17/perak-mb-proposed-lrt-project-in-ipoh-only-undergoing-research-for-future-needs/23220
- Local plan gazette date (page 1 of the report): https://www.mbi.gov.my/images/pdf/LAPORAN__ADDENDUM_DRAF_RT_BANDARAYA_IPOH_2035_PENGUBAHAN011025.pdf
- Second round of changes: https://mbi.gov.my/pusat-media/pengumuman/jemputan-ke-program-publisiti-draf-rancangan-tempatan-bandaraya-ipoh-2035-pengubahan-2
- Trackless tram study: https://www.thestar.com.my/metro/metro-news/2022/08/23/city-council-exploring-autonomous-rail-option-for-ipoh
- Ipoh Sentral, September 2026: https://www.malaymail.com/news/malaysia/2026/09/08/no-private-land-acquisition-for-ipoh-sentral-so-far-says-perak-mb/234370
- UTP students: https://www.utp.edu.my/about-us/facts-figure/
- UiTM students: https://uitm.edu.my/index.php/en/component/sppagebuilder/page/64
- Ipoh Sentral: https://www.scoop.my/news/267530/ipoh-sentral-tod-set-to-drive-citys-growth-and-transformation/
- Kuching trackless tram: https://wikipedia.com/wiki/Kuching_Line and https://bernama.com/en/region/news.php?id=2646970
- Ipoh to Tronoh line: https://freemalaysiatoday.com/category/leisure/2024/06/20/long-forgotten-ipoh-tronoh-line-was-once-malayas-busiest
- Its dates and stations: https://searail.malayanrailways.com/Penang-Perak/PSR.htm and https://www.therakyatpost.com/?p=859286
- LRT Ampang speeds: https://en.wikipedia.org/wiki/Ampang_and_Sri_Petaling_lines
- KTM Komuter in Perak: https://railtravelstation.com/ktm-berhad/ktm-komuter/ktm-komuter-perak-missing-link/
