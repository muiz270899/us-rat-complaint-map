import json, os, statistics

os.chdir(os.path.expanduser('~/workspace/poidh-rat-map'))
s = json.load(open('data/summary.json'))

for c in s['cities']:
    slug = c['slug']
    entries = c.get('points_files') or [c['points_file']]
    pts = []
    for e in entries:
        pf = e['file'] if isinstance(e, dict) else e
        pts += json.load(open(f'data/{pf}'))
    if not pts:
        print(f"{slug:26s} points=0 (CSV-only city)")
        continue
    swapped = sum(1 for p in pts if not (17 <= p[0] <= 72) and (17 <= p[1] <= 72))
    med_lat = statistics.median(p[0] for p in pts if 17 <= p[0] <= 72)
    med_lng = statistics.median(p[1] for p in pts if -172 <= p[1] <= -65)
    far = sum(1 for p in pts if 17 <= p[0] <= 72 and (abs(p[0] - med_lat) > 2.0 or abs(p[1] - med_lng) > 2.5))
    print(f"{slug:26s} points={len(pts):7d} swapped={swapped:6d} far_outliers={far:6d} median=({med_lat:.2f},{med_lng:.2f})")

print()
print("=== CSV latitude sanity (latitude column must be 17..72) ===")
import csv as csvmod
for c in s['cities']:
    slug = c['slug']
    bad = 0
    total = 0
    for e in c['csv_files']:
        cf = e['file'] if isinstance(e, dict) else e
        path = f'data/{cf}' if cf.startswith('csv/') else f'data/csv/{cf}'
        with open(path) as fh:
            r = csvmod.DictReader(fh)
            for row in r:
                total += 1
                la = row.get('latitude', '')
                if la:
                    try:
                        v = float(la)
                        if not (17 <= v <= 72):
                            bad += 1
                    except ValueError:
                        bad += 1
    if bad:
        print(f"{slug:26s} csv rows={total} bad_latitude={bad}")
print("done")
