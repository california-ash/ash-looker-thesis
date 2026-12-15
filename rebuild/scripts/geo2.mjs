import fs from 'fs';
const d3 = await import(process.argv[2] + '/d3-geo/dist/d3-geo.mjs');
const read = f => JSON.parse(fs.readFileSync(f));
const dir = process.argv[3];
// d3 wants rings in the opposite winding from RFC 7946 GeoJSON: reverse every ring
const rew = (g) => { if (!g) return g;
  if (g.type === 'Polygon') g.coordinates = g.coordinates.map(r => r.slice().reverse());
  else if (g.type === 'MultiPolygon') g.coordinates = g.coordinates.map(p => p.map(r => r.slice().reverse()));
  else if (g.type === 'GeometryCollection') g.geometries.forEach(rew);
  return g; };
const c = read(dir + '/counties.json'), st = read(dir + '/states.json'), ln = read(dir + '/lines.json');
c.features.forEach(f => rew(f.geometry)); st.features.forEach(f => rew(f.geometry));
const W = 975, H = 610;
const proj = d3.geoAlbersUsa().fitSize([W, H], st);
const path = d3.geoPath(proj).digits(1);
const lines = (ln.features ? ln.features : ln.geometries).map(f => path(f)).join('');
const co = {w: W, h: H, counties: {}, lines, outline: st.features.map(f => path(f)).join('')};
for (const f of c.features) { const p = path(f); if (p) co.counties[f.properties.GEOID] = p; }
const so = {w: W, h: H, states: {}};
for (const f of st.features) { const p = path(f); if (p) so.states[f.properties.STATEFP] = p; }
// sanity: no path should span the whole frame
const span = p => { const n = p.match(/-?\d+(\.\d+)?/g).map(Number); const xs = n.filter((_, i) => i % 2 === 0); return Math.max(...xs) - Math.min(...xs); };
console.log('counties', Object.keys(co.counties).length, 'wide', Object.values(co.counties).filter(p => span(p) > 300).length,
  'states', Object.keys(so.states).length, 'wide', Object.entries(so.states).filter(([k, p]) => span(p) > 400).map(([k]) => k));
fs.writeFileSync(dir + '/county_shapes.json', JSON.stringify(co));
fs.writeFileSync(dir + '/state_shapes.json', JSON.stringify(so));
