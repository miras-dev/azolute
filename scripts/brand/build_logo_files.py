"""Azolute brand assets: clean standalone SVG masters for the Autopilot logo (plain paths, no masks).

Writes every SVG in img/brand/. The wordmark is outlined from Sora Bold (SIL Open Font License;
the brand's heading font since 5 Dec 2026, replacing Panchang). Get the static Sora-Bold.ttf from
Google Fonts (fonts.googleapis.com/css2?family=Sora:wght@700 lists the .ttf) and point AZ_SORA at it:

    pip install fonttools uharfbuzz
    AZ_SORA=/path/to/Sora-Bold.ttf python3 scripts/brand/build_logo_files.py
    python3 scripts/brand/build_pngs.py        # PNG sizes, favicon.ico, apple-touch-icon.png

Geometry (100-unit box): disc r50, horizon at 62, A tip 12, base 74, half-angle 22 deg, stroke 8.2,
wings x12..88 at y46.75 (6.5 high). The scale (ticks) is for the website and the brand guide only.
"""
import math, json, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import uharfbuzz as hb

VIO, DEEP, BLK, WHT, SOFT = "#8050F0", "#24194F", "#0B0B12", "#FFFFFF", "#A78BFA"
HZ, TIP, BASE, HALF, W = 62.0, 12.0, 74.0, 22.0, 8.2
WING = (12.0, 46.75, 76.0, 6.5)            # x, y, width, height
FONT = os.environ.get("AZ_SORA", "Sora-Bold.ttf")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "img", "brand")

f = lambda v: f"{v:.3f}".rstrip("0").rstrip(".")
def P(pts): return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"

T, S = math.tan(math.radians(HALF)), math.sin(math.radians(HALF))
IT = TIP + W / S
def outer_x(y): return (y - TIP) * T          # half width of the outer edge at y
def inner_x(y): return (y - IT) * T
A_FULL = [(50 - outer_x(BASE), BASE), (50, TIP), (50 + outer_x(BASE), BASE), (50 + inner_x(BASE), BASE), (50, IT), (50 - inner_x(BASE), BASE)]
A_SKY = [(50 - outer_x(HZ), HZ), (50, TIP), (50 + outer_x(HZ), HZ), (50 + inner_x(HZ), HZ), (50, IT), (50 - inner_x(HZ), HZ)]
LEG_L = [(50 - outer_x(HZ), HZ), (50 - outer_x(BASE), BASE), (50 - inner_x(BASE), BASE), (50 - inner_x(HZ), HZ)]
LEG_R = [(50 + outer_x(HZ), HZ), (50 + outer_x(BASE), BASE), (50 + inner_x(BASE), BASE), (50 + inner_x(HZ), HZ)]

def wing_path(k=1.0, cx=50, cy=50):
    x, y, w, h = WING; r = 1.1
    tr = lambda px, py: (cx + (px - cx) * k, cy + (py - cy) * k)
    (x0, y0), (x1, y1) = tr(x, y), tr(x + w, y + h); r *= k
    return (f"M{f(x0+r)} {f(y0)} H{f(x1-r)} A{f(r)} {f(r)} 0 0 1 {f(x1)} {f(y0+r)} V{f(y1-r)} A{f(r)} {f(r)} 0 0 1 {f(x1-r)} {f(y1)} "
            f"H{f(x0+r)} A{f(r)} {f(r)} 0 0 1 {f(x0)} {f(y1-r)} V{f(y0+r)} A{f(r)} {f(r)} 0 0 1 {f(x0+r)} {f(y0)} Z")

def scaled(pts, k, cx=50, cy=50): return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts]

def aircraft(ink, k=1.0):
    return f'<path fill="{ink}" d="{wing_path(k)} {P(scaled(A_FULL, k))}"/>'

