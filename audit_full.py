import json, os, sys

os.chdir(os.path.expanduser('~/workspace/poidh-rat-map'))
s = json.load(open('data/summary.json'))
problems = []
bbox = {
    'denver': (39.4, 40.0, -105.3, -104.5),
    'prince-georges-county': (38.4, 39.2, -77.2, -76.6),
    'berkeley': (37.84, 37.93, -122.33, -122.22),
}

def fname(entry):
    return entry['file'] if isinstance(entry, dict) else entry

tot_pts = tot_csv = 0
for c in s['cities']:
    slug = c['slug']
    n = 0
    seen = set()
    dups = 0
    entries = c.get('points_files') or [c['points_file']]
    for entry in entries:
        pf = fname(entry)
        pts = json.load(open(f'data/{pf}'))
        if isinstance(entry, dict) and entry.get('rows') is not None and entry['rows'] != len(pts):
            problems.append(f"{slug}/{pf}: metadata rows {entry['rows']} != actual {len(pts)}")
        for p in pts:
            n += 1
            if len(p) != 6:
                problems.append(f"{slug}: point with {len(p)} fields {p[:3]}")
                continue
            lat, lng, dt, to, ts, st = p
            if not (17 <= lat <= 72 and -172 <= lng <= -65):
                problems.append(f"{slug}: coord out of US range {p[:2]}")
            if lat == 0 and lng == 0:
                problems.append(f"{slug}: 0,0 coord at {dt}")
            if dt < c['date_min'] or dt > c['date_max']:
                problems.append(f"{slug}: date {dt} outside span {c['date_min']}..{c['date_max']}")
            if to not in c['types_original']:
                problems.append(f"{slug}: type_original '{to}' not in summary types")
            if not ts:
                problems.append(f"{slug}: empty type_standard")
            key = (lat, lng, dt, to)
            if key in seen:
                dups += 1
            seen.add(key)
            if slug in bbox:
                la0, la1, ln0, ln1 = bbox[slug]
                if not (la0 <= lat <= la1 and ln0 <= lng <= ln1):
                    problems.append(f"{slug}: point outside bbox {p[:2]}")
    if n != c['geocoded']:
        problems.append(f"{slug}: points rows {n} != mapped {c['geocoded']}")
    if dups:
        problems.append(f"{slug}: {dups} exact duplicate points (lat,lng,date,type)")
    tot_pts += n
    rows = 0
    for entry in c['csv_files']:
        cf = fname(entry)
        cpath = f'data/{cf}' if cf.startswith('csv/') else f'data/csv/{cf}'
        with open(cpath) as fh:
            cnt = sum(1 for _ in fh) - 1
        if isinstance(entry, dict) and entry.get('rows') is not None and entry['rows'] != cnt:
            problems.append(f"{slug}/{cf}: metadata rows {entry['rows']} != actual {cnt}")
        rows += cnt
    if rows != c['pulled']:
        problems.append(f"{slug}: csv rows {rows} != pulled {c['pulled']}")
    tot_csv += rows
    print(f"OK {slug}: points {n}, csv {rows}", flush=True)

print("TOTAL points rows:", tot_pts, "== mapped total:", tot_pts == s['total_geocoded'])
print("TOTAL csv rows:", tot_csv, "== pulled total:", tot_csv == s['total_pulled'])
balt = [c for c in s['cities'] if c['slug'] == 'baltimore'][0]
print("Baltimore resident split:", balt['resident'])
print("Citizen totals:", s['total_citizen_pulled'], s['total_citizen_geocoded'])
print("PROBLEMS:", len(problems))
for p in problems[:40]:
    print(" -", p)
