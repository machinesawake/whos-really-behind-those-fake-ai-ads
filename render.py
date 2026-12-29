# Turns a page into a picture: python render.py board/board.html board/case_board.jpg
# Needs: pip install playwright && playwright install chromium
import os, pathlib, sys
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    page = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
    page.goto(pathlib.Path(src).resolve().as_uri())
    page.evaluate("document.fonts.ready")
    page.screenshot(path=out)
    b.close()
