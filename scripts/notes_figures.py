"""Print the map-based figures in the notes to the PPS school board (Dec. 2026).

Run from the repo root (Python 3.9+, no extra packages):

    python3 scripts/notes_figures.py

It reads the same data files as the map page and uses the same rules to pick a school.
All shares count OpenStreetMap street addresses (addresses.txt), not students or homes.
"Today" is today's schools and current boundaries. "Plan" is fall 2028 and proposed boundaries.
"""
import base64
import gzip
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
load = lambda name: json.loads((ROOT / name).read_text(encoding='utf-8'))
meta, bounds, extra = load('meta.json'), load('boundaries.json'), load('assigned_extra.json')
grid = meta['grid']
CELLS = grid['nr'] * grid['nc']
SCHOOLS = {lv: meta['levels'][lv]['schools'] for lv in ('elem', 'middle')}
LOTTERY = {'richmond', 'winterhaven', 'odyssey', 'mlc', 'davinci', 'access'}  # same list as index.html
REGIONS = {'jr': 'Jefferson / Roosevelt', 'cf': 'Cleveland / Franklin',
           'gm': 'Grant / McDaniel', 'wl': 'Wells / Lincoln'}

# Addresses: one point per street and house number.
addresses, streets = [], []
for line in (ROOT / 'addresses.txt').read_text(encoding='utf-8').split('\n'):
    street, packed = line.split('|')
    lat = lon = 0
    for part in packed.split(';'):
        _, dlat, dlon = map(int, part.split(','))
        lat, lon = lat + dlat, lon + dlon
        addresses.append((45.43 + lat / 1e5, -122.88 + lon / 1e5))
        streets.append(street)


