#!/usr/bin/env python3
"""Paruošia savarankišką statinę svetainę dist/skanaus/ (ir pasirinktinai ZIP).

site/index.html yra puslapio turinys be <html>/<head> (taip jį publikuoja Claude artefaktas),
todėl čia jis apgaubiamas pilnu HTML dokumentu.

Paleisti:  python3 build/export.py          -> dist/skanaus/
           python3 build/export.py --zip    -> ir dist/skanaus-svetaine.zip
"""
import os, shutil, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist", "skanaus")

README = """Skanaus! – receptų svetainė „Kas šaldytuve?“

Šiame aplanke yra visa svetainė: index.html, recipes.js (receptai), draw.js (piešiniai) ir fonts/ (šriftai, SIL OFL licencija).
Serverio ir duomenų bazės nereikia – tai statiniai failai.

Kaip paskelbti internete nemokamai (pasirinkite vieną būdą):
1) Netlify Drop: atsidarykite app.netlify.com/drop ir nutempkite šį aplanką į naršyklės langą.
2) GitHub Pages: įkelkite tris failus į saugyklą, Settings → Pages → Branch: main → Save.
3) Cloudflare Pages arba bet kuris kitas hostingas: įkelkite failus į svetainės šakninį aplanką.

Atidaryti savo kompiuteryje: dukart spustelėkite index.html.

Pastaba: šioje versijoje šaldytuvo produktai, mėgstami ir pirkinių sąrašas saugomi naršyklėje
(kiekvienas lankytojas turi savo). Sinchronizacija tarp įrenginių veikia tik Claude artefakto versijoje.
"""

HEAD = ('<!doctype html><html lang="lt"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="description" content="Pažymėkite, ką turite šaldytuve, ir pamatykite, ką galite pagaminti: apie 800 receptų.">'
        '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
        'body{margin:0;font-size:14px;font-family:system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>'
        '</head><body>')


def export(make_zip=False):
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    with open(os.path.join(ROOT, "site", "index.html"), encoding="utf-8") as f:
        page = f.read()
    # puslapio pradžia iki <header> (title, meta, stiliai) keliauja į <head>, likusi dalis – į <body>
    i = page.index("<header")
    head = HEAD.replace("</head><body>", "")
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(head + page[:i] + "</head><body>\n" + page[i:] + "</body></html>\n")
    for name in ("recipes.js", "draw.js"):
        shutil.copy(os.path.join(ROOT, "site", name), os.path.join(OUT, name))
    shutil.copytree(os.path.join(ROOT, "site", "fonts"), os.path.join(OUT, "fonts"))
    with open(os.path.join(OUT, "SKAITYK.txt"), "w", encoding="utf-8") as f:
        f.write(README)
    print("dist/skanaus/:", ", ".join(sorted(os.listdir(OUT))))
    if make_zip:
        z = os.path.join(ROOT, "dist", "skanaus-svetaine.zip")
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
            for dirpath, _, names in os.walk(OUT):
                for name in sorted(names):
                    full = os.path.join(dirpath, name)
                    zf.write(full, "skanaus/" + os.path.relpath(full, OUT))
        print(z, os.path.getsize(z) // 1024, "KB")


if __name__ == "__main__":
    export("--zip" in sys.argv)
