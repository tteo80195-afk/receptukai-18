#!/usr/bin/env python3
"""Kiekvienam receptui apskaičiuoja alergenus ir maisto saugos įspėjimus (naudoja build.py ir testai).

Alergenai (14 ES alergenų, data/allergens.json):
  products  – produkto raktas -> alergenai (tikrai yra)
  maybe     – produkto raktas -> alergenai, kurių gali būti (pvz. sultinio kubeliuose – salierų)
  text      – [reguliarioji išraiška, alergenai, 0 = yra / 1 = gali būti] ingredientų eilutėms (Vorčesterio padažas,
              sezamų sėklos, vynas...), nes ne kiekvienas ingredientas turi produkto raktą.
Sauga (data/safety.json): temps – vidinės temperatūros pagal mėsos rūšį, warn – įspėjimai, manual – rankinės išimtys.

Paleisti:  python3 build/enrich.py kugelis carbonara   -> parodo receptų alergenus ir įspėjimus
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


POULTRY = {"vistiena", "vistienos-krutinele", "vistienos-slauneles", "vistienos-sparneliai", "malta-vistiena",
           "kalakutiena", "antis", "zasis"}
MINCED = {"malta-mesa", "malta-jautiena", "malta-vistiena"}
LIVER = {"kepenys", "vistienos-kepeneles"}
PORK = {"kiauliena", "kiaulienos-nugarine", "kiaulienos-sonkauliai", "kiaulienos-karka", "sonine"}
BEEF = {"jautiena", "jautienos-kepsnys", "versiena", "aviena"}
FISH = {"lasisa", "menke", "upetakis", "karpis", "lydeka", "skumbre", "krevetes", "midijos", "kalmarai",
        "astuonkojai", "juros-sukutes"}
ALCOHOL = {"romas", "viskis", "baltasis-vynas", "raudonasis-vynas", "alus"}
HARD_CHEESE = re.compile(r"parmezan|pekorin|pecorin|grana padano|gorgonzol", re.I)

# teksto taisyklių išimtys: šie žodžiai reiškia, kad alergeno nėra
NOT_GLUTEN = re.compile(r"ryžių (makaron|lakštin|popier|milt)|stiklin\w* makaron|be gliuteno|grikių|kukurūzų (tortilij|milt)|"
                        r"bulvių (blyn|tešl)|kepimo popier|tešlos lakštams nereikia", re.I)
NOT_MILK = re.compile(r"(kokosų|migdolų|sojų|avižų|ryžių) pien|riešutų sviest|kakavos sviest|sūr(ymo|ymą|ymas|us|aus|esn)|"
                      r"pienių|pienė", re.I)
NOT_NUT = re.compile(r"žemės riešut|pušies riešut|kokos|muskat|riešuto dydžio|riešutinės spalvos|graikinio riešuto dydžio", re.I)


class Enricher:
    def __init__(self):
        self.al = load("allergens.json")
        self.sf = load("safety.json")
        self.text = [(re.compile(rx, re.I), codes, maybe) for rx, codes, maybe in self.al["text"]]

    def allergens(self, r):
        sure, maybe = set(), set()
        for n in r["need"]:
            sure.update(self.al["products"].get(n[0], []))
            maybe.update(self.al["maybe"].get(n[0], []))
        for line in (x for g in r["ing"] for x in g["i"]):
            for rx, codes, mb in self.text:
                if not rx.search(line):
                    continue
                cs = set(codes)
                if "gliutenas" in cs and NOT_GLUTEN.search(line) and not re.search(r"kviet|ruginių|speltos|miežių", line, re.I):
                    cs.discard("gliutenas")
                if "pienas" in cs and NOT_MILK.search(line) and not re.search(r"\b(pieno|pienas|pienu|grietin|sviest|sūrio|varšk)", NOT_MILK.sub("", line), re.I):
                    cs.discard("pienas")
                if "riesutai" in cs and NOT_NUT.search(line) and not re.search(r"migdol|lazdyno|graikinių riešut|anakard|pekano|pistacij|makadam", line, re.I):
                    cs.discard("riesutai")
                (maybe if mb else sure).update(cs)
        order = list(self.al["codes"])
        return [c for c in order if c in sure], [c for c in order if c in maybe and c not in sure]

    def safety(self, r):
        keys = {n[0] for n in r["need"]}
        ing = " ".join(x for g in r["ing"] for x in g["i"])
        text = ing + " " + " ".join(r["steps"])
        out = []
        man = self.sf["manual"]

        def manual(code, default):
            m = man.get(code, {})
            if r["id"] in m.get("add", []):
                return True
            if r["id"] in m.get("remove", []):
                return False
            return default

        raw_fish = manual("zuvis-zalia", False)
        raw_meat = manual("mesa-zalia", False)
        minced = bool(keys & MINCED) or bool(re.search(r"faršo|faršas|maltos (mėsos|kiaulienos|jautienos|avienos|veršienos)", ing, re.I))
        if keys & POULTRY:
            out.append("t-pauk")
        if minced and not raw_meat:
            out.append("t-malta")
        if keys & LIVER:
            out.append("t-kepenys")
        if keys & PORK:
            out.append("t-kiaul")
        if keys & BEEF and not raw_meat:
            out.append("t-jaut")
        fish = keys & FISH
        if "skumbre" in fish and re.search(r"rūkyt\w* skumbr", ing, re.I):
            fish.discard("skumbre")
        if fish and not raw_fish:
            out.append("t-zuvis")
        # įspėjimai
        if manual("kiausiniai-zali", "kiausiniai" in keys and bool(re.search(
                r"žali\w* (kiauši|tryn)|žalius trynius|nekaitint\w* tryn|neiškept\w* tryn", text, re.I))):
            out.append("kiausiniai-zali")
        if manual("pupeles-sausos", "pupeles" in keys and bool(re.search(
                r"džiovint\w* (raudonųjų |baltųjų |didžiųjų |\w+ )?pupel|sausų (\w+ )?pupel|pupel\w*[^.]{0,40}(išmirk|pamirk|mirkyk)", text, re.I))):
            out.append("pupeles-sausos")
        if manual("konservavimas", bool(re.search(r"steriliz|pasteriz\w* stiklain|stiklainius|užsukite dangtel|žiemai", text, re.I))):
            out.append("konservavimas")
        if raw_fish:
            out.append("zuvis-zalia")
        if raw_meat:
            out.append("mesa-zalia")
        if "medus" in keys:
            out.append("medus")
        if keys & {"ryziai", "rizoto-ryziai"}:
            out.append("ryziai")
        if keys & {"miskos-grybai", "dziovinti-grybai"}:
            out.append("grybai")
        if keys & ALCOHOL and r["cat"] in ("gerimai", "desertai"):
            out.append("alkoholis")
        if r["veg"] and (("parmezanas" in keys) or HARD_CHEESE.search(ing)):
            out.append("parmezanas")
        return out


def main(ids):
    e = Enricher()
    recipes = {r["id"]: r for r in load("recipes.json")}
    for i in ids:
        r = recipes[i]
        a, m = e.allergens(r)
        print(i, "| alergenai:", ", ".join(a) or "-", "| gali būti:", ", ".join(m) or "-", "| sauga:", ", ".join(e.safety(r)) or "-")


if __name__ == "__main__":
    main(sys.argv[1:])
