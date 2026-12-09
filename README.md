# How far is the walk to school? PPS 2026 “Rightsizing” School Closure Plan travel-time map

![Fall 2028 plan, Northeast Portland: places within a 20-minute walk of a neighborhood K–5 school](thumb.jpg)

An interactive map of walking and biking times to Portland Public Schools K–5 and 6–8 schools: today, and under the superintendent's 2026 “rightsizing” school closure plan (closures in fall 2027 and 2028, plus K-8s that become K-5).

## Try it

**[Open the map](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq)** (opens on the fall 2028 plan)

Every setting is saved in the part of the link after the `#`, so you can share an exact view. Some examples:

| View | Link |
| --- | --- |
| K–5, walking, schools open today | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-20-today) |
| K–5, walking, fall 2027 closures | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-20-p27) |
| K–5, walking, full plan (fall 2028) | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-20-p28) |
| K–5 nearest school today, with current attendance boundaries | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwnc1-20-20-today) |
| K–5 nearest school under the full plan, with proposed boundaries | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwnp1-20-20-p28) |
| K–5 within a 10-minute walk under the full plan | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-10-10-p28) |
| 6–8, biking, today | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-mbhn1-20-20-today) |
| 6–8, biking, full plan | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-mbhn1-20-20-p28) |
| 6–8 nearest school under the full plan, with proposed boundaries | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-mbnp1-20-20-p28) |
| Custom: full plan but Buckman stays open, zoomed in on inner Southeast | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-20-p28-t0c-v-14-6po-hwg) |

How the link reads, using `#v2-kwhn1-20-20-p28-t0c-v-14-6po-hwg`:

- `kwhn1`: grade level (`k` K–5, `m` 6–8, `8` the K–8 tab: grades 6–8 at K–8 schools, using the 6–8 school switches, so K–8s drop out as the plan converts or closes them), mode (`w` walk, `b` bike), map color (`h` minutes, `n` nearest school), boundaries (`n` hidden, `c` current, `p` proposed), and `1`/`0` for the lines where the nearest school changes. Then optional flags: `a` shows only the trip to the assigned school (in the K–8 tab: only where the assigned 6–8 school is an open K–8; in the DLI view: only DLI programs the address can use — today, James John, Rigler, Scott and Sitton Spanish take only their own attendance area; under the plan, Spanish has one school per high school region), `p` hides places where almost no one lives (2020 Census), `r` draws 1-mile and `o` 1.5-mile straight-line circles around open schools, `i` marks Title I schools, `d` marks dual language immersion (DLI) schools in the neighborhood view, and `j` shows only Title I schools (other schools, and the places whose trip goes to them, are hidden). `l` opens popups on “Straight line” instead of “Route”: straight-line distances to the nearest open schools, with the time each would take at the map’s walking and biking speeds, and the share of each attendance area within 1 mile (K–5) or 1.5 miles (6–8) of its school. Older links with `e` open the DLI view.
- `20-20`: how many minutes to shade for walking, then biking. These can be half minutes, for the slider's 1-mile and 1.5-mile marks: `25` and `37.5` for walking (2.4 mph), `7.5` and `11` for biking (8 mph; 1.5 miles is 11¼ minutes, and times are stored to the half minute).
- `p28`: starting scenario (`today`, `p27` fall 2027, `p28` fall 2028).
- `t0c`: optional. Schools switched on or off from that scenario, as two-character codes from `scripts/school_codes.json` (`0c` is Buckman).
- `dl-1S`: optional. `1` opens the DLI view (`0` keeps the neighborhood view), then one or more languages: `S` Spanish, `M` Mandarin, `J` Japanese, `R` Russian, `V` Vietnamese (`SMJRV` is all). A following `t…` lists DLI programs switched on or off from the scenario, three characters each: `e` or `m` for the grade level, then the school code.
- `v-14-6po-hwg`: optional. Map zoom and center. In-between zooms are written with a `q` in hundredths, e.g. `q1335` is 13.35. Without this, the map fits the regions with changes in the full plan. A leading `n` on either number means it is negative (west of or south of the reference point).
- `a-…`: optional. A pinned address, added when you search or click the map.

The **Copy link to this view** button builds these for you.

## Is this AI slop? Why should I trust it?

I made this with Claude, an AI model. I waited and waited for PPS to publish an analysis like this, and they haven't. So I made my own for people to tinker with.

If you find a bug, [open an issue](../../issues). I may or may not fix it, depending on whether I have time. I'm a developer with past experience in urban planning, but I'm also a busy mom with a head cold.

**Really, you should be asking PPS for this information.**

## Other analyses

PPS documents say that the district looked at how many students live within 1 mile and 1.5 miles of each school. For its walkability measure, the only method PPS has published uses a circle around each school. A circle measures straight-line distance. Freeways, rivers and rail lines make straight-line distance wrong for many homes. For example, a home across I-5 from a school can be inside the circle but far from the school on foot.

PPS has probably also done a street-network analysis like this one, but it has not published one. If PPS publishes it, I will check it and update this map to match.

