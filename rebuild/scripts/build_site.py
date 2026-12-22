"""Build the public GitHub Pages version of the dashboard.

Wraps rebuild/dashboard/index.html (written for Claude's dashboard runtime)
with a plain HTML shell, the theme, d3 and a small runtime shim, and writes it
to index.html at the repository root, which GitHub Pages serves.

Run from the repository root:  python3 rebuild/scripts/build_site.py
"""
from pathlib import Path

root = Path(__file__).resolve().parents[2]
page = (root / "rebuild/dashboard/index.html").read_text(encoding="utf-8")

# The runtime-only meta tags mean nothing on a plain page.
page = "\n".join(l for l in page.splitlines() if not l.startswith('<meta name="dash-'))

shell = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Where poverty lives in America · US poverty index by county</title>
<meta name="description" content="A county-by-county US poverty dashboard: Ash Cunningham's 2018 Looker thesis, rebuilt with 2025 Census data.">
<meta property="og:title" content="Where poverty lives in America">
<meta property="og:description" content="Poverty, income and rent for every US county, rebuilt from a 2018 Looker thesis with current Census data.">
<link rel="stylesheet" href="rebuild/site/theme.css">
<script src="rebuild/site/vendor/d3.min.js"></script>
<script src="rebuild/site/dash-shim.js"></script>
</head>
<body>
<div id="dash-root">
{page}
</div>
<link rel="stylesheet" href="rebuild/site/mobile.css">
<footer class="site-foot">
  <span>Design and build by <a href="https://ashcunningham.com">Ash Cunningham</a></span>
  <span>Data: U.S. Census Bureau (SAIPE 2016 &amp; 2025, ACS 2020–2024)</span>
  <a href="https://github.com/california-ash/ash-looker-thesis">Source on GitHub</a>
</footer>
</body>
</html>
"""

(root / "index.html").write_text(shell, encoding="utf-8")
(root / ".nojekyll").write_text("", encoding="utf-8")
print("wrote", root / "index.html")
