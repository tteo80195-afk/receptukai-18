#!/usr/bin/env python3
"""Surenka site/recipes.js iš data/*.json.

Įvestis:  data/categories.json, data/products.json, data/recipes.json, data/art.json
Išvestis: site/recipes.js  (window.MENU = {cats, recipes, products, ...}) – viskas, ko reikia sąrašui, paieškai ir planui
          site/details.js  (window.MENU_DETAILS = {id: [desc, ing, steps, tip, chk]}) – recepto tekstas, kraunamas fone,
          kad pirmas puslapio atidarymas būtų ~5 kartus mažesnis

Paleisti:  python3 build/build.py
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich import Enricher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def build():
    cats = load("categories.json")
    products = load("products.json")
    recipes = load("recipes.json")
    art = load("art.json")
    en = Enricher()
    out = []
    for r in recipes:
        r = dict(r)
        r["art"] = art.get(r["id"])
        r["al"], r["alm"] = en.allergens(r)   # 14 ES alergenų: yra / gali būti
        r["sf"] = en.safety(r)                # maisto saugos kodai (data/safety.json)
        out.append(r)
    sf = load("safety.json")
    menu = {
        "cats": cats,
        "recipes": out,
        "products": products,
        "verified": sum(1 for r in out if len(r.get("src") or []) >= 2),
        "checked": sum(1 for r in out if r.get("chk")),
        "allergens": {k: {"n": v[0], "d": v[1]} for k, v in en.al["codes"].items()},
        "season": load("seasons.json")["months"],   # produktas -> mėnesiai (Lietuvos derlius)
        "shelf": load("shelf.json")["days"],        # greitai gendantys produktai -> dienos šaldytuve
        "safety": {"temps": sf["temps"], "warn": sf["warn"], "src": sorted(sf["saltiniai"])},
    }
    core = dict(menu)
    core["recipes"] = [{k: v for k, v in r.items() if k not in DETAIL} for r in out]
    det = {r["id"]: [r.get(k) for k in DETAIL] for r in out}
    files = {
        "recipes.js": "window.MENU=" + json.dumps(core, ensure_ascii=False, separators=(",", ":")) + ";\n",
        "details.js": "window.MENU_DETAILS=" + json.dumps(det, ensure_ascii=False, separators=(",", ":")) + ";\n",
    }
    return files, menu


DETAIL = ["desc", "ing", "steps", "tip", "chk"]   # tvarka svarbi: site/index.html skaito masyvą pagal ją


def main():
    files, menu = build()
    for name, text in files.items():
        with open(os.path.join(ROOT, "site", name), "w", encoding="utf-8") as f:
            f.write(text)
    print(f"site/recipes.js + details.js: {len(menu['recipes'])} receptų, {len(menu['products'])} produktų, "
          f"{menu['verified']} sulyginti su >=2 šaltiniais (iš jų {menu['checked']} šioje patikroje), "
          + ", ".join(f"{n} {len(t.encode())//1024} KB" for n, t in files.items()))


if __name__ == "__main__":
    sys.exit(main())
