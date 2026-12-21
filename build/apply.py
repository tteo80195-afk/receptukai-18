#!/usr/bin/env python3
"""Pritaiko redaktorių ir sulyginimo su šaltiniais rezultatus data/recipes.json.

Formatai:
  sulyginimas (--verify DATA): {id: {status: "sulygintas"|"nepavyko", src: [...], changes: {...}, n: "pastaba"}}
      „sulygintas“ ir >=2 šaltiniai -> pritaikomi changes, įrašomas src ir chk = {d: DATA, n}.
      „nepavyko“ -> receptas nekeičiamas (bet įrašomas į ataskaitą).
  pataisos (be --verify): {id: {laukas: nauja reikšmė, ...}}

Nekeičiami laukai: id, name, cat. Po pritaikymo paleiskite: python3 build/validate.py && make all

Paleisti:  python3 build/apply.py pataisos.json
           python3 build/apply.py --verify 2026-12-21 b0.json b1.json ...
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCKED = {"id", "name", "cat"}
EDITABLE = {"en", "desc", "origin", "prep", "total", "serves", "level", "veg", "ing", "steps", "tip", "need", "src"}
DOMAIN = re.compile(r"^[a-z0-9.-]+\.[a-z]{2,}$")


def clean_domain(d):
    d = d.strip().lower()
    d = re.sub(r"^https?://", "", d).split("/")[0]
    return d[4:] if d.startswith("www.") else d


def main(argv):
    verify_date = None
    if argv and argv[0] == "--verify":
        verify_date, argv = argv[1], argv[2:]
    path = os.path.join(ROOT, "data", "recipes.json")
    with open(path, encoding="utf-8") as f:
        recipes = json.load(f)
    by = {r["id"]: r for r in recipes}
    log = []
    for fn in argv:
        with open(fn, encoding="utf-8") as f:
            patch = json.load(f)
        for rid, p in patch.items():
            if rid not in by:
                print(f"! {fn}: nežinomas receptas {rid}"); continue
            r = by[rid]
            if verify_date:
                src = sorted({clean_domain(d) for d in p.get("src", []) if DOMAIN.match(clean_domain(d))})
                if p.get("status") != "sulygintas" or len(src) < 2:
                    log.append((rid, "nepavyko", p.get("n", ""))); continue
                changes = p.get("changes") or {}
            else:
                src, changes = None, p
            bad = set(changes) - EDITABLE
            if bad & LOCKED or bad:
                print(f"! {rid}: neleidžiami laukai {sorted(bad)} – praleidžiama"); continue
            for k, v in changes.items():
                r[k] = v
            if verify_date:
                r["src"] = src
                note = re.sub(r"\s+", " ", p.get("n", "")).strip()[:400]
                if len(note) < 10:
                    note = f"Sulyginta su {len(src)} šaltiniais."
                r["chk"] = {"d": verify_date, "n": note}
                log.append((rid, "sulygintas", note))
            else:
                log.append((rid, "pataisyta", ", ".join(sorted(changes))))
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(recipes, f, ensure_ascii=False, indent=1)  # tas pats formatas kaip originale
    os.replace(tmp, path)  # atomiškai: skaitantys niekada nemato pusiau įrašyto failo
    for x in log:
        print(" | ".join(x))
    print(f"Pritaikyta: {sum(1 for x in log if x[1] != 'nepavyko')}, nepavyko: {sum(1 for x in log if x[1] == 'nepavyko')}")


if __name__ == "__main__":
    main(sys.argv[1:])
