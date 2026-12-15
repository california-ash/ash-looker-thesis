import csv, sys, os
D = sys.argv[1]
def rd(fn):
    out = {}
    for line in open(os.path.join(D, fn), encoding='latin-1'):
        st, co = line[0:2], line[3:6].strip()
        if co != '0' or st == '00': continue
        t = line.split()
        out[st] = dict(pov=float(t[5]), inc=float(t[20]), name=line[193:238].strip(), ab=line[239:241])
    return out
a, b = rd('saipe2024.txt'), rd('saipe2016.txt')
w = csv.writer(open(sys.argv[2], 'w', newline=''))
w.writerow(['state_fips', 'state', 'state_name', 'poverty_rate_2024', 'median_household_income_2024', 'poverty_rate_2016', 'median_household_income_2016'])
for k in sorted(a):
    r = a[k]; o = b.get(k, {})
    w.writerow([k, r['ab'], r['name'], r['pov'], int(r['inc']), o.get('pov', ''), int(o['inc']) if o else ''])
print(len(a))
