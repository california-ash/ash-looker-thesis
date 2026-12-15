import json, csv, sys
rows = json.load(open(sys.argv[1]))
geo = json.load(open(sys.argv[2]))
w = csv.writer(open(sys.argv[3], 'w', newline=''))
w.writerow(['fips','county','state','poverty_rate_2024','child_poverty_rate_2024','median_household_income_2024','poverty_rate_2016','median_household_income_2016','population','median_gross_rent','median_home_value','median_earnings'])
def f(v, nd=0):
    if v is None: return ''
    return str(int(round(v))) if nd == 0 else str(round(v, nd))
n=0
for k in sorted(rows):
    r = rows[k]
    if k not in geo['counties']: print('nogeo', k, r['n']); continue
    w.writerow([k, r['n'], r['s'], f(r['pov'],1), f(r['kids'],1), f(r['inc']), f(r['pov16'],1), f(r['inc16']), f(r['pop']), f(r['rent']), f(r['home']), f(r['earn'])]); n+=1
print(n)
