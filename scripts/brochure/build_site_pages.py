# Builds brochure.html and de/broschuere.html from the artifact sources in stash/brochure/.
# Run from the repo root: python3 scripts/brochure/build_site_pages.py
import re
GF='<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@600;700&display=swap" rel="stylesheet">\n'
PRINT='''@media print{
@page{size:A4;margin:0}
html,body{background:#0b0b12!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.band{padding-block:34px}
.hero{min-height:297mm;display:flex;flex-direction:column;padding-block:40px}
.hero>.wrap{flex:1;display:flex;flex-direction:column;width:100%}
.hgrid{flex:1;align-items:center}
section[aria-labelledby="who-h"],.levers,.how,.share{break-before:page}
.how{padding-top:34px}
.rows{margin-top:18px}
.row{padding:11px 0;gap:10px 24px;grid-template-columns:minmax(0,230px) minmax(0,1fr)}
.row h3{font-size:18px}
.row h3 small{font-size:13.5px;margin-top:3px}
.chip{font-size:14px;padding:6px 11px}
.chips{gap:6px}
.custom{margin-top:18px;padding:14px 18px}
body{font-size:15.5px}
.lead{font-size:16.5px}
h2{font-size:32px}
.stop p,.rules span,.card p,.promise p,.steps li{font-size:14.5px}
.rules li{padding:10px 0}
.cards,.row,.stop,.rules li,.profile,.steps li,.facts,.promise{break-inside:avoid}
.tap{animation:none}
.fw .r{display:none}
.top a{display:none}
}
'''
def faces(prefix):
    w=''.join(f'@font-face{{font-family:"Inter";font-style:normal;font-weight:{x};font-display:swap;src:url("{prefix}fonts/inter-{x}.woff2") format("woff2")}}\n' for x in (400,500,600))
    return w+f'@font-face{{font-family:"Sora";font-style:normal;font-weight:100 800;font-display:swap;src:url("{prefix}fonts/sora-latin.woff2") format("woff2")}}\n'
def build(src,dst,prefix,meta,top_from,top_to,extra_css=''):
    t=open(src).read()
    assert GF in t; t=t.replace(GF,meta)
    t=t.replace('<style>\n','<style>\n',1)
    i=t.index('*/\n',t.index('<style>'))+3
    t=t[:i]+faces(prefix)+t[i:]
    t=t.replace('</style>',extra_css+PRINT+'</style>',1)
    assert top_from in t; t=t.replace(top_from,top_to,1)
    open(dst,'w').write(t)

V='?v=20261205-brand'
icons=f'<link rel="icon" href="{{p}}favicon.ico{V}" sizes="32x32">\n<link rel="icon" type="image/svg+xml" href="{{p}}favicon.svg{V}">\n<link rel="apple-touch-icon" sizes="180x180" href="{{p}}apple-touch-icon.png{V}">\n'
en_meta=('<meta name="description" content="Azolute is your own engineer: we find where your business is losing money and build the system that brings it back, made for your business. A short introduction for owners, family and friends.">\n'
'<meta name="author" content="Azolute AI Technologies">\n<meta name="robots" content="index, follow">\n'
'<link rel="canonical" href="https://azolute.one/brochure.html">\n<meta name="theme-color" content="#0b0b12">\n'
'<meta property="og:type" content="website">\n<meta property="og:url" content="https://azolute.one/brochure.html">\n'
'<meta property="og:title" content="Azolute: your business on autopilot">\n'
'<meta property="og:description" content="Your own engineer for growing your business. Every system made for you, approved by you with one tap.">\n'
'<meta property="og:image" content="https://azolute.one/img/brand/azolute-og-1200x630.jpg?v=20261205-sora">\n'
'<meta property="og:site_name" content="Azolute AI Technologies">\n'+icons.format(p=''))
build('stash/brochure/azolute-brochure.html','brochure.html','',en_meta,
 '<a href="https://azolute.one">azolute.one</a>','<a href="https://azolute.one/">azolute.one</a>')

de_meta=('<!-- Until the German launch (docs/de-launch-checklist.md): not indexed, not linked, not deployed (deploy.yml skips de/*). -->\n'
'<meta name="robots" content="noindex, nofollow">\n'
'<meta name="description" content="Azolute ist Ihr eigener Entwickler: Wir finden heraus, wo Ihr Betrieb Geld verliert, und bauen das System, das es zurückholt, maßgeschneidert für Ihren Betrieb.">\n'
'<meta name="author" content="Azolute AI Technologies">\n<link rel="canonical" href="https://azolute.one/de/broschuere.html">\n<meta name="theme-color" content="#0b0b12">\n'+icons.format(p='../'))
de_css='h1,h2,h3,p,span,b{overflow-wrap:break-word}\n@media print{.row{grid-template-columns:minmax(0,185px) minmax(0,1fr)!important;padding:8px 0!important}.chip{font-size:13.5px!important;padding:5px 10px!important}.levers .lead{margin-top:8px}}\n'
build('stash/brochure/azolute-broschuere-de.html','de/broschuere.html','../',de_meta,
 '<a href="https://azolute.one">azolute.one</a>','<a href="https://azolute.one/brochure.html" lang="en" hreflang="en">English</a>',de_css)
t=open('de/broschuere.html').read()
t=t.replace('body{hyphens:auto;-webkit-hyphens:auto}\n','',1)
t=t.replace('h1,h2,h3{hyphens:manual;','h1,h2,h3{',1)
open('de/broschuere.html','w').write(t)
