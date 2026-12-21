#!/usr/bin/env python3
"""Tikrina data/*.json: receptų laukus, produktų žymes (need) ir piešinių specifikacijas (art).

Paleisti:  python3 build/validate.py      (išeina su kodu 1, jei randa klaidų)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VESSELS = set("bowl plate skillet dish board glass mug cake pie loaf jar cup".split())
TEXTURES = set("liquid creamy noodles grains chunks leaves crumb plain ice bits layers".split())
PIECES = set("ball oval patty steak fillet crescent roll slice wedge triangle drumstick square cube leaf bun stack blob".split())
GARNISH = set("herb dill dollop cream lemon egg cheese berries powder nuts chili mint sauce bread onion".split())
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
FIELDS = {"id", "name", "en", "cat", "desc", "origin", "prep", "total", "serves", "level", "veg",
          "ing", "steps", "tip", "src", "need"}
OPTIONAL = {"chk"}   # chk: {d: data, n: pastaba} – sulyginta su >=2 šaltiniais šioje patikroje


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


def validate():
    errs = []
    cats = {c["key"] for c in load("categories.json")}
    products = load("products.json")
    keys = {p["k"] for p in products}
    staples = {p["k"] for p in products if p.get("s")}
    pk = [p["k"] for p in products]
    if len(pk) != len(set(pk)):
        errs.append("products.json: pasikartojantys raktai")
    for p in products:
        if not re.fullmatch(r"[a-z0-9-]+", p["k"]) or not p.get("n") or not p.get("c"):
            errs.append(f"products.json: blogas produktas {p}")
    recipes = load("recipes.json")
    art = load("art.json")
    ids = [r.get("id") for r in recipes]
    if len(ids) != len(set(ids)):
        errs.append("recipes.json: pasikartojantys id")
    names = [r.get("name", "").strip().lower() for r in recipes]
    if len(names) != len(set(names)):
        errs.append("recipes.json: pasikartojantys pavadinimai")
    for r in recipes:
        i = r.get("id", "?")
        if not FIELDS <= set(r) or set(r) - FIELDS - OPTIONAL:
            errs.append(f"{i}: laukai {sorted((set(r) ^ FIELDS) - OPTIONAL)}")
            continue
        if "chk" in r:
            c = r["chk"]
            if not (isinstance(c, dict) and set(c) == {"d", "n"} and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(c["d"]))
                    and isinstance(c["n"], str) and 10 <= len(c["n"]) <= 400):
                errs.append(f"{i}: chk turi būti {{d: 'YYYY-MM-DD', n: pastaba}}")
            if len(r["src"]) < 2:
                errs.append(f"{i}: pažymėtas sulygintu (chk), bet šaltinių mažiau nei 2")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i):
            errs.append(f"{i}: blogas id")
        if r["cat"] not in cats:
            errs.append(f"{i}: nežinomas skyrius {r['cat']}")
        for k in ("name", "desc", "origin", "serves", "tip"):
            if not isinstance(r[k], str) or not r[k].strip():
                errs.append(f"{i}: tuščias {k}")
        if not (isinstance(r["prep"], int) and isinstance(r["total"], int) and 0 < r["prep"] <= r["total"]):
            errs.append(f"{i}: laikai prep={r['prep']} total={r['total']}")
        if r["level"] not in (1, 2, 3) or not isinstance(r["veg"], bool):
            errs.append(f"{i}: level/veg")
        if not r["ing"] or not all(isinstance(g, dict) and isinstance(g.get("t"), str) and g.get("i")
                                   and all(isinstance(x, str) and x.strip() for x in g["i"]) for g in r["ing"]):
            errs.append(f"{i}: ingredientų grupės {{t, i}}")
        if not (3 <= len(r["steps"]) <= 12) or not all(isinstance(s, str) and len(s) >= 20 for s in r["steps"]):
            errs.append(f"{i}: žingsniai")
        if not isinstance(r["src"], list) or any(not re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", s) for s in r["src"]):
            errs.append(f"{i}: šaltiniai turi būti domenų sąrašas")
        seen = set(); nonstaple = 0; core = 0
        for n in r["need"]:
            if not isinstance(n, list) or len(n) not in (2, 3) or n[1] not in (0, 1):
                errs.append(f"{i}: need elementas {n}"); continue
            if n[0] not in keys:
                errs.append(f"{i}: nežinomas produktas {n[0]}")
            if n[0] in seen:
                errs.append(f"{i}: produktas du kartus {n[0]}")
            seen.add(n[0])
            if len(n) == 3 and (not isinstance(n[2], list) or any(a not in keys or a == n[0] for a in n[2])):
                errs.append(f"{i}: blogi pakaitalai {n}")
            if n[0] not in staples:
                nonstaple += 1; core += n[1]
        if nonstaple < 2 or core < 1:
            errs.append(f"{i}: reikia >=2 nebazinių produktų ir >=1 pagrindinio")
        s = art.get(i)
        if not isinstance(s, dict):
            errs.append(f"{i}: nėra piešinio specifikacijos"); continue
        if s.get("v") not in VESSELS: errs.append(f"{i}: art.v")
        if "t" in s and s["t"] not in TEXTURES: errs.append(f"{i}: art.t")
        if "p" in s and s["p"] not in PIECES: errs.append(f"{i}: art.p")
        if "n" in s and not (isinstance(s["n"], int) and 0 <= s["n"] <= 9): errs.append(f"{i}: art.n")
        if not isinstance(s.get("c"), list) or not 1 <= len(s["c"]) <= 3 or not all(isinstance(c, str) and HEX.match(c) for c in s["c"]):
            errs.append(f"{i}: art.c")
        if any(g not in GARNISH for g in s.get("g", [])) or len(s.get("g", [])) > 3: errs.append(f"{i}: art.g")
        if set(s) - {"v", "t", "p", "n", "c", "g", "s", "bowl", "lattice", "drip", "straw"}: errs.append(f"{i}: art laukai")
    extra = set(art) - set(ids)
    if extra:
        errs.append(f"art.json: specifikacijos be recepto {sorted(extra)[:5]}")
    return errs, len(recipes)


def main():
    errs, n = validate()
    if errs:
        print(f"KLAIDOS ({len(errs)}):"); print("\n".join(errs[:100])); return 1
    print(f"OK: {n} receptų, duomenys tvarkingi"); return 0


if __name__ == "__main__":
    sys.exit(main())
