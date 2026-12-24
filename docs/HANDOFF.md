# LRT Laluan Ipoh handoff

Updated 23 December 2026. The sister site, https://github.com/7YMERA/ktmselat-my, has the story of the wider network.

## For the agent taking over

This project has its own agent. KTM Selat is worked on separately, in https://github.com/7YMERA/ktmselat-my. Work only in this repo; read the other one for reference.

- The site is live at https://lrtlaluanipoh-my.vercel.app. Vercel publishes `main`, so anything merged there goes public
- All nine rail stations are full stations: two tracks, two low platforms, gates, amenities, an arrival plaza and street life
- **How you cross** (Najmi, 23 December 2026): go up or down first, through one wide gate row in the middle, then choose a platform. Decks at Menglembu, Lahat, Tronoh, UTP, Seri Iskandar and UiTM Perak; underground gates in a sunken court at Pusing; ground level at Siputeh, which is small. **Najmi loves the level crossing with the barriers: keep it at Ipoh, Pusing and Siputeh**
- **Ipoh is the interchange** (Najmi's favourite idea, 23 December 2026). The LRT comes out of a tunnel and ends at buffers in a sunken garden, 5 m down. You walk round the end of the tracks to either platform. The gates lead into one hall, with stairs and lifts up to the KTM and ETS platforms beside the 1917 station. In the code it is `term` in `STYLE` and `terminus`. Not designed yet: how KTM tickets are checked, and where the tunnel starts
- **No round plate** on the website: the land carries on to the horizon. Najmi wants everything outside the station kept light, so phones don't lag
- The list of changes shared with KTM Selat is `docs/CHANGES-FROM-KTM-SELAT.md` on the branch `claude/intelligent-carson-1jxvs9`. Done here: 1 to 7 and 11. Najmi hasn't picked yet: globe map, scroll intro, logo
- **Every platform is made with disabled people in mind** (Najmi, 23 December 2026): shelter, priority seats with armrests, marked wheelchair spaces, and a tactile path from the wide gate. Keep this on every station
- **Every station has a pick-up loop** (Najmi, 24 December 2026: "should have a road to pick up"): in from the road, a covered drop-off kerb on the left, round a planted island and back out, with an accessible bay on the far side. A road must never just stop at a station
- The pictures in `docs/renders/` were made before the pick-up loops and the UTP move. Render them again when convenient
- **The landing page is the inside of the train** (Najmi, 24 December 2026: "uniquely unique, in LRT context"). The doors shut while the next station loads, so the ride hides the wait, then open on the live 3D station. The code is `ride`, `board` and `led` in `index.html`; the scenery in the windows is drawn there too. The chimes are our own notes and stay off until someone taps "Sound off"
- **One day along the line:** `HOURS` in `index.html` sets the light for each stop, sunrise at Ipoh to night at UiTM Perak. The landing page and the nine thumbnails (`thumbs/`, 480 x 320) share it. It's mood, not a timetable, so don't print clock times
- **UTP's station is inside the campus** (Najmi, an alumnus, 24 December 2026). It sits at about 4.382 N, 100.9718 E, on wooded land across the main campus road from the Learning Hub, checked on satellite pictures and OpenStreetMap. Chancellor Hall is about 200 m away and Village 1 about 650 m, in a straight line. The detour adds about half a kilometre. A covered walk leads to student villages. The land's real status is unknown, and it would need UTP's agreement
- The "Early concepts" page (`#concepts`) shows every design stage, oldest first. Najmi wants old designs kept there so they can look back. **Add new sheets to it, and never delete old ones**

## Start here: builder tasks

| # | Task | Status |
|---|---|---|
| 1 | Test on a real iPhone and a mid-range Android: turning, pinching, tapping, opening many stations in a row | **To do, needs Najmi's phones.** Only checked in an emulated 390 px phone |
| 2 | Check the sharing picture | **To do.** Send the link in WhatsApp |
| 3 | Does the gazetted city plan keep the LRT routes? | **Open.** Ask the city council. See section 4 |
| 4 | KTM Selat shows a copy of the Seri Iskandar model | **To do there.** Ours has changed, so its copy is now the old version |
| 5 | Check the local details with people in each town | **To do.** See section 7 |
| 6 | Accessible platforms, close-up stops, route strip, progress map, full stations, decks and sunken courts, land to the horizon, early concepts page, smaller models, memory limit, pinch fix, sharing image, icon, student numbers, plan news | Done |

**Ask Najmi before doing these**

- 3D models for the bus stops (Bota, Ayer Tawar, Manjung, Lumut jetty). They are map pins only for now.
- A cost estimate. None has been made, so don't publish a number without a source.
- Changing the name, route or station list. Those are Najmi's decisions.

**Don't change without a reason:** the name LRT Laluan Ipoh, the "Independent concept" line, the imagery credit, rail first and bus second, and Siputeh's blank wall.

**For every change:** follow `CLAUDE.md`, test at 390 px and on desktop with the console open, and update this file.

## 1. How it came about

1. KTM Selat's Phase 4 needed a way to serve Seri Iskandar, which is inland. First idea: a branch to Batu Gajah.
2. Najmi said it should be **its own service with transfers, like Chan Sow Lin**, on the ground, mainly for students.
3. Najmi extended it to **Manjung to Ipoh, on the ground like LRT Ampang**, as "LRT Ipoh", with its own website.
4. A check found that **Ipoh already has a draft LRT plan**, so "LRT Ipoh" sounds like the city's project, and a fast train over all 70 km is hard to justify at the quieter Manjung end.
5. Najmi approved the revised version below. It was briefly "LRT Laluan Kinta"; Najmi chose **LRT Laluan Ipoh** because people recognise Ipoh. It also matches the repo name.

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

A tin line ran from Ipoh to Tronoh. Ipoh to Tronoh opened on 15 October 1908, and the last part to the mines on 11 September 1909. It passed Menglembu, Lahat, Papan, Pusing and Siputeh, and closed in 1943 under the Japanese occupation, when its track was taken for the Burma to Siam Railway. Much of the route has probably been built over, so call it a guide, not ready-made land.

## 6. How the site works

- One 3D canvas moves between the landing page, the map card and the station view
- Addresses: `#map`, `#trains` (How it runs), `#concepts` (Early concepts), and `#tronoh` and so on
- Map size in code is 1200 by 982. Station `x` and `y` in `data.js` are percentages of it. `map.jpg` covers EPSG:3857 11190948, 459115 to 11264419, 519227
- A station with `bus: 1` has no 3D model
- At most four models stay in memory, so phones don't run out
- `three.js` 0.147 and the Meshopt decoder are in `vendor/`; fonts are in `fonts/`

**The station parts**

`blender/stations.js` shares its kit with KTM Selat, changed for a light rail and for our colours.

| Part | How it works here |
|---|---|
| `STYLE` | One line per station: size, colours, roof type, and `deck`, `under` or `level` for how you cross. `small` gives a shelter and route map in place of toilets and surau (Menglembu, Lahat, Pusing, Siputeh). `halt` gives machines and no counter (Siputeh). `board` sets the destinations shown |
| `railway`, `crossing`, `wires` | Two tracks at z 15 and 19.2, platforms at z 8 to 13.1 and 21.1 to 25, 0.5 m high |
| `deck`, `under`, `level` | The three ways to cross. Deck floor at 6.9 m, underground floor at -5 m. On deck stations the main building from `B` is lifted onto the deck |
| `gateRow`, `plaza`, `gerbang` | Gates with machines on one side and the counter on the other; forecourt and entrance arch on the town side |
| `pickup`, `covered` | The pick-up loop on every forecourt; UTP's covered walk. Keep x above 8.9 and z from -7 to 6 clear on deck stations |
| `rest`, `priority`, `bay`, `guide` | A place to wait with ordinary seats, two priority seats and a wheelchair space; `guide` lays the tactile path. Seats face the trains |
| `amenities` | The wing to the left of each main building |
| `B` | The main buildings and scenery |
| `life` | Traffic, people and one local scene per station |

**Changing a station**

- By hand: open `blender/blend/<slug>.blend`, edit, and export a GLB to `models/<slug>.glb`
- By script: edit `blender/stations.js`, then from `blender/` run `python3 export_drafts.py "Tronoh"` and `python3 build.py tronoh 40 --force`. This overwrites the `.blend`, so never use `--force` on one that was edited by hand
- `build.py` needs `bpy` (`pip install bpy`, 5.3 used). It writes the model and four pictures: `<slug>.jpg`, `-close` (gates), `-arrive` and `-local`
- Then shrink it: `npx gltfpack@1.3 -i <slug>.glb -o small.glb -cc -km -vpf -ce ext`, and replace the original. Keep `-km` (lamps and plants are found by material name) and `-vpf` (plants sway in metres). Aim for 5 MB or less
- `thumbs/` are crops of `docs/renders/`; remake them if a station changes a lot
- **Model rules the site relies on:** disk radius 40 m, station centred, track in front. Ipoh also has a square block in front for the LRT court, and `index.html` cuts the land open there. Materials named `glow` light up in the evening, and `plants` sway

**The land outside the model** is drawn by `land` in `index.html`, with one line per station in `AREA` (rows of buildings, lakes, trees, hills). It uses simple shapes drawn in groups, with no shadows and no downloads. Keep it that way: it adds about 65,000 to 85,000 triangles and 35 draw calls to a station of 250,000 to 575,000 and 600 to 1,300. Phones draw at 1.6 times resolution at most. The surroundings suit each town but are not a survey

**The station page.** `tourOf` in `index.html` lists the close-up stops for each station: title, caption, camera and what it looks at, in metres. `LIFE` holds the local scene. Captions only describe what is in the model. If a model changes, check its stops again. The strip and the progress map are built from `data.js`; bus stops in the strip open the map

**Quality standard:** the `reference` branch (`reference/README.md`): soft edges, real plant shapes, two-tone ground, people and things that belong to the place, warm low sun. Match the quality, not the colours.

## 7. Check before going public

- **"LRT" is what Prasarana calls its lines.** Avoid its logos and colours, and keep the "Independent concept" line on the landing page
- **Station ideas and local details are unverified.** Check them with people in each town
- **Imagined, not facts:** the student village buildings and covered walk at UTP, the Tronoh dredge, roasting and drying groundnuts at the Menglembu station, the student solar car and robot at UTP, the ore wagons at Lahat, and the food stalls. No source was found for these exact scenes
- **Backed by a source** (section 9, read as search extracts, not full pages): Ipoh's 1917 station; Menglembu's groundnut trade; the old railway through Siputeh; Tronoh's mines, the palong and dulang washing in the Kinta Valley; art and design courses at UiTM Seri Iskandar. Nothing specific to Lahat or Pusing beyond the tin trade was checked
- **Ipoh's level crossing is now across the KTM and ETS tracks.** It stays because Najmi loves it, but a real main line may not allow one. The model only shows the idea
- **Underground at Ipoh and Pusing needs a ground study.** Limestone can hide caves, and basements can flood. This is general knowledge, not a survey of either site. If it fails, use a deck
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
- Ipoh station, 1917: https://en.wikipedia.org/wiki/Ipoh_railway_station
- Menglembu groundnuts: https://www.ipohecho.com.my/?p=1878 and https://www.thestar.com.my/news/community/2011/08/01/groundnut-recipe-dating-back-three-generations
- Tronoh mines: https://en.wikipedia.org/wiki/Teronoh
- Palong and gravel pumps: https://nst.com.my/lifestyle/pulse/2017/10/290974/riches-labour-tin-coolies
- Dulang washers: https://db.ipohworld.org/view/id/35 and https://www.ipohworld.org/tag/dulang
- UiTM Perak art and design courses: https://perak.uitm.edu.my/index.php/academic/programme-offered
