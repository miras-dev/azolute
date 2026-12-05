"""Build the link-preview image (og:image), img/brand/azolute-og-1200x630.jpg.

The horizon layout from the brand guide: Sky above 62 %, Ground below, the
instrument on the line. Its disc is left out because it would match the page:
only the ticks, the pointer, the A and a faint sky ring show.

Panchang is not in this repo (its licence does not allow publishing the files):
download it from fontshare.com and point AZ_PANCHANG_WOFF2 at Panchang-Bold.woff2
from the package's Fonts/WEB/fonts folder. Inter must be installed locally.

    AZ_PANCHANG_WOFF2=/path/to/Panchang-Bold.woff2 python3 scripts/brand/build_og_image.py

Needs Pillow and Node with Playwright (PLAYWRIGHT_DIR, default /opt/node-tools/node_modules).
The template lives in this .py file on purpose: every .html file in the repo is
uploaded to the live site.
"""
import os
import re
import subprocess
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(HERE, "..", "..", "img", "brand")
OUT = os.path.join(BRAND, "azolute-og-1200x630.jpg")
FONT = os.environ.get("AZ_PANCHANG_WOFF2", "Panchang-Bold.woff2")
PLAYWRIGHT = os.environ.get("PLAYWRIGHT_DIR", "/opt/node-tools/node_modules")

W, H = 1200, 630
HORIZON = round(H * 0.62)          # 390
D = 500                            # instrument size
CX = 915                           # instrument centre
HEADLINE = "Your business, running itself."
SUBLINE = "Websites, automations and AI systems that remove the manual work."
URL = "azolute.one"


def inline_svg(name, w, h):
    s = open(os.path.join(BRAND, name)).read()
    s = re.sub(r"<title>.*?</title>", "", s)
    return re.sub(r' width="[^"]+" height="[^"]+"', f' width="{w}" height="{h}"', s, count=1)


def instrument():
    s = inline_svg("azolute-symbol-instrument.svg", D, D)
    s = s.replace('<circle cx="50" cy="50" r="50" fill="#24194F"/>', "")
    return s.replace('<path fill="#8050F0" d="M1.461 62 A50 50 0 1 1 98.539 62 Z"/>',
                     '<path d="M1.98 62 A49.5 49.5 0 1 1 98.02 62" fill="none" '
                     'stroke="#FFFFFF" stroke-width="0.5" opacity="0.22"/>')


def page():
    logo_h = 42
    logo = inline_svg("azolute-logo-horizontal-one-colour-white.svg", round(logo_h * 6.34725, 1), logo_h)
    top = HORIZON - 0.62 * D
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Panchang; src: url('file://{os.path.abspath(FONT)}') format('woff2'); font-weight: 700; }}
* {{ margin: 0; box-sizing: border-box; }}
body {{ width: {W}px; height: {H}px; position: relative; overflow: hidden; background: #24194F; font-family: Inter, Arial, sans-serif; }}
.sky {{ position: absolute; left: 0; top: 0; width: {W}px; height: {HORIZON}px; background: #8050F0; }}
.inst {{ position: absolute; left: {CX - D / 2}px; top: {top}px; width: {D}px; height: {D}px; }}
.logo {{ position: absolute; left: 72px; top: 64px; }}
h1 {{ position: absolute; left: 72px; bottom: {H - HORIZON + 56}px; width: 620px; font-family: Panchang; font-weight: 700;
      font-size: 54px; line-height: 1.06; color: #fff; }}
p {{ position: absolute; left: 72px; top: {HORIZON + 46}px; width: 640px; font-size: 27px; line-height: 1.42; color: #C9C3E8; }}
.url {{ position: absolute; left: 72px; bottom: 50px; font-size: 23px; font-weight: 600; color: #A78BFA; letter-spacing: 0.02em; }}
</style></head><body>
<div class="sky"></div>
<div class="inst">{instrument()}</div>
<div class="logo">{logo}</div>
<h1>{HEADLINE}</h1>
<p>{SUBLINE}</p>
<div class="url">{URL}</div>
</body></html>"""


def main():
    if not os.path.exists(FONT):
        raise SystemExit("Set AZ_PANCHANG_WOFF2 to Panchang-Bold.woff2 (see the docstring).")
    with tempfile.TemporaryDirectory() as tmp:
        html, png = os.path.join(tmp, "og.html"), os.path.join(tmp, "og.png")
        open(html, "w").write(page())
        js = (f"const {{ chromium }} = require({os.path.join(PLAYWRIGHT, 'playwright')!r});"
              "(async () => { const b = await chromium.launch();"
              f" const p = await b.newPage({{ viewport: {{ width: {W}, height: {H} }}, deviceScaleFactor: 2 }});"
              f" await p.goto('file://{html}'); await p.waitForTimeout(600);"
              f" await p.screenshot({{ path: '{png}' }}); await b.close(); }})();")
        subprocess.run(["node", "-e", js], check=True)
        Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS).save(
            OUT, quality=88, optimize=True, progressive=True)
    print(OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