PPS has not shared this information, so community members made their own analyses:

- [PPS Closure Commutes](https://chrisloer.github.io/pps-closures/): walking, biking and driving times on streets for families at closing schools.
- [Right Size Portland](https://rightsizepdx.com/rightsizing-scenario-explorer.html?year=2027-28&school=Cleveland+High+School&scenario=F#:~:text=0-,Travel): enrollment forecasts, staffing, costs and travel times on streets.
- [Does It Fit PDX](https://doesitfitpdx.org/map/): new boundaries, high-crash streets, freeways and crossings.

Metro, the regional government, publishes the [Safe Routes to School Walkshed Analysis Tool](https://gis.oregonmetro.gov/schoolwalksheds/). It shows the area within a 1-mile walk on streets and trails around each public school in the region today, with data on students, crashes and missing sidewalks. It does not show the closure plan.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The whole map page (Leaflet, no build step). Open it through any static web server. |
| `meta.json` | Grid definition and school list with permanent link codes. `t1` marks schools on [PPS's 2025–26 Title IA list](https://www.pps.net/departments/state-federal-programs/title-ia) (K-8 schools are marked for both grade levels; Lane MS is the Brentwood (Lane building) entry). DLI programs are in `index.html` (`DLI`), for today, fall 2027 and fall 2028, from [PPS's DLI feeder chart](https://www.pps.net/departments/dual-language/current-dli-programs) (Sept. 2025) and the superintendent's recommendation. |
| `{elem,middle}_{walk,bike}.txt` | Base64 travel times: for each 100 m grid cell, the nearest few schools and minutes (half-minute steps). |
| `basemap.json`, `boundaries.json`, `addresses.txt` | Self-drawn basemap, current and proposed attendance boundaries plus the district border, and the address search index. |
| `streets.json` | Smaller streets and paths, loaded only when someone zooms in close. |
| `dli_{elem,middle}_{walk,bike}.txt` | Base64 of gzip: travel times from every grid cell to each DLI school (rows in the order of `dli` in `meta.json`), for the DLI view. Walks up to 75 minutes, bike rides up to 45. Loaded only when someone opens the DLI view. |
| `k8_{walk,bike}.txt` | Same format: travel times from every grid cell to each K–8 school (rows in the order of `k8` under `levels.middle` in `meta.json`), for the K–8 tab. |
| `people.txt` | Base64 bit array, one bit per grid cell: 1 if the cell is mostly in 2020 Census blocks with at least 0.2 homes per hectare (or 10 residents per hectare, for group housing). Used by "Hide places where no one lives". |
| `assigned_extra.json` | Extra trip times for the "only show the trip to the assigned school" option. |
| `arcgis/` | GeoJSON for desktop GIS: nearest-school areas, minute bands, schools and attendance boundaries. |
| `scripts/` | The Python pipeline that built all of the above. |

To view locally:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Assumptions for this analysis

- The map divides the district into squares about 100 m (330 feet) wide. For each square, the scripts find the shortest route to each nearby school on OpenStreetMap streets, sidewalks, paths and bridges (with OSMnx). Each trip starts with a straight walk from the middle of the square to a street or path less than 160 m (530 feet) away, using the fastest of the four closest such points that do not cross a barrier. If no street or path is that close, the square is not shaded.
- Walking speed is assumed to be 2.4 mph (3.5 feet per second). This is the speed that the federal traffic signal manual (MUTCD) uses to time crosswalks. Biking speed is assumed to be 8 mph on all streets and paths. Bike design guidance based on the AASHTO Bike Guide uses this speed to time signals for slower riders, including children. On busy streets without a bike lane, students are assumed to walk their bikes on the sidewalk at walking speed.
- Crossing a busy street is assumed to add time. The time depends on the size of the street and on whether a signal or crosswalk is on the map within 30 m (100 feet). The page has the full table.
- Freeways and their ramps are not in the street network. Each square and each school connects only to a street on its own side of any freeway, rail line or shoreline.
- People who walk are assumed to use stairs and to go both ways on a one-way street. People on bikes are assumed not to. The map does not include bike lanes that go against one-way traffic.
- Your nearest school is not always your assigned school. Your attendance boundary sets your assigned school.

## Figures in the notes to the school board

In December 2026, notes to the PPS school board used figures from this map. To print those figures:

```bash
python3 scripts/notes_figures.py
```

It needs Python 3.9 or later and no other packages. It prints:

1. The share of addresses within a 20-minute walk of the assigned school, by region.
2. Walk and bike times for the current Rose City Park, Buckman, Creston and Vernon areas.
3. How much of the Creston area is within 1 mile of Atkinson in a straight line, and how many of those addresses are more than a 20-minute walk away.
4. How many Creston-area addresses are across SE Powell Boulevard from their school.
5. The share within a 20-minute walk for areas whose current school is Title I, and for other areas.
6. The share within a 20-minute walk of a K-5 Spanish immersion program that the address can use.
7. The same distance two ways, to the assigned school: within 1 mile (K-5) or 1.5 miles (6-8) in a straight line, and within a 25- or 37.5-minute walk (that distance at the map's 2.4 mph, the slider's ~1 mi and ~1½ mi marks).
8. For the combined Irvington / Beverly Cleary K-5: the share of the current Irvington and Beverly Cleary areas within a 20-minute walk of the nearest open K-5, with the school in the Fernwood building (the plan) or the Irvington building.
9. In the plan, how many K-5 addresses are more than a 20-minute walk from their assigned school but within 20 minutes of another open K-5.

The shares count OpenStreetMap street addresses, not students or homes. Figures that the notes cite from PPS documents are not in this script.

## Sources

- [PPS superintendent's recommendation](https://www.pps.net/about/portland-public-schools-information/rightsize/recommendation-district-overview) to the school board, Nov. 13, 2026.
- PPS regional summaries of the recommendation, Nov. 17, 2026.
- [PPS Title IA schools](https://www.pps.net/departments/state-federal-programs/title-ia), 2025–26 list.
- [PPS current DLI programs](https://www.pps.net/departments/dual-language/current-dli-programs) and feeder chart, Sept. 2025; [PPS DLI enrollment FAQ](https://docs.google.com/document/d/1ppR_vflRF_YInJU7cnwphj3sv_8H7cmsG9VN3xUFY7k/edit) (2026).
- U.S. Census Bureau, 2020 Census block population and housing units, via [TIGERweb](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2020/MapServer/10).
- [PPS Rightsizing School Finder](https://pdxschools.maps.arcgis.com/apps/instant/lookup/index.html?appid=d9ede2c73e56499c8f4a382ff0883683) boundary map. This map does not show Laurelhurst grades 6–8 moving to Mt. Tabor, so I had Claude update the boundaries to reflect that change.
- [City of Portland school attendance areas](https://www.portlandmaps.com/od/rest/services/COP_OpenData_Boundary/MapServer/12).
- Walking speed: Federal Highway Administration, [*Manual on Uniform Traffic Control Devices*](https://mutcd.fhwa.dot.gov/kno_11th_Edition.htm) (MUTCD), 11th edition, Section 4I.06. It times crosswalk signals for 3.5 feet per second.
- Biking speed: AASHTO, *Guide for the Development of Bicycle Facilities* (4th edition, 2012), as used in the [Iowa DOT design manual](https://iowadot.gov/design-manual/chapter-12-pedestrian-and-bicycle-facilities/12b-3-street-bicycle-facilities-sudas). It uses 8 mph to time signals for slower riders, including children.
- For comparison: the [ODOT Bicycle and Pedestrian Design Guide](https://www.oregon.gov/odot/Engineering/Documents_RoadwayEng/HDM-L.pdf) gives typical speeds of 2–3.5 mph for walking and 10–15 mph for biking. It does not give speeds for children.
- Street, address and map data © OpenStreetMap contributors, under the [ODbL](https://opendatacommons.org/licenses/odbl/).

## Rebuilding the data

Python 3.9+ with `osmnx`, `geopandas`, `networkx`, `scikit-learn` and `shapely` 2.

1. `scripts/download.py` fetches the walk and bike networks, water and parks. `scripts/download_nw_hills.py` and `scripts/download_nw_hills_features.py` add the far northwest hills (Skyline's attendance area). `scripts/get_rail.py` fetches rail lines, which are barriers like freeways.
2. `scripts/basemap_city.py` builds the basemap, including freeway and ramp lines used as barriers.
3. `scripts/analyze_city.py OUT_DIR` runs the routing and writes the per-cell travel times. Long road segments get extra points about every 100 m, so homes along rural roads can connect to them.
4. `scripts/asg_extra.py SITE_DIR OUT_DIR` writes `assigned_extra.json`: trips to the assigned school for squares where that school is not among the nearest schools stored.
5. `scripts/minor_streets.py streets.json` writes the smaller streets and paths shown when zoomed in.
6. `scripts/build_boundaries.py` and `scripts/build_addresses.py` build the boundaries and address index.
7. `scripts/export_city.py` writes the GeoJSON in `arcgis/`.
8. `scripts/dli_times.py full_times.npz SITE_DIR` writes the `dli_*.txt` files from the full travel-time matrix that `analyze_city.py` saves, and adds the `dli` school order to `meta.json`.
9. `scripts/people_mask.py 'BLOCKS_*.json' SITE_DIR` writes `people.txt` from 2020 Census block GeoJSON (TIGERweb `tigerWMS_Census2020` layer 10, fields `GEOID`, `POP100`, `HU100`, paged over the grid's bounding box).
10. `scripts/k8_times.py full_times.npz SITE_DIR` writes the `k8_*.txt` files and adds the `k8` school order to `meta.json`.

The scripts were run from a scratch directory, so input and output paths may need adjusting. School IDs in `school_codes.json` are permanent: never renumber them, because shared links depend on them.
