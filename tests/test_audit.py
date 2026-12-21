"""Automatinės receptų patikros (build/audit.py) testai: sąmoningai blogi receptai turi būti pagauti,
o tikri duomenys neturi kritinių radinių.  Paleisti:  python3 -m unittest discover -s tests -v"""
import copy, importlib.util, json, os, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def module(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "build", name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


A = module("audit")
PRODUCTS = A.load("products.json")
PROD = {p["k"]: p for p in PRODUCTS}
STEMS = A.product_stems(PRODUCTS)
LOOSE = A.product_loose(PRODUCTS)
MEAT = {p["k"] for p in PRODUCTS if p["c"] in A.MEAT_GROUPS} | {"zelatina"}

GOOD = {
    "id": "testas", "name": "Testinis troškinys", "en": "Test", "cat": "mesa", "desc": "Testas.", "origin": "Lietuva",
    "prep": 20, "total": 60, "serves": "4 porcijos", "level": 1, "veg": False,
    "ing": [{"t": "", "i": ["600 g kiaulienos sprandinės", "2 svogūnai", "2 morkos", "1 a. š. druskos",
                             "2 v. š. aliejaus", "500 ml vandens"]}],
    "steps": ["Kiaulieną supjaustykite kubeliais, svogūnus ir morkas – griežinėliais.",
              "Puode įkaitinkite aliejų ir apkepkite mėsą 8–10 min., kol paruduos.",
              "Sudėkite svogūnus ir morkas, įberkite druskos, užpilkite vandeniu ir troškinkite 35 min., kol mėsa suminkštės."],
    "tip": "Tinka su bulvėmis.", "src": [],
    "need": [["kiauliena", 1], ["svogunai", 0], ["morkos", 0], ["druska", 0], ["aliejus", 0]],
}


def codes(r):
    found, _, _ = A.audit_recipe(r, PROD, STEMS, MEAT, LOOSE)
    return {f["code"] for f in found}, found


class AuditTests(unittest.TestCase):
    def test_good_recipe_is_clean(self):
        c, found = codes(GOOD)
        self.assertEqual(c, set(), found)

    def test_meat_marked_vegetarian(self):
        r = copy.deepcopy(GOOD); r["veg"] = True
        self.assertIn("veg-zyme", codes(r)[0])

    def test_gelatin_marked_vegetarian(self):
        r = copy.deepcopy(GOOD); r["veg"] = True
        r["ing"][0]["i"] = ["500 ml grietinėlės", "10 g želatinos", "80 g cukraus"]
        r["need"] = [["grietinele", 1], ["cukrus", 0]]
        self.assertIn("veg-zyme", codes(r)[0])

    def test_vegetarian_not_flagged_for_cherry_pits_or_mascarpone(self):
        r = copy.deepcopy(GOOD); r["veg"] = True; r["cat"] = "desertai"
        r["ing"][0]["i"] = ["500 g vyšnių be kauliukų", "250 g maskarponės", "50 g cukraus"]
        r["need"] = [["vysnios", 1], ["kreminis-suris", 1], ["cukrus", 0]]
        self.assertNotIn("veg-zyme", codes(r)[0])

    def test_step_times_exceed_total(self):
        r = copy.deepcopy(GOOD); r["total"] = 20; r["prep"] = 15
        self.assertIn("laikas-suma", codes(r)[0])

    def test_overnight_not_in_total(self):
        r = copy.deepcopy(GOOD)
        r["steps"] = r["steps"] + ["Mėsą marinuokite šaldytuve per naktį, tada kepkite."]
        self.assertIn("laikas-naktis", codes(r)[0])

    def test_optional_overnight_is_fine(self):
        r = copy.deepcopy(GOOD)
        r["steps"] = r["steps"] + ["Jei turite laiko, mėsą galima marinuoti per naktį."]
        self.assertNotIn("laikas-naktis", codes(r)[0])

    def test_absurd_oven_temperature(self):
        r = copy.deepcopy(GOOD)
        r["steps"] = r["steps"] + ["Kepkite orkaitėje 1800 °C temperatūroje 20 min., kol paruduos."]
        r["total"] = 90
        self.assertIn("temp-per-auksta", codes(r)[0])

    def test_oven_without_temperature(self):
        r = copy.deepcopy(GOOD)
        r["steps"] = ["Įkaitinkite orkaitę.", *r["steps"][1:]]
        self.assertIn("temp-nenurodyta", codes(r)[0])

    def test_too_much_salt(self):
        r = copy.deepcopy(GOOD)
        r["ing"][0]["i"][3] = "5 v. š. druskos"
        r["steps"][2] = "Sudėkite svogūnus ir morkas, įberkite druskos, troškinkite 35 min., kol mėsa suminkštės."
        r["ing"][0]["i"][5] = "150 ml grietinėlės"
        self.assertIn("kiekis-druska", codes(r)[0])

    def test_too_much_yeast(self):
        r = copy.deepcopy(GOOD); r["cat"] = "kepiniai"
        r["ing"][0]["i"] = ["500 g kvietinių miltų", "100 g šviežių mielių", "300 ml pieno", "1 a. š. druskos"]
        r["steps"] = ["Mieles ištirpinkite šiltame piene, suberkite miltus ir druską, užminkykite tešlą.",
                      "Tešlą palikite kilti 40 min. šiltoje vietoje.", "Kepkite 200 °C orkaitėje 30 min., kol paruduos."]
        r["total"] = 100
        r["need"] = [["kvietiniai-miltai", 1], ["mieles", 1], ["pienas", 1], ["druska", 0]]
        self.assertIn("kiekis-mieles", codes(r)[0])

    def test_ingredient_not_used_in_steps(self):
        r = copy.deepcopy(GOOD)
        r["ing"][0]["i"].append("200 g pievagrybių")
        r["need"].append(["pievagrybiai", 0])
        self.assertIn("ing-nepanaudotas", codes(r)[0])

    def test_step_mentions_missing_ingredient(self):
        r = copy.deepcopy(GOOD)
        r["steps"][2] = "Sudėkite svogūnus, morkas ir grietinę, įberkite druskos, troškinkite 35 min., kol mėsa suminkštės."
        self.assertIn("ing-truksta", codes(r)[0])

    def test_need_without_line(self):
        r = copy.deepcopy(GOOD)
        r["need"].append(["burokeliai", 0])
        self.assertIn("need-be-eilutes", codes(r)[0])

    def test_line_without_need(self):
        r = copy.deepcopy(GOOD)
        r["need"] = [n for n in r["need"] if n[0] != "morkos"]
        self.assertIn("need-truksta", codes(r)[0])

    def test_lithuanian_word_forms(self):
        sw = A.same_word
        self.assertTrue(sw("bulviu", "bulvemis"))
        self.assertTrue(sw("cukraus", "cukru"))
        self.assertTrue(sw("grietine", "grietines"))
        self.assertTrue(sw("kreveciu", "krevetes"))
        self.assertFalse(sw("grietine", "grietineles"))
        self.assertFalse(sw("avienos", "avietes"))
        self.assertFalse(sw("sultys", "sultinio"))
        self.assertFalse(sw("pasta", "pastarnokai"))

    @classmethod
    def setUpClass(cls):
        cls.rows = A.run()

    def test_real_data_has_no_critical_findings(self):
        rows = self.rows
        crit = [(r["id"], f["msg"]) for r in rows for f in r["issues"] if f["sev"] == 3]
        self.assertEqual(crit, [])

    def test_injected_errors_are_found(self):
        """Į tikrus receptus įterptos klaidos (ingredientas be žingsnio, žingsnyje nesamas produktas) randamos ≥ 90 %."""
        import random
        rnd = random.Random(3)
        cand = [("200 g burokėlių", "burokeliai", "burokėlius"), ("100 g razinų", "razinos", "razinas"),
                ("150 g fetos sūrio", "feta", "fetą"), ("2 v. š. kaparėlių", "kapareliai", "kaparėlius"), ("100 g šoninės", "sonine", "šoninę")]
        recipes = A.load("recipes.json")
        n = a1 = a2 = 0
        for r in rnd.sample(recipes, 150):
            line, key, acc = rnd.choice(cand)
            if A.fold(acc)[:5] in A.fold(json.dumps(r, ensure_ascii=False)):
                continue
            x = copy.deepcopy(r); x["ing"][0]["i"].append(line); x["need"].append([key, 0])
            y = copy.deepcopy(r); y["steps"][-1] += " Įmaišykite " + acc + "."
            n += 1
            a1 += "ing-nepanaudotas" in codes(x)[0]
            a2 += "ing-truksta" in codes(y)[0]
        self.assertGreaterEqual(a1 / n, 0.9, f"ingredientas be žingsnio rastas {a1}/{n}")
        self.assertGreaterEqual(a2 / n, 0.9, f"nesamas produktas žingsnyje rastas {a2}/{n}")

    def test_report_is_short(self):
        """Po peržiūros ataskaitoje neturi likti nepatikrintų radinių (tikros klaidos ištaisytos, aliarmai – taisyklėse)."""
        left = [(r["id"], f["msg"]) for r in self.rows for f in r["issues"]]
        self.assertLessEqual(len(left), 10, left[:10])

    def test_audit_json_is_current(self):
        rows = self.rows
        with open(os.path.join(ROOT, "data", "audit.json"), encoding="utf-8") as f:
            saved = json.load(f)
        now = {r["id"]: [[x["sev"], x["code"], x["msg"]] for x in r["issues"]] for r in rows}
        self.assertEqual({k: v["issues"] for k, v in saved.items()}, now,
                         "data/audit.json pasenęs: paleiskite python3 build/audit.py --write")


if __name__ == "__main__":
    unittest.main()
