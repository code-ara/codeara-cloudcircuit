"""Headless render of the standalone viewer (needs: pip install playwright; playwright install chromium).
usage: python render_check.py out.png [query]   e.g.  "goal=2.224,.484,27.47,.71,3.57&ui=0"
Query: goal=yaw,pit,dist,tx,tz  fov=<half-angle rad>  cfg={json}  burst=1  site=1&p=0.3  ui=0"""
import sys, pathlib
from playwright.sync_api import sync_playwright
out = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'ui=0'
url = (pathlib.Path(__file__).resolve().parents[2] / 'standalone' / 'circuit-viewer.html').as_uri() + '?' + q
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 1440, 'height': 810}); g.goto(url); g.wait_for_timeout(5000); g.screenshot(path=out); b.close()
