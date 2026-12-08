# How far is the walk to school? PPS 2026 “Rightsizing” School Closure Plan travel-time map

![Fall 2028 plan, Northeast Portland: places within a 20-minute walk of a neighborhood K–5 school](thumb.jpg)

An interactive map of walking and biking times to Portland Public Schools K–5 and 6–8 schools: today, and under the superintendent's 2026 “rightsizing” school closure plan (closures in fall 2027 and 2028, plus K-8s that become K-5).

## Try it

**[Open the map](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq)** (opens on the fall 2028 plan)

Every setting is saved in the part of the link after the `#`, so you can share an exact view. Some examples:

| View | Link |
| --- | --- |
| K–5, walking, schools open today | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-10-today) |
| K–5, walking, fall 2027 closures | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-10-p27) |
| K–5, walking, full plan (fall 2028) | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-10-p28) |
| K–5 nearest school today, with current attendance boundaries | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwnc1-20-10-today) |
| K–5 nearest school under the full plan, with proposed boundaries | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwnp1-20-10-p28) |
| K–5 within a 10-minute walk under the full plan | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-10-10-p28) |
| 6–8, biking, today | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-mbhn1-20-10-today) |
| 6–8, biking, full plan | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-mbhn1-20-10-p28) |
| 6–8 nearest school under the full plan, with proposed boundaries | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-mbnp1-20-10-p28) |
| Custom: full plan but Buckman stays open, zoomed in on inner Southeast | [open](https://claude.ai/artifact/7EfHszGdFBkpy8KfncSqzq#v2-kwhn1-20-10-p28-t0c-v-14-6po-hwg) |

How the link reads, using `#v2-kwhn1-20-10-p28-t0c-v-14-6po-hwg`:

- `kwhn1`: grade level (`k` K–5, `m` 6–8), mode (`w` walk, `b` bike), map color (`h` minutes, `n` nearest school), boundaries (`n` hidden, `c` current, `p` proposed), and `1`/`0` for the lines where the nearest school changes.
- `20-10`: how many minutes to shade for walking, then biking.
- `p28`: starting scenario (`today`, `p27` fall 2027, `p28` fall 2028).
- `t0c`: optional. Schools switched on or off from that scenario, as two-character codes from `scripts/school_codes.json` (`0c` is Buckman).
- `v-14-6po-hwg`: optional. Map zoom and center. In-between zooms are written with a `q` in hundredths, e.g. `q1335` is 13.35. Without this, the map fits the whole district to the screen width.
- `a-…`: optional. A pinned address, added when you search or click the map.

The **Copy link** button builds these for you.

## Is this AI slop? Why should I trust it?

I made this with Claude, an AI model. I waited and waited for PPS to publish an analysis like this, and they haven't. So I made my own for people to tinker with.

If you find a bug, [open an issue](../../issues). I may or may not fix it, depending on whether I have time. I'm a developer with past experience in urban planning, but I'm also a busy mom with a head cold.

**Really, you should be asking PPS for this information.**

## Why this exists, and other maps like it

PPS's documents say the district looked at who lives within 1 and 1.5 miles of each school. The only method they've published draws circles around schools, which measures straight-line distance. Freeways, rivers and rail lines make that misleading: a house just across I-5 from a school can be inside the circle and still a long walk away. PPS has very likely done a street-network analysis like this one and not published it. If they do, I'll gladly check it and update the data here to match.

Community analyses like this one fill the gap left by PPS's lack of communication. Others worth a look:

- [PPS Closure Commutes](https://chrisloer.github.io/pps-closures/): walk, bike and drive times along real streets for families at closing schools, under the recommendation and Scenarios A and B.
- [Right Size Portland](https://rightsizepdx.com/rightsizing-scenario-explorer.html?year=2027-28&school=Cleveland+High+School&scenario=F#:~:text=0-,Travel): a scenario explorer with enrollment forecasts, staffing, costs and street-network travel times.
- [Does It Fit PDX](https://doesitfitpdx.org/map/): K-5 receiving schools under the recommendation, with new boundaries, high-crash streets, freeways and crossings.

## What's here

| Path | What it is |
| --- | --- |
| `index.html` | The whole map page (Leaflet, no build step). Open it through any static web server. |
| `meta.json` | Grid definition and school list with permanent link codes. |
| `{elem,middle}_{walk,bike}.txt` | Base64 travel times: for each 100 m grid cell, the nearest few schools and minutes (half-minute steps). |
| `basemap.json`, `boundaries.json`, `addresses.txt` | Self-drawn basemap, current and proposed attendance boundaries, and the address search index. |
| `arcgis/` | GeoJSON for desktop GIS: nearest-school areas, minute bands, schools and attendance boundaries. |
| `scripts/` | The Python pipeline that built all of the above. |

To view locally:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## How the times work

- Routing uses OpenStreetMap streets, sidewalks, paths and bridges (via OSMnx), from every 100 m grid cell to each school.
- Walking is 2.8 mph. Biking is 8.7 mph on quiet streets, 8 on paths, 7.5 on busy streets with a bike lane and 5.6 on busy streets without one.
- Crossing a busy street adds a delay based on its size and whether a signal or crosswalk is mapped within 30 m (see the table on the page).
- Freeways and ramps aren't in the network. Each grid cell and school connects only to a street on its own side of a freeway.
- Walking ignores one-way restrictions and can use stairs; biking can't. Contraflow bike lanes aren't modeled.
- "Nearest" is not "assigned." Attendance boundaries decide assignment.
- Dual language immersion (DLI) program moves in the plan aren't modeled yet. I may add them soon.

## Sources

- Superintendent's “rightsizing” recommendation to the PPS board, Nov. 13, 2026. District overview: <https://www.pps.net/about/portland-public-schools-information/rightsize/recommendation-district-overview>
- City of Portland, School Attendance Areas (current boundaries).
- PPS “rightsizing” attendance boundary GIS layer (proposed changes). It omits Laurelhurst's grades 6–8 moving to Mt. Tabor, which was added by hand.
- Street, address and map data © OpenStreetMap contributors, available under the [ODbL](https://opendatacommons.org/licenses/odbl/).

## Rebuilding the data

Python 3.9+ with `osmnx`, `geopandas`, `networkx`, `scikit-learn` and `shapely` 2.

1. `scripts/download.py` fetches the walk and bike networks, water and parks.
2. `scripts/basemap_city.py` builds the basemap, including freeway and ramp lines used as barriers.
3. `scripts/analyze_city.py OUT_DIR` runs the routing and writes the per-cell travel times.
4. `scripts/build_boundaries.py` and `scripts/build_addresses.py` build the boundaries and address index.
5. `scripts/export_city.py` writes the GeoJSON in `arcgis/`.

The scripts were run from a scratch directory, so input and output paths may need adjusting. School IDs in `school_codes.json` are permanent: never renumber them, because shared links depend on them.
