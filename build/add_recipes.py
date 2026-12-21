#!/usr/bin/env python3
"""Prideda naujus, jau sulygintus receptus į data/.

Įvesties failas (JSON):
  {"recipes": [pilnas receptas su visais data/recipes.json laukais + "chk": {"d": "YYYY-MM-DD", "n": "..."}],
   "art": {"<id>": piešinio specifikacija},
   "products": [{"k", "n", "c", "s": false, "allergens": [kodai], "maybe": [kodai]}]   // tik nauji produktai, nebūtina}

Taisyklės: kiekvienas naujas receptas turi chk ir >=2 šaltinius, piešinį, unikalų id ir pavadinimą; produktai – tik nauji raktai.
Alergenai ir saugos žymės apskaičiuojami build/enrich.py pagal produktus ir tekstą.

  python3 build/add_recipes.py --check failas.json ...   tik patikrina
  python3 build/add_recipes.py failas.json ...           patikrina ir įrašo (recipes.json, art.json, products.json, allergens.json)
"""
import copy, importlib.util, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda n: os.path.join(ROOT, "data", n)


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def jsave(p, obj):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def merge(files):
    recipes, art, products, allergens = jload(D("recipes.json")), jload(D("art.json")), jload(D("products.json")), jload(D("allergens.json"))
    recipes, art, products, allergens = map(copy.deepcopy, (recipes, art, products, allergens))
    errs, added = [], []
    ids = {r["id"] for r in recipes}; names = {r["name"].strip().lower() for r in recipes}; pkeys = {p["k"] for p in products}
    codes = set(allergens["codes"])
    for fn in files:
        inp = jload(fn)
        for p in inp.get("products", []):
            k = p.get("k")
            if k in pkeys:
                errs.append(f"{fn}: produktas {k} jau yra"); continue
            bad = [c for c in p.get("allergens", []) + p.get("maybe", []) if c not in codes]
            if bad:
                errs.append(f"{fn}: produktas {k}: nežinomi alergenų kodai {bad}")
            products.append({"k": k, "n": p.get("n"), "c": p.get("c"), "s": bool(p.get("s", False))})
            allergens["products"][k] = p.get("allergens", [])
            if p.get("maybe"):
                allergens["maybe"][k] = p["maybe"]
            pkeys.add(k)
        for r in inp.get("recipes", []):
            i = r.get("id")
            if i in ids:
                errs.append(f"{i}: toks id jau yra"); continue
            if r.get("name", "").strip().lower() in names:
                errs.append(f"{i}: toks pavadinimas jau yra ({r.get('name')})")
            if "chk" not in r or len(r.get("src") or []) < 2:
                errs.append(f"{i}: naujas receptas turi būti sulygintas (chk ir >=2 šaltiniai)")
            if i not in inp.get("art", {}):
                errs.append(f"{i}: nėra piešinio specifikacijos")
            recipes.append(r); ids.add(i); names.add(r.get("name", "").strip().lower()); added.append(i)
            if i in inp.get("art", {}):
                art[i] = inp["art"][i]
    spec = importlib.util.spec_from_file_location("validate", os.path.join(ROOT, "build", "validate.py"))
    v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
    mem = {"recipes.json": recipes, "art.json": art, "products.json": products, "allergens.json": allergens}
    old = v.load
    v.load = lambda n: mem[n] if n in mem else old(n)
    try:
        e2, _ = v.validate()
    finally:
        v.load = old
    errs += e2
    return errs, added, recipes, art, products, allergens


def main(argv):
    check = argv and argv[0] == "--check"
    files = argv[1:] if check else argv
    errs, added, recipes, art, products, allergens = merge(files)
    if errs:
        print(f"KLAIDOS ({len(errs)}):"); print("\n".join(errs[:80])); return 1
    if check:
        print(f"OK: galima pridėti {len(added)} receptų"); return 0
    # keep category blocks together: insert each new recipe after the last recipe of its category
    base = [r for r in recipes if r["id"] not in set(added)]
    for r in [r for r in recipes if r["id"] in set(added)]:
        last = max((k for k, x in enumerate(base) if x["cat"] == r["cat"]), default=len(base) - 1)
        base.insert(last + 1, r)
    jsave(D("recipes.json"), base); jsave(D("art.json"), art); jsave(D("products.json"), products); jsave(D("allergens.json"), allergens)
    print(f"pridėta {len(added)} receptų"); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
