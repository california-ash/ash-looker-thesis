/* A small stand-in for Claude's dashboard runtime, so the dashboard page in
   rebuild/dashboard/index.html runs as a plain static web page.
   It provides dash.data, dash.calc, dash.draw and dash.colors, loading the
   datasets from rebuild/data/. */
(function () {
  var BASE = (window.PV_DATA_BASE || 'rebuild/data/');
  var SOURCES = {
    counties:    { file: 'county_poverty_2025.csv', type: 'csv' },
    rent:        { file: 'county_rent_history.csv', type: 'csv' },
    states:      { file: 'state_poverty_2025.csv',  type: 'csv' },
    shapes:      { file: 'county_shapes.json',      type: 'json' },
    stateshapes: { file: 'state_shapes.json',       type: 'json' }
  };

  var results = {};   // id -> {status, data, columns, message}
  var calcs = {};     // id -> {inputs, fn}
  var calcCache = {}; // id -> result
  var draws = {};     // name -> spec (function or {mount, update})
  var made = new WeakMap(); // element -> what mount returned
  var redrawQueued = false;

  function load(id) {
    var src = SOURCES[id];
    if (!src) { results[id] = { status: 'missing', data: [], message: 'Unknown source ' + id }; return; }
    results[id] = { status: 'loading', data: [] };
    var p = src.type === 'csv' ? d3.csv(BASE + src.file) : d3.json(BASE + src.file);
    p.then(function (d) {
      var cols = d && d.columns ? d.columns.slice() : undefined;
      results[id] = { status: 'ok', data: d, columns: cols };
    }, function (err) {
      results[id] = { status: 'error', data: [], message: String(err && err.message || err) };
    }).then(function () { calcCache = {}; queueRedraw(); });
  }

  function data(id) {
    if (calcs[id]) return calcData(id);
    if (!results[id]) load(id);
    return results[id];
  }

  function calcData(id) {
    if (calcCache[id]) return calcCache[id];
    var c = calcs[id];
    var ins = c.inputs.map(function (i) { return data(i); });
    var bad = ins.find(function (r) { return r.status === 'error' || r.status === 'missing'; });
    if (bad) return { status: 'error', data: null, message: bad.message };
    if (ins.some(function (r) { return r.status !== 'ok'; })) return { status: 'loading', data: null };
    var out;
    try {
      out = { status: 'ok', data: c.fn.apply(null, ins.map(function (r) { return r.data; })) };
    } catch (e) {
      console.error('calc ' + id, e);
      out = { status: 'error', data: null, message: String(e.message || e) };
    }
    calcCache[id] = out;
    return out;
  }

  function calc(id, spec) { calcs[id] = spec; delete calcCache[id]; }

  function runDraw(name) {
    var spec = draws[name];
    if (!spec) return;
    document.querySelectorAll('[data-draw="' + name + '"]').forEach(function (el) {
      try {
        if (typeof spec === 'function') {
          spec(el);
        } else {
          if (!made.has(el)) made.set(el, spec.mount ? spec.mount(el) : {});
          if (spec.update) spec.update(el, made.get(el));
        }
      } catch (e) { console.error('draw ' + name, e); }
    });
  }

  function draw(name, spec) {
    if (spec !== undefined) draws[name] = spec;
    runDraw(name);
  }

  function redrawAll() { Object.keys(draws).forEach(runDraw); }
  function queueRedraw() {
    if (redrawQueued) return;
    redrawQueued = true;
    requestAnimationFrame(function () { redrawQueued = false; redrawAll(); });
  }

  // Drawings that size themselves from their width get redrawn when the window changes size.
  var lastW = window.innerWidth, t;
  window.addEventListener('resize', function () {
    if (window.innerWidth === lastW) return;
    lastW = window.innerWidth;
    clearTimeout(t);
    t = setTimeout(function () {
      Object.keys(draws).forEach(function (n) { if (typeof draws[n] !== 'function') runDraw(n); });
    }, 150);
  });

  window.dash = {
    data: data,
    calc: calc,
    draw: draw,
    refresh: function (id) { delete results[id]; data(id); },
    params: function () { return {}; },
    setParams: function () {},
    resetParams: function () {},
    setLink: function () {},
    // "Clay" series palette
    colors: ['#c4633f', '#3b6e8f', '#8a6d3b', '#5b8a5a', '#8c4f7a', '#4f5d75', '#b08a2e', '#6b7f8c']
  };

  // Start loading everything right away.
  Object.keys(SOURCES).forEach(function (id) { if (!results[id]) load(id); });
})();
