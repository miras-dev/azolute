"""PNG exports, favicon.ico and apple-touch-icon.png from the SVG masters in img/brand/.
Needs Node with Playwright (Chromium) and Pillow. Run after build_logo_files.py."""
import json, os, subprocess
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
B = os.path.join(ROOT, "img", "brand")
m = json.load(open(os.path.join(B, "manifest.json")))
hw = m["horizontal_w"]; sw, sh = m["stacked"]
J = []
def j(svg, png, w, h): J.append({"svg": os.path.join(B, svg), "png": png, "w": int(round(w)), "h": int(round(h))})
P = lambda n: os.path.join(B, "png", n)
for s in (1024, 512, 256): j("azolute-symbol.svg", P(f"azolute-symbol-{s}.png"), s, s)
j("azolute-symbol-instrument.svg", P("azolute-symbol-instrument-1024.png"), 1024, 1024)
for c in ("white", "black", "violet"): j(f"azolute-symbol-one-colour-{c}.svg", P(f"azolute-symbol-one-colour-{c}-512.png"), 512, 512)
j("azolute-app-icon.svg", P("azolute-app-icon-1024.png"), 1024, 1024)
j("azolute-app-icon-rounded.svg", P("azolute-app-icon-rounded-512.png"), 512, 512)
for s in (512, 192): j("azolute-app-icon-maskable.svg", P(f"azolute-app-icon-maskable-{s}.png"), s, s)
for v in ("on-dark", "on-light", "one-colour-white", "one-colour-black"):
    j(f"azolute-logo-horizontal-{v}.svg", P(f"azolute-logo-horizontal-{v}.png"), hw * 2, 200)
    j(f"azolute-logo-stacked-{v}.svg", P(f"azolute-logo-stacked-{v}.png"), sw * 4, sh * 4)
wb = m["wordmark_bounds"]; ratio = (wb[2] - wb[0]) / (wb[3] - wb[1])
for c in ("white", "black", "violet"): j(f"azolute-wordmark-{c}.svg", P(f"azolute-wordmark-{c}.png"), 120 * ratio, 120)
tmp = os.path.join(ROOT, ".brand-tmp"); os.makedirs(tmp, exist_ok=True)
for s in (16, 32, 48): j("azolute-symbol.svg", os.path.join(tmp, f"fav-{s}.png"), s, s)
j("azolute-app-icon.svg", os.path.join(ROOT, "apple-touch-icon.png"), 180, 180)
os.makedirs(os.path.join(B, "png"), exist_ok=True)
jobs = os.path.join(tmp, "jobs.json"); json.dump(J, open(jobs, "w"))
subprocess.run(["node", os.path.join(HERE, "render_svgs.js"), jobs], check=True)
ims = [Image.open(os.path.join(tmp, f"fav-{s}.png")).convert("RGBA") for s in (16, 32, 48)]
ims[2].save(os.path.join(ROOT, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32), (48, 48)], append_images=ims[:2])
import shutil; shutil.copy(os.path.join(B, "azolute-symbol.svg"), os.path.join(ROOT, "favicon.svg")); shutil.rmtree(tmp)
print(len(J), "files rendered")
