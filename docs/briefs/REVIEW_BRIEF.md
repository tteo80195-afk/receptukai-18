# Recipe review (Lithuanian recipe site, ~800 recipes)

You are the editor for ~100 recipes. Home cooks will cook from these exactly as written, so every error matters.
Fields: name, desc, origin, prep (active min), total (min), serves, level 1-3, veg, ing = [{t: group title, i: [ingredient lines]}],
steps, tip, need = [[productKey, core 1|0, [alternative keys]?], ...].

Check each recipe for, and FIX:
1. Quantities that do not work: wrong ratios (flour/liquid, gelatin, salt, yeast, sugar, rice/water, eggs), amounts that do not
   match the yield, a tin size that cannot hold the batter, oven temps/times that would under- or over-cook.
2. Method errors: an ingredient used in steps but missing from ing, or listed but never used; missing crucial step
   (resting, preheating, cooling); wrong order; prep/total times that do not add up with the steps (total >= prep).
3. Lithuanian language: grammar, spelling, diacritics, case endings (ingredient in genitive: "500 g bulvių"), unnatural
   machine-like phrasing. Keep the style: polite plural imperative, metric units, "v. š." / "a. š.", "min." / "val.", decimal comma.
4. veg must be false if there is meat, fish, seafood, gelatin or meat stock.
5. need: must match the ingredients. Every real product in ing (except water) appears once with a key from products.json;
   core=1 only for what the dish cannot be made without; alternatives must be realistic swaps in THIS dish.
   No product key that is not in the ingredients. At least 2 non-staple products, at least 1 non-staple core.
Do not rewrite recipes that are fine. Do not change id, name or cat. Do not invent sources.

Output (in the original run): {"<id>": {changed fields only, with their full new value}, ...}, applied over the data by the builder.
With the repository as it is now, edit data/recipes.json directly and run `make all && make test`.