HX = math.sqrt(50 ** 2 - (HZ - 50) ** 2)
SKY_D = f"M{f(50-HX)} {f(HZ)} A50 50 0 1 1 {f(50+HX)} {f(HZ)} Z"
GROUND_D = f"M{f(50-HX)} {f(HZ)} A50 50 0 0 0 {f(50+HX)} {f(HZ)} Z"

def ticks(ink):
    """The quiet cockpit scale (website and brand guide only)."""
    out = []
    for a in (-60, -45, -30, -20, -10, 10, 20, 30, 45, 60):
        big = abs(a) in (30, 60); r1 = 45.0; r2 = r1 - (7.0 if big else 4.5)
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        out.append(f'<line x1="{f(50+r1*s)}" y1="{f(50-r1*c)}" x2="{f(50+r2*s)}" y2="{f(50-r2*c)}" stroke="{ink}" '
                   f'stroke-width="{1.9 if big else 1.3}" stroke-linecap="round" opacity="{0.45 if big else 0.28}"/>')
    k = 0.8; cy = 7.7
    out.append(f'<path fill="{ink}" opacity="0.6" d="{P([(50, cy-3.1*k), (50-3.7*k, cy+3.1*k), (50+3.7*k, cy+3.1*k)])}"/>')
    return "".join(out)

def svg(vb, inner, title="Azolute"):
    x, y, w, h = vb
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x)} {f(y)} {f(w)} {f(h)}" width="{f(w*4)}" height="{f(h*4)}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{inner}</svg>\n')

# ---------- symbol variants (inner content in the 0..100 box) ----------
DISC = f'<circle cx="50" cy="50" r="50" fill="{DEEP}"/><path fill="{VIO}" d="{SKY_D}"/>'   # ground underneath: no seam at the horizon
def symbol_colour(): return f'{DISC}{aircraft(WHT)}'
def symbol_instrument(): return f'{DISC}{ticks(WHT)}{aircraft(WHT, 0.8)}'
def symbol_one(ink):
    ring = "M0 50 A50 50 0 1 1 100 50 A50 50 0 1 1 0 50 Z M5 50 A45 45 0 1 0 95 50 A45 45 0 1 0 5 50 Z"
    return (f'<path fill="{ink}" fill-rule="evenodd" d="{ring}"/>'
            f'<path fill="{ink}" fill-rule="evenodd" d="{GROUND_D} {P(LEG_L)} {P(LEG_R)}"/>'
            f'<path fill="{ink}" d="{wing_path()} {P(A_SKY)}"/>')
def app_square(k=1.0):
    return (f'<rect width="100" height="100" fill="{DEEP}"/><rect width="100" height="{f(HZ)}" fill="{VIO}"/>{aircraft(WHT, k)}')
def app_rounded():
    return (f'<clipPath id="az-sq"><rect width="100" height="100" rx="22.4"/></clipPath><g clip-path="url(#az-sq)">{app_square()}</g>')

# ---------- wordmark ----------
def wordmark_paths(text="AZOLUTE", track=0.05):
    tt = TTFont(FONT); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); upm = tt["head"].unitsPerEm
    blob = hb.Blob.from_file_path(FONT); font = hb.Font(hb.Face(blob))
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, {"kern": True, "liga": True})
    x = 0; ds = []; bp = BoundsPen(gs)
    n = len(buf.glyph_infos)
    for k, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        g = order[info.codepoint]; pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)))
        gs[g].draw(TransformPen(bp, (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)))
        ds.append(pen.getCommands())
        x += pos.x_advance + (track * upm if k < n - 1 else 0)
    xmin, ymin, xmax, ymax = bp.bounds
    cap = getattr(tt["OS/2"], "sCapHeight", 682)
    return " ".join(ds), (xmin, ymin, xmax, ymax), cap

WD, WB, CAP = wordmark_paths()
def wordmark(fill, s, dx, dy):
    """Wordmark scaled by s (font units to logo units), its baseline at dy, left edge of the ink at dx."""
    return f'<path fill="{fill}" transform="translate({f(dx - WB[0]*s)} {f(dy)}) scale({s:.6f})" d="{WD}"/>'

