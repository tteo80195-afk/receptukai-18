"""Duomenų ir surinkimo testai.  Paleisti:  python3 -m unittest discover -s tests -v"""
import os, subprocess, sys, tempfile, unittest, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def module(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, "build", name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


class DataTests(unittest.TestCase):
    def test_validate(self):
        errs, n = module("validate").validate()
        self.assertEqual(errs, [], "\n".join(errs[:20]))
        self.assertGreaterEqual(n, 790)

    def test_build_matches_committed(self):
        files, menu = module("build").build()
        for name, text in files.items():
            with open(os.path.join(ROOT, "site", name), encoding="utf-8") as f:
                committed = f.read()
            self.assertEqual(text, committed, f"site/{name} pasenęs: paleiskite python3 build/build.py")

    def test_every_category_has_recipes(self):
        files, menu = module("build").build()
        cats = {c["key"] for c in menu["cats"]}
        used = {r["cat"] for r in menu["recipes"]}
        self.assertEqual(cats, used)

    def test_export(self):
        exp = module("export")
        exp.export(False)
        out = os.path.join(ROOT, "dist", "skanaus")
        self.assertTrue({"SKAITYK.txt", "draw.js", "index.html", "recipes.js", "fonts"} <= set(os.listdir(out)))
        with open(os.path.join(out, "index.html"), encoding="utf-8") as f:
            html = f.read()
        self.assertTrue(html.startswith("<!doctype html>"))
        self.assertIn('<script src="recipes.js"></script>', html)


if __name__ == "__main__":
    unittest.main()