def grid_cell(lat, lon):
    row = int((lat - grid['lat0']) // grid['dlat'])
    col = int((lon - grid['lon0']) // grid['dlon'])
    return row * grid['nc'] + col if 0 <= row < grid['nr'] and 0 <= col < grid['nc'] else None


cells = [grid_cell(*a) for a in addresses]


def in_polygon(lat, lon, rings):
    inside = False
    for ring in rings:
        j = len(ring) - 1
        for i in range(len(ring)):
            (xi, yi), (xj, yj) = ring[i], ring[j]
            if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
                inside = not inside
            j = i
    return inside


def areas(key):
    """Name of the attendance area that holds each address, or None."""
    polys = []
    for name, rings, _ in bounds[key]:
        xs = [p[0] for r in rings for p in r]
        ys = [p[1] for r in rings for p in r]
        polys.append((name, rings, min(xs), max(xs), min(ys), max(ys)))
    return [next((n for n, rings, x0, x1, y0, y1 in polys
                  if x0 <= lon <= x1 and y0 <= lat <= y1 and in_polygon(lat, lon, rings)), None)
            for lat, lon in addresses]


def school_index(level, area_name):
    for i, s in enumerate(SCHOOLS[level]):
        plain = re.sub(r'\s+K-8$', '', re.sub(r'\s*\(.*\)$', '', s['name']))
        if area_name == plain or area_name.split('/')[0] == plain:
            return i
    return -1


AREA = {(lv, when): areas(f'{lv}_{when}') for lv in SCHOOLS for when in ('current', 'proposed')}


def minutes_to_assigned(level, mode, when):
    """Per address: minutes to the assigned school. None if there is no time (very long trips)."""
    k = meta['levels'][level]['k']
    raw = base64.b64decode((ROOT / f'{level}_{mode}.txt').read_text())
    order, times = raw[:CELLS * k], raw[CELLS * k:]
    flat = extra[f'{level}_{mode}_{when}']
    more = dict(zip(flat[::2], flat[1::2]))
    is_open = {s['id']: bool(s['on']) if when == 'proposed' else s['id'] not in LOTTERY
               for s in SCHOOLS[level]}
    out = []
    for c, name in zip(cells, AREA[level, when]):
        school = school_index(level, name) if name else -1
        half = None
        if c is not None and school >= 0 and is_open[SCHOOLS[level][school]['id']]:
            for j in range(k):
                if order[c * k + j] == school:
                    half = times[c * k + j]
                    break
            else:
                half = more.get(c)
        out.append(None if half is None else half / 2)
    return out


T = {(lv, mode, when): minutes_to_assigned(lv, mode, when)
     for lv in SCHOOLS for mode in ('walk', 'bike') for when in ('current', 'proposed')}


def share(times, who, limit=20):
    return 100 * sum(times[i] is not None and times[i] <= limit for i in who) / len(who)


def median(times, who):
    value = statistics.median_high(float('inf') if times[i] is None else times[i] for i in who)
    return 'more than 75' if value > 75 else f'{value:g}'


def area(level, name):
    return [i for i, n in enumerate(AREA[level, 'current']) if n == name]


print('1. Share of addresses within a 20-minute walk of the assigned school (today -> plan)')
# Each address belongs to the region of its CURRENT elementary school, for both grade levels.
region = [SCHOOLS['elem'][school_index('elem', n)]['region'] if n else None
          for n in AREA['elem', 'current']]
for code, label in [*REGIONS.items(), (None, 'District')]:
    who = [i for i, r in enumerate(region) if r and code in (None, r)]
    cols = [f"{share(T[lv, 'walk', 'current'], who):.0f}% -> {share(T[lv, 'walk', 'proposed'], who):.0f}%"
            for lv in ('elem', 'middle')]
    print(f'   {label:22s} K-5 {cols[0]:12s} 6-8 {cols[1]}')

print('\n2. Current attendance areas (today -> plan)')
for level, name, mode in [('elem', 'Rose City Park', 'walk'), ('elem', 'Buckman', 'walk'),
                          ('elem', 'Creston', 'walk'), ('middle', 'Vernon', 'walk'),
                          ('middle', 'Vernon', 'bike')]:
    who = area(level, name)
    now, plan = T[level, mode, 'current'], T[level, mode, 'proposed']
    grades = 'K-5' if level == 'elem' else '6-8'
    print(f'   {name} {grades} {mode}: median {median(now, who)} -> {median(plan, who)} min; '
          f'within 20 min {share(now, who):.0f}% -> {share(plan, who):.0f}%')

print('\n3. Current Creston K-5 area and the 1-mile radius around Atkinson')
creston = area('elem', 'Creston')
by_id = {s['id']: s for s in SCHOOLS['elem']}
atkinson = by_id['atkinson']
inside = [i for i in creston
          if ((69.05 * (addresses[i][0] - atkinson['lat'])) ** 2
              + (48.5 * (addresses[i][1] - atkinson['lon'])) ** 2) ** 0.5 <= 1]  # miles
plan = T['elem', 'walk', 'proposed']
print(f'   inside the radius: {100 * len(inside) / len(creston):.0f}%')
print(f'   of those, more than a 20-minute walk: {100 - share(plan, inside):.0f}%')

print('\n4. Current Creston K-5 area and SE Powell Boulevard')
# Powell is nearly straight here, so its position is the middle latitude of its own addresses.
powell = statistics.median(a[0] for a, s in zip(addresses, streets)
                           if s == 'Southeast Powell Boulevard' and -122.63 < a[1] < -122.59)
assert by_id['creston']['lat'] < powell < atkinson['lat'], 'expected Creston south, Atkinson north'
north = sum(addresses[i][0] > powell for i in creston)
print(f'   across Powell from Creston today: {north:,}')
print(f'   across Powell from Atkinson in the plan: {len(creston) - north:,}')

print('\n5. Title I: share within a 20-minute walk of the assigned school (today -> plan)')
# Grouped by whether the address's CURRENT school is on PPS's 2025-26 Title IA list ("t1" in meta.json).
for level, grades in (('elem', 'K-5'), ('middle', '6-8')):
    for flag, label in ((True, 'current school is Title I'), (False, 'current school is not Title I')):
        who = [i for i, n in enumerate(AREA[level, 'current'])
               if n and bool(SCHOOLS[level][school_index(level, n)].get('t1')) == flag]
        print(f"   {grades} {label:30s} {share(T[level, 'walk', 'current'], who):.0f}% -> "
              f"{share(T[level, 'walk', 'proposed'], who):.0f}%")

print('\n6. Spanish immersion, K-5: within a 20-minute walk of a program the address can use (today -> plan)')
# Same sites and rules as index.html. Today, four programs take only their own attendance area.
# In the plan, each address can use the one Spanish hub in the region of its proposed school.
ids = meta['levels']['elem']['dli']
dli_walk = gzip.decompress(base64.b64decode((ROOT / 'dli_elem_walk.txt').read_text()))
today_sites = ['ainsworth', 'beach', 'chavez', 'jamesjohn', 'sitton', 'atkinson', 'lent', 'rigler', 'scott']
own_area_only = {'jamesjohn', 'rigler', 'scott', 'sitton'}
hubs = {'jr': 'chavez', 'gm': 'rigler', 'cf': 'lent', 'wl': 'ainsworth'}
who = [i for i, n in enumerate(AREA['elem', 'current']) if n and cells[i] is not None]


def own_school(i, when):
    name = AREA['elem', when][i]
    return SCHOOLS['elem'][school_index('elem', name)] if name else None


def can_walk(i, sites):
    return any(dli_walk[ids.index(s) * CELLS + cells[i]] <= 40 for s in sites)  # half-minutes


now = sum(can_walk(i, [s for s in today_sites
                       if s not in own_area_only or own_school(i, 'current')['id'] == s]) for i in who)
later = 0
for i in who:
    school = own_school(i, 'proposed')
    later += bool(school) and can_walk(i, [hubs[school['region']]])
print(f'   {100 * now / len(who):.0f}% -> {100 * later / len(who):.0f}%')


def miles(i, school):
    """Straight-line miles from an address to a school (same flat-earth factors as section 3)."""
    lat, lon = addresses[i]
    return ((69.05 * (lat - school['lat'])) ** 2 + (48.5 * (lon - school['lon'])) ** 2) ** 0.5


print('\n7. Same distance two ways, assigned school (today -> plan)')
# Straight line: within 1 mile (K-5) or 1.5 miles (6-8) of the assigned school.
# Walk: within the map's "~1 mi" / "~1.5 mi" slider marks, i.e. that distance at 2.4 mph: 25 / 37.5 minutes.
# Counts addresses inside an attendance area of that grade level (current boundaries today, proposed in the plan).
for level, grades, radius, limit in (('elem', 'K-5', 1.0, 25), ('middle', '6-8', 1.5, 37.5)):
    cols = []
    for when in ('current', 'proposed'):
        who, school = [], {}
        for i, name in enumerate(AREA[level, when]):
            k = school_index(level, name) if name else -1
            if k >= 0:
                who.append(i)
                school[i] = SCHOOLS[level][k]
        line = 100 * sum(miles(i, school[i]) <= radius for i in who) / len(who)
        cols.append((line, share(T[level, 'walk', when], who, limit)))
    print(f'   {grades}: within {radius:g} mi straight line {cols[0][0]:.0f}% -> {cols[1][0]:.0f}%; '
          f'within {limit:g} min walk {cols[0][1]:.0f}% -> {cols[1][1]:.0f}%')


def minutes_to_nearest(level, mode, is_open):
    """Per address: minutes to the nearest open school, from the same stored nearest-school lists as the map."""
    k = meta['levels'][level]['k']
    raw = base64.b64decode((ROOT / f'{level}_{mode}.txt').read_text())
    order, times = raw[:CELLS * k], raw[CELLS * k:]
    out = []
    for c in cells:
        best = None
        if c is not None:
            for j in range(k):
                s = order[c * k + j]
                if s != 255 and is_open[SCHOOLS[level][s]['id']]:
                    best = times[c * k + j] if best is None else min(best, times[c * k + j])
        out.append(None if best is None else best / 2)
    return out


plan_open = {s['id']: bool(s['on']) for s in SCHOOLS['elem']}  # fall 2028
near_plan = minutes_to_nearest('elem', 'walk', plan_open)

print('\n8. Combined Irvington / Beverly Cleary K-5 in the Fernwood building (the plan) or the Irvington building')
# Share within a 20-minute walk of the NEAREST open K-5 school, fall 2028, by CURRENT K-5 attendance area.
# "Irvington building": the plan with Irvington open and the Beverly Cleary K-5 (Fernwood building) closed.
near_irv = minutes_to_nearest('elem', 'walk', {**plan_open, 'irvington': True, 'cleary': False})
for label, names in (('Irvington area', {'Irvington'}), ('Beverly Cleary area', {'Beverly Cleary'}),
                     ('both areas', {'Irvington', 'Beverly Cleary'})):
    who = [i for i, n in enumerate(AREA['elem', 'current']) if n in names]
    print(f'   {label:20s} Fernwood {share(near_plan, who):.0f}% -> Irvington {share(near_irv, who):.0f}%')

print('\n9. K-5 in the plan: assigned school more than a 20-minute walk, but another open school within 20')
far = [i for i, n in enumerate(AREA['elem', 'proposed'])
       if n and school_index('elem', n) >= 0 and not (T['elem', 'walk', 'proposed'][i] is not None and T['elem', 'walk', 'proposed'][i] <= 20)]
closer = sum(near_plan[i] is not None and near_plan[i] <= 20 for i in far)
print(f'   {closer:,} addresses (of {len(far):,} more than 20 minutes from the assigned school)')
