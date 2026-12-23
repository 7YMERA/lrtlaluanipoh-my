# LRT Laluan Ipoh handoff

Updated 23 December 2026. The first version of the site is live, with all nine stations in 3D. The sister site, https://github.com/7YMERA/ktmselat-my, has the story of the wider network.

## For the agent taking over

This project now has its own agent. KTM Selat is worked on separately, in https://github.com/7YMERA/ktmselat-my. Work only in this repo; read the other one for reference.

**Where things stand (checked 23 December 2026)**

- The site is live at https://lrtlaluanipoh-my.vercel.app and its models load. Vercel publishes `main`, so anything merged there goes public
- All nine rail stations have a 3D model, a `.blend`, a render and a thumbnail. They are 2.1 to 2.7 MB each and not compressed
- Every station has one track, one platform and simple trees. No ticket counter, gates or toilets yet
- KTM Selat links here from its "How it runs" page, and shows a copy of this repo's Seri Iskandar model

## Start here: builder tasks

Work in this order. Tasks 1 to 3 are small and copy fixes that already work in KTM Selat.

| # | Task | How | Done when |
|---|---|---|---|
| 1 | Fix pinching the map when a finger lands on a station pin | In `index.html`, the map's `pointerdown` returns early on any button, so that finger is ignored. KTM Selat's version lets pins join the pinch and cancels the click after a drag | Pinching works with a finger on a pin, and a tap still opens the card |
| 2 | Shrink the models | Copy `blender/shrink.mjs` and `vendor/meshopt_decoder.js` from KTM Selat, load the decoder in `index.html` and pass it to `GLTFLoader`. Setup is at the top of `shrink.mjs`. Keep material names: `glow` and `plants` matter | Every model is under 1.5 MB, or 5 MB after task 5, and looks the same |
| 3 | Free old models from memory | See `trim()` in KTM Selat's `index.html`. It keeps four stations | Opening all nine in a row doesn't slow a phone |
| 4 | Add a sharing image and an icon | 1200 by 630 `share.jpg`, plus `og:` tags with the full address. Use this project's own colours | A link shows a picture in WhatsApp |
| 5 | Rebuild the stations as full, working stations | See "Full stations" below. Do one, show Najmi, then the rest | All nine follow the checklist |
| 6 | Test on a real iPhone and a mid-range Android | Needs Najmi's phones | Turning, pinching and tapping work, and nothing crashes |
| 7 | Look for news on Ipoh's draft LRT plan newer than August 2022 | Section 4 | Section 4 and "How it runs" are up to date, with a source |
| 8 | Find official student numbers for UTP and UiTM Perak | Universities' own pages or annual reports | "Unknown demand" on the site is replaced with sourced numbers |

### Full stations

On 23 December 2026 Najmi asked for KTM Selat's stations to be "full fledged": double track, ticket counter, amenities, and a design as good as a real station. He asked for it there, not here, so **confirm he wants the same for the light rail before starting task 5.**

What KTM Selat's stations now have, and what probably fits here:

| Part | KTM Selat | Suggested for this line |
|---|---|---|
| Tracks | Two, electrified | Two, with light overhead wire |
| Platforms | Two, high | Two, low and level with the tram-style floor |
| Crossing the track | Covered footbridge with lifts | A level crossing with barriers, since the line runs on the ground |
| Tickets | Counter with staff, machines, gates | Machines and a small counter. Gates only at Ipoh |
| Amenities | Toilets, accessible toilet, baby care, surau, kiosk | Toilets and surau at main stops, a shelter and kiosk at small ones |
| Access | Tactile strips, wide gate, ramps, lifts | Tactile strips and ramps |
| Street | Road, bus, motorbikes, bicycles | The same, plus the express bus at Seri Iskandar |

The code is in KTM Selat's `blender/stations.js`, under "the working station". `STYLE` gives each station's colours and size, and `railway`, `tickets` and `amenities` build the parts. Both projects started from the same helpers, so the parts can be copied across. **Change the colours:** this project uses limestone, tin grey, oxide red and coffee brown.

**Quality to match:** the `reference` branch in KTM Selat (`reference/README.md`): soft edges, real plant shapes, textured ground, people and things that belong to the place, warm low sun. Aim for 5 MB or less per model.

**Model rules the site relies on:** disk radius 40 m, station centred, track in front. Materials named `glow` light up in the evening, and `plants` sway.

**Seri Iskandar is shared.** If its model changes, tell Najmi, so KTM Selat's copy can be updated too.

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

## 4. The city's draft plan

- Ipoh City Local Plan 2035 (draft): Meru Raya, Ipoh, Menglembu, Station 18, Lahat, Batu Gajah, 30 km; and Bandar Sunway, Ipoh, Simpang Pulai, 28 km
- In August 2022 the Menteri Besar said it was only being researched for future needs. Check for anything newer before promoting this
- The dotted white line on the map is drawn by hand from the place names. It is not the official alignment

## 5. The old railway

A tin line ran from Ipoh to Tronoh. It opened in 1908 to 1909 and closed in 1943 under the Japanese occupation, when its track was taken for the Burma to Siam Railway. Much of the route has probably been built over, so call it a guide, not ready-made land.

## 6. How the site works

- One 3D canvas moves between the landing page, the map card and the station view
- Addresses: `#map`, `#trains` (How it runs), and `#tronoh` and so on
- Map size in code is 1200 by 982. Station `x` and `y` in `data.js` are percentages of it. `map.jpg` covers EPSG:3857 11190948, 459115 to 11264419, 519227
- A station with `bus: 1` has no 3D model
- `three.js` 0.147 is in `vendor/`; fonts are in `fonts/`

**Changing a station**

- By hand: open `blender/blend/<slug>.blend`, edit, and export a GLB to `models/<slug>.glb`
- By script: edit `blender/stations.js`, then from `blender/` run `python3 export_drafts.py "Tronoh"` and `python3 build.py tronoh 20`. This overwrites the `.blend`
- `thumbs/` are crops of `docs/renders/`; remake them if a station changes a lot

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
- Ipoh Sentral: https://www.scoop.my/news/267530/ipoh-sentral-tod-set-to-drive-citys-growth-and-transformation/
- Kuching trackless tram: https://wikipedia.com/wiki/Kuching_Line and https://bernama.com/en/region/news.php?id=2646970
- Ipoh to Tronoh line: https://freemalaysiatoday.com/category/leisure/2024/06/20/long-forgotten-ipoh-tronoh-line-was-once-malayas-busiest
- Its dates and stations: https://searail.malayanrailways.com/Penang-Perak/PSR.htm and https://www.therakyatpost.com/?p=859286
- LRT Ampang speeds: https://en.wikipedia.org/wiki/Ampang_and_Sri_Petaling_lines
- KTM Komuter in Perak: https://railtravelstation.com/ktm-berhad/ktm-komuter/ktm-komuter-perak-missing-link/
