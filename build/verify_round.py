#!/usr/bin/env python3
"""Sulyginimo ratai: paruošia paketus pagal docs/AUDITAS.md prioritetą ir įrašo nepavykusius.

  python3 build/verify_round.py prepare <katalogas> <paketų skaičius> <paketo dydis>
      -> <katalogas>/in-K.json: receptai be >=2 šaltinių, dar nebandyti (data/verify_failed.json), pagal prioritetą
  python3 build/verify_round.py record <data> <verify-*.json> ...
      -> „nepavyko“ receptai įrašomi į data/verify_failed.json, kad kituose ratuose nebūtų bandomi iš naujo
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAILED = os.path.join(ROOT, "data", "verify_failed.json")
FIELDS = ("id", "name", "cat", "origin", "prep", "total", "serves", "level", "veg", "ing", "steps", "tip", "src", "need")


def load(p, default=None):
    if not os.path.exists(p):
        return default
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main(argv):
    failed = load(FAILED, {})
    if argv[0] == "prepare":
        out, k, size = argv[1], int(argv[2]), int(argv[3])
        audit = load(os.path.join(ROOT, "data", "audit.json"))
        recs = {r["id"]: r for r in load(os.path.join(ROOT, "data", "recipes.json"))}
        todo = [i for i in audit if len(recs[i]["src"]) < 2 and i not in failed]
        todo.sort(key=lambda i: -audit[i]["priority"])
        os.makedirs(out, exist_ok=True)
        for b in range(k):
            part = todo[b * size:(b + 1) * size]
            if not part:
                break
            with open(os.path.join(out, f"in-{b}.json"), "w", encoding="utf-8") as f:
                json.dump([{x: recs[i][x] for x in FIELDS} for i in part], f, ensure_ascii=False, indent=1)
        print(f"nesulyginta ir nebandyta: {len(todo)}; jau nepavyko: {len(failed)}; paruošta {min(len(todo), k * size)}")
    elif argv[0] == "record":
        date = argv[1]
        for fn in argv[2:]:
            for i, v in load(fn, {}).items():
                if v.get("status") == "nepavyko":
                    failed[i] = {"d": date, "n": v.get("n", "")}
        with open(FAILED, "w", encoding="utf-8") as f:
            json.dump(dict(sorted(failed.items())), f, ensure_ascii=False, indent=1)
        print(f"data/verify_failed.json: {len(failed)}")


if __name__ == "__main__":
    main(sys.argv[1:])
