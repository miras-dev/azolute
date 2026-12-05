"""Profile-picture options for @azolute.ai (Instagram), the Facebook Page and WhatsApp Business.

Writes 1080x1080 PNGs to docs/brand/profile-picture/ from the logo masters in img/brand/
(nested as they are: the logo is never redrawn). Every platform crops the square to a circle.

  A  colour symbol on Night: the primary logo; symbol 720 px, a quarter of its width clear on every side
  B  the app icon, full bleed: just the A over the horizon (Sky above 62 %, Ground below)
  C  white one-colour symbol on Sky: the guide's logo for Sky (never the colour symbol on Sky)

Also writes preview.png: each option as a circle at Instagram's real size (about 110 px) and large.

    python3 scripts/brand/build_profile_pictures.py      (needs Node with Playwright)
"""
import json, os, re, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BRAND = os.path.join(ROOT, "img", "brand")
OUT = os.path.join(ROOT, "docs", "brand", "profile-picture")
S = 1080
SYM = S * 2 // 3          # 720: clear space = SYM / 4 = 180 on every side

def inner(name):
    s = open(os.path.join(BRAND, name)).read()
    return re.sub(r"<title>.*?</title>", "", s)

def nest(name, x, y, size):
    s = inner(name)
    return re.sub(r'<svg ([^>]*?) width="[^"]+" height="[^"]+"', f'<svg x="{x}" y="{y}" width="{size}" height="{size}" \\1', s, count=1)

o = (S - SYM) // 2
OPTIONS = {
    "a-colour-symbol-on-night": ("A · Colour symbol on Night", f'<rect width="{S}" height="{S}" fill="#0B0B12"/>' + nest("azolute-symbol.svg", o, o, SYM)),
    "b-app-icon": ("B · App icon (just the A)", nest("azolute-app-icon.svg", 0, 0, S)),
    "c-white-symbol-on-sky": ("C · White symbol on Sky", f'<rect width="{S}" height="{S}" fill="#8050F0"/>' + nest("azolute-symbol-one-colour-white.svg", o, o, SYM)),
}

def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">{body}</svg>'

def main():
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        for key, (_, body) in OPTIONS.items():
            p = os.path.join(tmp, key + ".svg"); open(p, "w").write(svg(body))
            jobs.append({"svg": p, "png": os.path.join(OUT, f"azolute-profile-{key}.png"), "w": S, "h": S})
        jf = os.path.join(tmp, "jobs.json"); json.dump(jobs, open(jf, "w"))
        subprocess.run(["node", os.path.join(HERE, "render_svgs.js"), jf], check=True)
        # preview: a fake profile row at real size (110 px circles) in light and dark, then each option large
        cells = "".join(
            f'<div class="opt"><img class="big" src="file://{j["png"]}"><p>{OPTIONS[k][0]}</p>'
            f'<div class="row light"><img class="ig" src="file://{j["png"]}"><div><b>azolute.ai</b><span>Azolute AI</span></div></div>'
            f'<div class="row dark"><img class="ig" src="file://{j["png"]}"><div><b>azolute.ai</b><span>Azolute AI</span></div></div>'
            f'<div class="row light small"><img class="wa" src="file://{j["png"]}"><div><b>Azolute</b><span>WhatsApp chat list, 49 px</span></div></div></div>'
            for k, j in zip(OPTIONS, jobs))
        html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;padding:40px;background:#f4f4f8;font-family:Inter,Arial,sans-serif;display:flex;gap:40px}}
.opt{{width:360px;display:flex;flex-direction:column;gap:14px}} p{{margin:0;font-weight:600;font-size:18px;color:#0B0B12}}
.big{{width:360px;height:360px;border-radius:50%}} .row{{display:flex;align-items:center;gap:18px;padding:16px;border-radius:14px}}
.light{{background:#fff;color:#0B0B12}} .dark{{background:#000;color:#fff}} .row b{{display:block;font-size:16px}} .row span{{font-size:14px;opacity:.6}}
.ig{{width:110px;height:110px;border-radius:50%}} .wa{{width:49px;height:49px;border-radius:50%}}
</style></head><body>{cells}</body></html>"""
        hp = os.path.join(tmp, "preview.html"); open(hp, "w").write(html)
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:1300,height:900},deviceScaleFactor:2});"
              f"await p.goto('file://{hp}');await p.waitForTimeout(300);"
              f"await p.screenshot({{path:'{os.path.join(OUT, 'preview.png')}',fullPage:true}});await b.close()}})();")
        subprocess.run(["node", "-e", js], check=True)
    print("\n".join(sorted(os.listdir(OUT))))

if __name__ == "__main__":
    main()
