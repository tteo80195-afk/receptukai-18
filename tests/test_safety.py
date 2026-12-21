"""Alergenų ir maisto saugos priskyrimo testai (build/enrich.py, data/allergens.json, data/safety.json)."""
import importlib.util, json, os, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def module(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "build", name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


E = module("enrich")
EN = E.Enricher()
RECIPES = {r["id"]: r for r in E.load("recipes.json")}
PRODUCTS = E.load("products.json")


def al(i):
    return EN.allergens(RECIPES[i])


def sf(i):
    return EN.safety(RECIPES[i])


class AllergenTests(unittest.TestCase):
    def test_14_eu_allergens(self):
        self.assertEqual(len(EN.al["codes"]), 14)

    def test_every_product_classified(self):
        """Kiekvienas produktas turi alergenų įrašą (net ir tuščią) – naujas produktas be įrašo neturi praslysti."""
        missing = [p["k"] for p in PRODUCTS if p["k"] not in EN.al["products"]]
        self.assertEqual(missing, [])
        codes = set(EN.al["codes"])
        for k, v in list(EN.al["products"].items()) + list(EN.al["maybe"].items()):
            self.assertTrue(set(v) <= codes, k)

    def test_known_recipes(self):
        sure, _ = al("carbonara")
        self.assertTrue({"kiausiniai", "pienas", "gliutenas"} <= set(sure))
        self.assertIn("zemes-riesutai", al("pad-thai")[0])
        self.assertIn("sezamas", al("humusas")[0])
        self.assertIn("soja", al("bulgogi")[0])
        self.assertIn("zuvis", al("cezario-salotos")[0])        # ančiuviai / Vorčesterio padažas
        self.assertIn("moliuskai", al("midijos")[0])
        self.assertIn("vezes", al("kreveciu-kokteilis")[0])
        self.assertIn("salierai", al("bolognese")[0])

    def test_mayonnaise_may_contain_mustard(self):
        sure, maybe = al("gruzdintos-bulvytes")
        self.assertIn("kiausiniai", sure)
        self.assertIn("garstycios", sure + maybe)

    def test_no_false_dairy_or_nuts(self):
        self.assertNotIn("pienas", al("humusas")[0])
        self.assertNotIn("riesutai", al("pad-thai")[0])        # žemės riešutai – atskiras alergenas
        self.assertNotIn("gliutenas", al("saltibarsciai")[0])


class SafetyTests(unittest.TestCase):
    def test_poultry_and_minced_meat_temperatures(self):
        self.assertIn("t-pauk", sf("keptas-kalakutas"))
        self.assertIn("t-malta", sf("mesainis"))
        self.assertIn("t-kepenys", sf("vistienos-kepeneliu-pastetas"))
        self.assertEqual(EN.sf["temps"]["t-pauk"]["c"], 75)
        self.assertEqual(EN.sf["temps"]["t-malta"]["c"], 71)

    def test_warnings(self):
        self.assertIn("kiausiniai-zali", sf("tiramisu"))
        self.assertIn("kiausiniai-zali", sf("kogel-mogel"))
        self.assertIn("pupeles-sausos", sf("gigantes-plaki"))
        self.assertIn("konservavimas", sf("marinuoti-grybai"))
        self.assertIn("zuvis-zalia", sf("lasisos-tartaras"))
        self.assertNotIn("t-zuvis", sf("lasisos-tartaras"))
        self.assertIn("mesa-zalia", sf("jautienos-tartaras"))
        self.assertNotIn("kiausiniai-zali", sf("netikras-zuikis"))

    def test_vegetarian_recipes_have_no_meat_temperatures(self):
        bad = [i for i, r in RECIPES.items() if r["veg"] and any(c.startswith("t-") for c in EN.safety(r))]
        self.assertEqual(bad, [])

    def test_every_code_has_text(self):
        known = set(EN.sf["temps"]) | set(EN.sf["warn"])
        for i, r in RECIPES.items():
            self.assertTrue(set(EN.safety(r)) <= known, i)

    def test_manual_ids_exist(self):
        for code, m in EN.sf["manual"].items():
            for i in m["add"] + m["remove"]:
                self.assertIn(i, RECIPES, f"{code}: {i}")

    def test_built_menu_has_fields(self):
        files, menu = module("build").build()
        r = next(x for x in menu["recipes"] if x["id"] == "tiramisu")
        self.assertIn("kiausiniai-zali", r["sf"])
        self.assertIn("pienas", r["al"])
        self.assertEqual(len(menu["allergens"]), 14)


if __name__ == "__main__":
    unittest.main()
