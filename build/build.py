#!/usr/bin/env python3
"""Surenka site/recipes.js iš data/*.json.

Įvestis:  data/categories.json, data/products.json, data/recipes.json, data/art.json
Išvestis: site/recipes.js  (window.MENU = {cats, recipes, products, verified})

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
    text = "window.MENU=" + json.dumps(menu, ensure_ascii=False, separators=(",", ":")) + ";\n"
    return text, menu


def main():
    text, menu = build()
    path = os.path.join(ROOT, "site", "recipes.js")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"site/recipes.js: {len(menu['recipes'])} receptų, {len(menu['products'])} produktų, "
          f"{menu['verified']} sulyginti su >=2 šaltiniais (iš jų {menu['checked']} šioje patikroje), {len(text.encode())//1024} KB")


if __name__ == "__main__":
    sys.exit(main())