def write(name, content):
    open(os.path.join(OUT, name), "w").write(content); return name

files = []
files.append(write("azolute-symbol.svg", svg((0, 0, 100, 100), symbol_colour())))
files.append(write("azolute-symbol-instrument.svg", svg((0, 0, 100, 100), symbol_instrument(), "Azolute instrument")))
files.append(write("azolute-symbol-one-colour-white.svg", svg((0, 0, 100, 100), symbol_one(WHT))))
files.append(write("azolute-symbol-one-colour-black.svg", svg((0, 0, 100, 100), symbol_one(BLK))))
files.append(write("azolute-symbol-one-colour-violet.svg", svg((0, 0, 100, 100), symbol_one(VIO))))
files.append(write("azolute-app-icon.svg", svg((0, 0, 100, 100), app_square(), "Azolute app icon")))
files.append(write("azolute-app-icon-rounded.svg", svg((0, 0, 100, 100), app_rounded(), "Azolute app icon")))
files.append(write("azolute-app-icon-maskable.svg", svg((0, 0, 100, 100), app_square(0.78), "Azolute app icon")))

# wordmark alone: cap height 100 units
s = 100 / CAP; ww = (WB[2] - WB[0]) * s; top = WB[1] * s; bot = WB[3] * s
for nm, col in (("white", WHT), ("black", BLK), ("violet", VIO)):
    files.append(write(f"azolute-wordmark-{nm}.svg", svg((0, top, ww, bot - top), wordmark(col, s, 0, 0))))

# horizontal lockup: symbol 100, wordmark cap = 100/2.25, gap 30
cap_u = 100 / 2.25; s = cap_u / CAP; gap = 30; base_y = 50 + cap_u / 2
ww = (WB[2] - WB[0]) * s
def horiz(sym, word_col):
    return svg((0, 0, 100 + gap + ww, 100), f'{sym}{wordmark(word_col, s, 100 + gap, base_y)}')
files.append(write("azolute-logo-horizontal-on-dark.svg", horiz(symbol_colour(), WHT)))
files.append(write("azolute-logo-horizontal-on-light.svg", horiz(symbol_colour(), BLK)))
files.append(write("azolute-logo-horizontal-one-colour-white.svg", horiz(symbol_one(WHT), WHT)))
files.append(write("azolute-logo-horizontal-one-colour-black.svg", horiz(symbol_one(BLK), BLK)))

# stacked lockup: wordmark cap 23, gap 24 under the symbol
cap_v = 23.0; s2 = cap_v / CAP; ww2 = (WB[2] - WB[0]) * s2; Wt = max(100, ww2); gap2 = 24
def stacked(sym, word_col):
    sx = (Wt - 100) / 2
    return svg((0, 0, Wt, 100 + gap2 + cap_v),
               f'<g transform="translate({f(sx)} 0)">{sym}</g>{wordmark(word_col, s2, (Wt - ww2) / 2, 100 + gap2 + cap_v)}')
files.append(write("azolute-logo-stacked-on-dark.svg", stacked(symbol_colour(), WHT)))
files.append(write("azolute-logo-stacked-on-light.svg", stacked(symbol_colour(), BLK)))
files.append(write("azolute-logo-stacked-one-colour-white.svg", stacked(symbol_one(WHT), WHT)))
files.append(write("azolute-logo-stacked-one-colour-black.svg", stacked(symbol_one(BLK), BLK)))

json.dump({"files": files, "wordmark_bounds": WB, "cap": CAP, "horizontal_w": 100 + gap + ww, "stacked": [Wt, 100 + gap2 + cap_v]},
          open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
print("\n".join(files)); print(WB, CAP, round(100 + gap + ww, 2), round(Wt, 2))
