"""Build county_rent_history.csv: median gross rent (ACS table B25064) per county
for 5-year releases ending 2016 and 2019-2024, plus the US total as fips 00000.

Usage: python3 rent.py RAW_DIR COUNTY_CSV OUT_CSV
RAW_DIR holds r2019.dat .. r2024.dat (table-based summary files), r2016.json
(county -> value, from the 2016 sequence-based files: sequence 106, column 59)
and us16/e20165us0106000.txt for the 2016 US figure. See fetch.sh.
"""
import csv, json, os, sys
raw, counties_csv, out_csv = sys.argv[1:4]
keep = {r['fips'] for r in csv.DictReader(open(counties_csv))}
ser = {}
for f, v in json.load(open(os.path.join(raw, 'r2016.json'))).items():
    ser.setdefault(f, {})[2016] = v
for r in csv.reader(open(os.path.join(raw, 'us16', 'e20165us0106000.txt'))):
    if r[5] == '0000001':
        ser.setdefault('00000', {})[2016] = r[59]
for y in range(2019, 2025):
    for line in open(os.path.join(raw, f'r{y}.dat')):
        p = line.strip().split('|')
        if p[0].startswith('0500000US'):
            ser.setdefault(p[0][9:], {})[y] = p[1]
        elif p[0] == '0100000US':
            ser.setdefault('00000', {})[y] = p[1]
w = csv.writer(open(out_csv, 'w', newline=''))
w.writerow(['fips', 'survey_end_year', 'median_gross_rent'])
for f in sorted(ser):
    if f != '00000' and f not in keep:
        continue
    for y, v in sorted(ser[f].items()):
        try:
            v = int(v)
        except ValueError:
            continue
        if v >= 0:
            w.writerow([f, y, v])
