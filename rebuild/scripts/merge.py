import json, sys, os
D = sys.argv[1]
def acs(t, cols):
    out = {}
    with open(os.path.join(D, t + '.dat')) as f:
        hdr = f.readline().strip().split('|')
        idx = [hdr.index(c) for c in cols]
        for line in f:
            if not line.startswith('0500000US'): continue
            p = line.rstrip('\n').split('|')
            vals = []
            for i in idx:
                try: v = float(p[i])
                except: v = None
                if v is not None and v < 0: v = None
                vals.append(v)
            out[p[0][9:]] = vals
    return out
def saipe(fn):
    out = {}
    for line in open(os.path.join(D, fn), encoding='latin-1'):
        st, co = line[0:2], line[3:6].strip()
        if co == '0': continue
        t = line.split()
        def num(x):
            try: return float(x)
            except: return None
        name = line[193:238].strip()
        out[st + co.zfill(3)] = dict(pov=num(t[5]), kids=num(t[11]), inc=num(t[20]), name=name, st=line[239:241])
    return out
pop = acs('b01003', ['B01003_E001'])
pov = acs('b17001', ['B17001_E001', 'B17001_E002'])
inc = acs('b19013', ['B19013_E001'])
rent = acs('b25064', ['B25064_E001'])
home = acs('b25077', ['B25077_E001'])
earn = acs('b20002', ['B20002_E001'])
s24, s16 = saipe('saipe2024.txt'), saipe('saipe2016.txt')
rows = {}
for fips, s in s24.items():
    a = pov.get(fips, [None, None])
    rows[fips] = dict(n=s['name'], s=s['st'], pov=s['pov'], kids=s['kids'], inc=s['inc'],
        pov16=s16.get(fips, {}).get('pov'), inc16=s16.get(fips, {}).get('inc'),
        pop=pop.get(fips, [None])[0], acspov=(round(100*a[1]/a[0], 1) if a[0] else None),
        rent=rent.get(fips, [None])[0], home=home.get(fips, [None])[0], earn=earn.get(fips, [None])[0])
json.dump(rows, open(sys.argv[2], 'w'), separators=(',', ':'))
print(len(rows), sum(1 for r in rows.values() if r['pov16'] is None), sum(1 for r in rows.values() if r['rent'] is None), sum(1 for r in rows.values() if r['pop'] is None))
print(rows['06037'], rows['01001'])
